#!/usr/bin/env python3
"""
Polarion API Upload Script for NFS-Ganesha gRPC Test Cases

This script uploads test cases to Polarion using the REST API.
Project: Red Hat Ceph Storage
Requirement: Ceph-NFS-Ganesha-GRPC

Requirements:
    pip install requests python-dotenv

Usage:
    # Create .env file with:
    # POLARION_URL=https://polarion.engineering.redhat.com/
    # POLARION_ACCESS_TOKEN=your_token
    # POLARION_PROJECT=CEPH (optional)
    # POLARION_REQUIREMENT_ID=CEPH-83632458 (existing requirement to link test cases to)
    # POLARION_TESTCASES_FILE=testcases_all.json (optional)
    
    python polarion_api_upload.py
"""

import os
import sys
import json
import time
import requests
from requests.auth import HTTPBasicAuth
from typing import List, Dict, Any, Optional

# Try to load dotenv
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Warning: python-dotenv not installed. Using environment variables only.")
    print("Install with: pip install python-dotenv")


class PolarionAPI:
    """Polarion REST API client for test case management"""
    
    def __init__(self, base_url: str, project_id: str, access_token: Optional[str] = None, 
                 username: Optional[str] = None, password: Optional[str] = None):
        """
        Initialize Polarion API client
        
        Args:
            base_url: Polarion instance URL
            project_id: Project identifier
            access_token: Polarion access token (preferred)
            username: Polarion username (if not using token)
            password: Polarion password (if not using token)
        """
        self.base_url = base_url.rstrip('/')
        self.project_id = project_id
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        # Set up authentication
        if access_token:
            self.headers['Authorization'] = f'Bearer {access_token}'
            self.auth = None
            print("Using token-based authentication")
        elif username and password:
            self.auth = HTTPBasicAuth(username, password)
            print("Using username/password authentication")
        else:
            raise ValueError("Either access_token or username/password must be provided")
        
        self.session = requests.Session()
        if self.auth:
            self.session.auth = self.auth
        self.session.headers.update(self.headers)
        
        # Disable SSL verification for internal Red Hat Polarion (self-signed cert)
        self.session.verify = False
        # Suppress only the single InsecureRequestWarning from urllib3
        import urllib3
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    def test_connection(self) -> bool:
        """Test connection to Polarion API"""
        try:
            url = f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}"
            response = self.session.get(url)
            if response.status_code == 200:
                print("✓ API connection successful")
                project_data = response.json()
                print(f"  Project: {project_data.get('name', self.project_id)}")
                return True
            else:
                print(f"✗ API connection failed: {response.status_code}")
                print(f"  Response: {response.text}")
                return False
        except Exception as e:
            print(f"✗ Connection error: {e}")
            return False
    
    def create_requirement(self, requirement_id: str, title: str, description: str) -> Optional[Dict[str, Any]]:
        """
        Create a requirement in Polarion
        
        Args:
            requirement_id: Requirement identifier
            title: Requirement title
            description: Requirement description
            
        Returns:
            Created requirement data or None on failure
        """
        url = f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}/workitems"
        
        payload = {
            "data": [{
                "type": "workitems",
                "attributes": {
                    "type": "requirement",
                    "title": title,
                    "description": {
                        "type": "text/html",
                        "value": self._format_html(description)
                    }
                }
            }]
        }
        
        try:
            response = self.session.post(url, json=payload)
            
            if response.status_code == 201:
                print(f"✓ Requirement created: {requirement_id}")
                return response.json()
            elif response.status_code == 409:
                print(f"⚠ Requirement already exists: {requirement_id}")
                return {"id": requirement_id, "exists": True}
            else:
                print(f"✗ Failed to create requirement: {response.status_code}")
                print(f"   Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"✗ Exception creating requirement: {e}")
            return None
    
    def link_test_case_to_requirement(self, test_case_id: str, requirement_id: str,
                                      role: str = "verifies") -> bool:
        """
        Link a test case to a requirement (test case verifies requirement).
        """
        url = (
            f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}"
            f"/workitems/{test_case_id}/linkedworkitems"
        )
        payload = {
            "data": [{
                "type": "linkedworkitems",
                "attributes": {"role": role},
                "relationships": {
                    "workItem": {
                        "data": {
                            "type": "workitems",
                            "id": f"{self.project_id}/{requirement_id}"
                        }
                    }
                }
            }]
        }

        try:
            response = self.session.post(url, json=payload)
            if response.status_code in (200, 201):
                return True
            if response.status_code == 409:
                return True
            print(f"✗ Failed to link {test_case_id} to {requirement_id}: {response.status_code}")
            print(f"   Response: {response.text[:200]}")
            return False
        except Exception as e:
            print(f"✗ Exception linking test case: {e}")
            return False

    def _extract_work_item_id(self, response_data: Dict[str, Any]) -> Optional[str]:
        """Extract work item ID from Polarion create response."""
        items = response_data.get("data", [])
        if not items:
            return None

        item = items[0]
        if item.get("attributes", {}).get("id"):
            return item["attributes"]["id"]

        full_id = item.get("id", "")
        if "/" in full_id:
            return full_id.split("/", 1)[1]
        return full_id or None

    def create_test_case(self, test_case: Dict[str, Any], requirement_id: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Create a single test case in Polarion
        
        Args:
            test_case: Dictionary containing test case data
            requirement_id: Optional requirement ID to link to
            
        Returns:
            Created work item data or None on failure
        """
        url = f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}/workitems"
        
        # Build payload in JSON API format - start with minimal fields
        attributes = {
            "type": "testcase",
            "title": test_case["title"]
        }
        
        # Add description
        if test_case.get("description"):
            attributes["description"] = {
                "type": "text/html",
                "value": self._format_html(test_case["description"])
            }
        
        # Add priority as string
        if "priority" in test_case:
            attributes["priority"] = test_case["priority"].lower()
        
        # Try adding test steps and expected results in description for now
        full_desc = test_case.get("description", "")
        if "test_steps" in test_case:
            full_desc += f"\n\n<h3>Test Steps:</h3>\n{self._format_html(test_case['test_steps'])}"
        if "expected_results" in test_case:
            full_desc += f"\n\n<h3>Expected Results:</h3>\n{self._format_html(test_case['expected_results'])}"
        if "preconditions" in test_case:
            full_desc += f"\n\n<h3>Preconditions:</h3>\n{self._format_html(test_case['preconditions'])}"
        
        if full_desc:
            attributes["description"] = {
                "type": "text/html",
                "value": full_desc
            }
        
        payload = {
            "data": [{
                "type": "workitems",
                "attributes": attributes
            }]
        }
        
        try:
            response = self.session.post(url, json=payload)
            
            if response.status_code == 201:
                response_data = response.json()
                work_item_id = self._extract_work_item_id(response_data)
                if requirement_id and work_item_id:
                    if not self.link_test_case_to_requirement(work_item_id, requirement_id):
                        return None
                return {"id": work_item_id, "data": response_data}
            else:
                print(f"✗ Failed: {response.status_code}")
                print(f"   Response: {response.text[:200]}")
                return None
                
        except Exception as e:
            print(f"✗ Exception: {e}")
            return None

    def verify_requirement(self, requirement_id: str) -> bool:
        """Verify that the target requirement exists in Polarion."""
        url = f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}/workitems/{requirement_id}"
        try:
            response = self.session.get(url)
            if response.status_code != 200:
                print(f"✗ Requirement not found: {requirement_id} ({response.status_code})")
                return False

            attrs = response.json().get("data", {}).get("attributes", {})
            print(f"✓ Using requirement: {requirement_id} - {attrs.get('title', '')}")
            return True
        except Exception as e:
            print(f"✗ Exception verifying requirement: {e}")
            return False
    
    def bulk_create_test_cases(self, test_cases: List[Dict[str, Any]], 
                               requirement_id: Optional[str] = None,
                               delay: float = 0.5) -> List[Dict[str, Any]]:
        """
        Create multiple test cases with rate limiting
        
        Args:
            test_cases: List of test case dictionaries
            requirement_id: Optional requirement ID to link all test cases to
            delay: Delay between requests in seconds
            
        Returns:
            List of results with success/failure status
        """
        results = []
        total = len(test_cases)
        
        print(f"\nUploading {total} test cases to Polarion...")
        if requirement_id:
            print(f"Linking to requirement: {requirement_id}")
        print("-" * 60)
        
        for i, tc in enumerate(test_cases, 1):
            title = tc.get("title", "Unknown")
            print(f"[{i}/{total}] {title[:50]}...", end=" ", flush=True)
            
            result = self.create_test_case(tc, requirement_id)
            
            if result:
                results.append({
                    "success": True,
                    "id": result.get("id"),
                    "title": title
                })
                print("✓")
            else:
                results.append({
                    "success": False,
                    "title": title,
                    "error": "Creation failed"
                })
                print("✗")
            
            # Rate limiting
            if i < total:
                time.sleep(delay)
        
        return results
    
    def _format_html(self, text: str) -> str:
        """Convert plain text to HTML format"""
        if not text:
            return ""
        
        # Simple conversion: wrap in div and convert newlines to br
        text = text.strip()
        # Escape HTML special characters
        text = text.replace('&', '&').replace('<', '<').replace('>', '>')
        # Convert newlines to br tags
        text = text.replace('\n', '<br/>')
        
        return f"<div>{text}</div>"


def load_test_cases_from_json(filename: str) -> List[Dict[str, Any]]:
    """Load test cases from JSON file"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return []
    except Exception as e:
        print(f"Error loading test cases from {filename}: {e}")
        return []


def print_summary(results: List[Dict[str, Any]]):
    """Print upload summary"""
    total = len(results)
    success = sum(1 for r in results if r["success"])
    failed = total - success
    
    print("\n" + "=" * 60)
    print("UPLOAD SUMMARY")
    print("=" * 60)
    print(f"Total test cases: {total}")
    print(f"Successfully created: {success}")
    print(f"Failed: {failed}")
    
    if failed > 0:
        print("\nFailed test cases:")
        for r in results:
            if not r["success"]:
                print(f"  - {r['title']}")


def main():
    """Main execution function"""
    # Get configuration from environment variables
    base_url = os.getenv("POLARION_URL")
    project_id = os.getenv("POLARION_PROJECT", "Red_Hat_Ceph_Storage")
    access_token = os.getenv("POLARION_ACCESS_TOKEN")
    username = os.getenv("POLARION_USER")
    password = os.getenv("POLARION_PASSWORD")
    
    # Validate configuration
    if not base_url:
        print("Error: POLARION_URL not set")
        sys.exit(1)
    
    if not access_token and not (username and password):
        print("Error: Either POLARION_ACCESS_TOKEN or POLARION_USER/POLARION_PASSWORD must be set")
        sys.exit(1)
    
    print("NFS-Ganesha gRPC Test Case Upload")
    print("=" * 60)
    print(f"Polarion URL: {base_url}")
    print(f"Project: {project_id}")
    print()
    
    # Initialize API client
    api = PolarionAPI(base_url, project_id, access_token, username, password)
    
    # Test connection
    if not api.test_connection():
        print("\nFailed to connect to Polarion API")
        print("Please check your credentials and network connection")
        sys.exit(1)
    
    # Use existing requirement (do not create a new one on each run)
    requirement_id = os.getenv("POLARION_REQUIREMENT_ID", "CEPH-83632458")
    test_cases_file = os.getenv("POLARION_TESTCASES_FILE", "testcases_all.json")

    print(f"\nVerifying requirement {requirement_id}...")
    if not api.verify_requirement(requirement_id):
        print("\nFailed to find requirement in Polarion")
        print("Set POLARION_REQUIREMENT_ID in .env to an existing requirement work item ID")
        sys.exit(1)

    # Load test cases
    test_cases = load_test_cases_from_json(test_cases_file)
    
    if not test_cases:
        print(f"\nError: No test cases found in {test_cases_file}")
        sys.exit(1)
    
    # Upload test cases
    results = api.bulk_create_test_cases(test_cases, requirement_id)
    
    # Print summary
    print_summary(results)
    
    # Exit with appropriate code
    failed_count = sum(1 for r in results if not r["success"])
    sys.exit(0 if failed_count == 0 else 1)


if __name__ == "__main__":
    main()

# Made with Bob
