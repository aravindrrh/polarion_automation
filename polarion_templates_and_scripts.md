# Polarion Templates and Scripts
## NFS-Ganesha gRPC Migration Test Cases

---

## Document Information
- **Project**: NFS-Ganesha gRPC Migration
- **Version**: 1.0
- **Date**: June 2026
- **Purpose**: Templates and scripts for uploading test cases to Polarion

---

## Table of Contents
1. [CSV Template](#csv-template)
2. [Python API Upload Script](#python-api-upload-script)
3. [Bash Upload Script](#bash-upload-script)
4. [Sample Test Case Data](#sample-test-case-data)

---

## CSV Template

### File: `polarion_test_cases.csv`

Save the following content as a CSV file. Note: In a real CSV file, each test case should be on a single line with fields separated by commas. Multi-line content within fields should be enclosed in double quotes.

```csv
Work Item ID,Title,Description,Test Steps,Expected Results,Priority,Status,Component,Test Type,Automation Status,FSAL,Requirement ID,Preconditions,Test Data
TC-GRPC-001,Verify gRPC Local Communication via Unix Domain Socket,"Verify that NFS-Ganesha services can communicate locally using gRPC over Unix Domain Sockets (UDS) on a single node.","1. Deploy NFS-Ganesha with gRPC enabled on single node
2. Verify gRPC server is listening on configured UDS path
3. Execute ExportMgr.AddExport RPC via gRPC client
4. Execute Admin.ShowExports RPC to list exports
5. Execute ClientMgr.ShowClients RPC to list connected clients
6. Verify all RPCs complete successfully with expected responses","- gRPC server binds to UDS path successfully
- All management RPCs (ExportMgr, Admin, ClientMgr) respond correctly
- Response times are within acceptable limits (< 100ms for simple queries)
- No errors in ganesha.log related to gRPC communication",High,Draft,gRPC Core,Functional,To Be Automated,"CephFS, GPFS",R1,"- NFS-Ganesha compiled with -DUSE_GRPC=ON
- Single node deployment configured
- gRPC server listening on UDS path",N/A
TC-GRPC-002,Verify gRPC Local Communication via TCP Loopback,"Verify that NFS-Ganesha services can communicate locally using gRPC over TCP loopback interface.","1. Configure gRPC server to listen on 127.0.0.1:50051
2. Start NFS-Ganesha service
3. Verify gRPC server is listening on TCP port
4. Execute Admin.GracePeriod RPC via TCP connection
5. Execute Log.SetLogLevel RPC to change log verbosity
6. Verify log level changes take effect","- gRPC server binds to TCP loopback successfully
- All admin and log management RPCs respond correctly
- Configuration changes via gRPC take immediate effect
- No connection errors in logs",Medium,Draft,gRPC Core,Functional,To Be Automated,"CephFS, GPFS",R1,"- NFS-Ganesha compiled with -DUSE_GRPC=ON
- gRPC server configured to listen on localhost TCP port",N/A
TC-GRPC-003,Verify ExportMgr Service Operations,"Verify all ExportMgr gRPC operations (Add, Remove, Update, Display exports) work correctly.","1. Execute ExportMgr.AddExport with valid export configuration
2. Verify export is created and accessible via NFS mount
3. Execute ExportMgr.DisplayExport to retrieve export details
4. Execute ExportMgr.UpdateExport to modify export parameters
5. Verify updated parameters are reflected
6. Execute ExportMgr.RemoveExport to delete the export
7. Verify export is no longer accessible","- AddExport creates export successfully
- DisplayExport returns correct export configuration
- UpdateExport modifies export without disrupting active connections
- RemoveExport cleanly removes export
- All operations return appropriate status codes",Critical,Draft,ExportMgr,Functional,To Be Automated,"CephFS, GPFS","R1, G1","- NFS-Ganesha running with gRPC enabled
- Valid export configuration available",Sample export configurations for CephFS and GPFS
TC-GRPC-010,Verify gRPC Communication Between Cluster Nodes,"Verify that NFS-Ganesha nodes in a cluster can communicate with each other using gRPC over TCP.","1. Deploy 3-node NFS-Ganesha cluster with gRPC enabled
2. Verify gRPC servers on all nodes are listening on cluster network
3. From node1, execute admin RPC targeting node2
4. From node2, execute admin RPC targeting node3
5. Verify bidirectional communication between all node pairs
6. Check gRPC connection metrics and health status","- All nodes can establish gRPC connections to each other
- RPCs execute successfully across nodes
- Connection pooling works correctly
- No connection timeouts or failures
- Cluster state is consistent across all nodes",Critical,Draft,gRPC Cluster,Functional,To Be Automated,"CephFS, GPFS",R2,"- Multi-node NFS-Ganesha cluster deployed (minimum 2 nodes)
- gRPC configured for inter-node communication
- Network connectivity between nodes verified",N/A
TC-GRPC-011,Verify Grace Period Coordination via gRPC,"Verify that grace period state is correctly coordinated between cluster nodes using gRPC messages.","1. Establish NFS clients with file locks on node1
2. Initiate grace period on node1 via gRPC Admin.GracePeriod
3. Verify grace period notification propagates to node2 and node3 via gRPC
4. Verify all nodes enter grace period state
5. Verify clients can reclaim locks during grace period
6. Wait for grace period expiration
7. Verify all nodes exit grace period synchronously","- Grace period state propagates to all cluster nodes via gRPC
- All nodes honor grace period restrictions
- Lock reclaim succeeds during grace period
- Grace period expiration is coordinated across cluster
- No lock state inconsistencies between nodes",Critical,Draft,Grace Management,Functional,To Be Automated,"CephFS, GPFS","R2, G1","- Multi-node cluster with shared grace database (CephFS: RADOS, GPFS: shared filesystem)
- Active NFS clients with locks",N/A
TC-GRPC-012,Verify Export Coordination in Multi-Node Cluster,"Verify that export add/remove/update operations are coordinated across cluster nodes via gRPC.","1. From node1, add new export via gRPC ExportMgr.AddExport
2. Verify export appears on node2 and node3 within 5 seconds
3. Mount export from client via node2
4. From node3, update export configuration via gRPC
5. Verify updated config is visible on all nodes
6. From node1, remove export via gRPC
7. Verify export is removed from all nodes
8. Verify client mount becomes inaccessible","- Export changes propagate to all nodes via gRPC notifications
- Export configuration remains consistent across cluster
- Active client connections are handled gracefully during updates
- No split-brain scenarios occur
- All nodes reflect identical export list",High,Draft,ExportMgr Cluster,Functional,To Be Automated,"CephFS, GPFS","R2, G1","- Multi-node cluster operational
- Shared export configuration backend",Sample export configurations
TC-GRPC-020,Verify Protocol Buffer Schema Compatibility,"Verify that protocol buffer schemas are correctly defined and backward compatible.","1. Compile all .proto files and verify no syntax errors
2. Generate Python client stubs from .proto files
3. Execute sample RPCs using generated Python clients
4. Verify request/response serialization works correctly
5. Test with older proto version (if available) to verify backward compatibility
6. Verify field additions don't break existing clients","- All .proto files compile without errors
- Generated code is syntactically correct
- Serialization/deserialization works correctly
- Backward compatibility is maintained
- Optional fields handle missing values gracefully",High,Draft,Protocol Buffers,Functional,To Be Automated,"CephFS, GPFS",R3,"- Access to .proto files
- Protocol buffer compiler available
- Generated Python/C++ code available",Sample .proto files
TC-GRPC-021,Verify gRPC API Contract Tests,"Verify that gRPC APIs conform to defined contracts and return expected data structures.","1. For each gRPC service (ExportMgr, ClientMgr, Admin, Log):
   - Execute each RPC method with valid inputs
   - Verify response structure matches proto definition
   - Verify all required fields are populated
   - Verify data types are correct
2. Test error cases with invalid inputs
3. Verify appropriate error codes are returned","- All RPCs return responses matching proto schema
- Required fields are always present
- Optional fields are handled correctly
- Error responses include meaningful error messages
- Status codes follow gRPC conventions",High,Draft,gRPC APIs,Contract,To Be Automated,"CephFS, GPFS","R3, G3","- NFS-Ganesha with gRPC enabled
- API contract specifications available",Valid and invalid RPC payloads
TC-GRPC-030,Verify mTLS Authentication Between Nodes,"Verify that mutual TLS (mTLS) authentication is enforced for inter-node gRPC communication.","1. Configure cluster with mTLS enabled
2. Verify node1 can connect to node2 with valid certificates
3. Attempt connection from node1 to node2 with invalid certificate
4. Verify connection is rejected
5. Attempt connection without client certificate
6. Verify connection is rejected
7. Test with expired certificate
8. Verify connection is rejected","- Connections with valid certificates succeed
- Connections with invalid/missing/expired certificates are rejected
- Certificate validation errors are logged
- No plaintext communication occurs
- Certificate revocation is honored (if configured)",Critical,Draft,Security,Security,To Be Automated,"CephFS, GPFS","R4, G2","- Multi-node cluster with mTLS configured
- Valid certificates and keys deployed on all nodes
- CA certificate distributed",Valid and invalid TLS certificates
TC-GRPC-031,Verify Admin RPC Authorization,"Verify that admin RPCs require proper authorization and unauthorized requests are rejected.","1. Execute admin RPC with valid credentials
2. Verify RPC succeeds
3. Execute admin RPC without credentials
4. Verify RPC is rejected with UNAUTHENTICATED status
5. Execute admin RPC with invalid credentials
6. Verify RPC is rejected
7. Execute read-only RPC with read-only credentials
8. Verify RPC succeeds
9. Execute write RPC with read-only credentials
10. Verify RPC is rejected with PERMISSION_DENIED status","- Valid credentials allow authorized operations
- Missing credentials result in UNAUTHENTICATED error
- Invalid credentials result in UNAUTHENTICATED error
- Insufficient permissions result in PERMISSION_DENIED error
- Authorization checks are enforced for all admin RPCs",High,Draft,Security,Security,To Be Automated,"CephFS, GPFS",R4,"- NFS-Ganesha with gRPC authorization enabled
- Admin credentials configured",Valid and invalid credentials
```

### CSV Format Notes

1. **Multi-line fields**: Enclose in double quotes and use actual line breaks
2. **Commas in content**: Enclose entire field in double quotes
3. **Quotes in content**: Escape with double quotes (`""`)
4. **Encoding**: Save as UTF-8 without BOM

### Creating the Full CSV

To create the complete CSV with all 40 test cases:

1. Copy the header row
2. Add all test case rows from the test case document
3. Ensure proper escaping of special characters
4. Save as UTF-8 encoded CSV file

---

## Python API Upload Script

### File: `polarion_api_upload.py`

```python
#!/usr/bin/env python3
"""
Polarion API Upload Script for NFS-Ganesha gRPC Test Cases

This script uploads test cases to Polarion using the REST API.

Requirements:
    pip install requests

Usage:
    export POLARION_URL="https://your-polarion-instance.com"
    export POLARION_PROJECT="your-project-id"
    export POLARION_USER="your-username"
    export POLARION_PASSWORD="your-password"
    
    python polarion_api_upload.py
"""

import os
import sys
import json
import time
import requests
from requests.auth import HTTPBasicAuth
from typing import List, Dict, Any, Optional


class PolarionAPI:
    """Polarion REST API client for test case management"""
    
    def __init__(self, base_url: str, project_id: str, username: str, password: str):
        """
        Initialize Polarion API client
        
        Args:
            base_url: Polarion instance URL (e.g., https://polarion.example.com)
            project_id: Project identifier
            username: Polarion username
            password: Polarion password
        """
        self.base_url = base_url.rstrip('/')
        self.project_id = project_id
        self.auth = HTTPBasicAuth(username, password)
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        self.session = requests.Session()
        self.session.auth = self.auth
        self.session.headers.update(self.headers)
    
    def test_connection(self) -> bool:
        """Test connection to Polarion API"""
        try:
            url = f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}"
            response = self.session.get(url)
            if response.status_code == 200:
                print("✓ API connection successful")
                return True
            else:
                print(f"✗ API connection failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ Connection error: {e}")
            return False
    
    def create_test_case(self, test_case: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Create a single test case in Polarion
        
        Args:
            test_case: Dictionary containing test case data
            
        Returns:
            Created work item data or None on failure
        """
        url = f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}/workitems"
        
        # Build payload according to Polarion API schema
        payload = {
            "type": "testcase",
            "title": test_case["title"],
            "description": {
                "type": "text/html",
                "value": self._format_html(test_case["description"])
            }
        }
        
        # Add custom fields
        custom_fields = {}
        
        if "test_steps" in test_case:
            custom_fields["testSteps"] = {
                "type": "text/html",
                "value": self._format_html(test_case["test_steps"])
            }
        
        if "expected_results" in test_case:
            custom_fields["expectedResults"] = {
                "type": "text/html",
                "value": self._format_html(test_case["expected_results"])
            }
        
        if "priority" in test_case:
            custom_fields["priority"] = {"id": test_case["priority"].lower()}
        
        if "component" in test_case:
            custom_fields["component"] = test_case["component"]
        
        if "test_type" in test_case:
            custom_fields["testType"] = test_case["test_type"]
        
        if "automation_status" in test_case:
            custom_fields["automationStatus"] = test_case["automation_status"]
        
        if "fsal" in test_case:
            custom_fields["fsal"] = test_case["fsal"]
        
        if "requirement_id" in test_case:
            custom_fields["requirementId"] = test_case["requirement_id"]
        
        if "preconditions" in test_case:
            custom_fields["preconditions"] = {
                "type": "text/html",
                "value": self._format_html(test_case["preconditions"])
            }
        
        if "test_data" in test_case:
            custom_fields["testData"] = test_case["test_data"]
        
        if custom_fields:
            payload["customFields"] = custom_fields
        
        try:
            response = self.session.post(url, json=payload)
            
            if response.status_code == 201:
                return response.json()
            else:
                print(f"✗ Failed to create test case: {response.status_code}")
                print(f"   Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"✗ Exception creating test case: {e}")
            return None
    
    def bulk_create_test_cases(self, test_cases: List[Dict[str, Any]], 
                               delay: float = 0.5) -> List[Dict[str, Any]]:
        """
        Create multiple test cases with rate limiting
        
        Args:
            test_cases: List of test case dictionaries
            delay: Delay between requests in seconds
            
        Returns:
            List of results with success/failure status
        """
        results = []
        total = len(test_cases)
        
        print(f"\nUploading {total} test cases to Polarion...")
        print("-" * 60)
        
        for i, tc in enumerate(test_cases, 1):
            title = tc.get("title", "Unknown")
            print(f"[{i}/{total}] {title[:50]}...", end=" ")
            
            result = self.create_test_case(tc)
            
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
        
        # Simple conversion: replace newlines with <br> and wrap in <p>
        lines = text.strip().split('\n')
        html_lines = []
        
        for line in lines:
            line = line.strip()
            if line:
                # Convert markdown-style lists
                if line.startswith('- '):
                    line = f"<li>{line[2:]}</li>"
                elif line[0].isdigit() and line[1:3] == '. ':
                    line = f"<li>{line[3:]}</li>"
                else:
                    line = f"<p>{line}</p>"
                html_lines.append(line)
        
        return '\n'.join(html_lines)


def load_test_cases_from_json(filename: str) -> List[Dict[str, Any]]:
    """Load test cases from JSON file"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading test cases from {filename}: {e}")
        return []


def get_sample_test_cases() -> List[Dict[str, Any]]:
    """Return sample test cases for demonstration"""
    return [
        {
            "title": "Verify gRPC Local Communication via Unix Domain Socket",
            "description": "Verify that NFS-Ganesha services can communicate locally using gRPC over Unix Domain Sockets (UDS) on a single node.",
            "test_steps": """
1. Deploy NFS-Ganesha with gRPC enabled on single node
2. Verify gRPC server is listening on configured UDS path
3. Execute ExportMgr.AddExport RPC via gRPC client
4. Execute Admin.ShowExports RPC to list exports
5. Execute ClientMgr.ShowClients RPC to list connected clients
6. Verify all RPCs complete successfully with expected responses
            """,
            "expected_results": """
- gRPC server binds to UDS path successfully
- All management RPCs (ExportMgr, Admin, ClientMgr) respond correctly
- Response times are within acceptable limits (< 100ms for simple queries)
- No errors in ganesha.log related to gRPC communication
            """,
            "priority": "High",
            "component": "gRPC Core",
            "test_type": "Functional",
            "automation_status": "To Be Automated",
            "fsal": "CephFS, GPFS",
            "requirement_id": "R1",
            "preconditions": "NFS-Ganesha compiled with -DUSE_GRPC=ON; Single node deployment configured",
            "test_data": "N/A"
        },
        # Add more test cases here...
    ]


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
                if "error" in r:
                    print(f"    Error: {r['error']}")


def main():
    """Main execution function"""
    # Get configuration from environment variables
    base_url = os.getenv("POLARION_URL")
    project_id = os.getenv("POLARION_PROJECT")
    username = os.getenv("POLARION_USER")
    password = os.getenv("POLARION_PASSWORD")
    
    # Validate configuration
    if not all([base_url, project_id, username, password]):
        print("Error: Missing required environment variables")
        print("Please set: POLARION_URL, POLARION_PROJECT, POLARION_USER, POLARION_PASSWORD")
        sys.exit(1)
    
    print("NFS-Ganesha gRPC Test Case Upload")
    print("=" * 60)
    print(f"Polarion URL: {base_url}")
    print(f"Project: {project_id}")
    print(f"User: {username}")
    print()
    
    # Initialize API client
    api = PolarionAPI(base_url, project_id, username, password)
    
    # Test connection
    if not api.test_connection():
        print("Failed to connect to Polarion API")
        sys.exit(1)
    
    # Load test cases
    # Option 1: Load from JSON file
    # test_cases = load_test_cases_from_json("test_cases.json")
    
    # Option 2: Use sample test cases
    test_cases = get_sample_test_cases()
    
    if not test_cases:
        print("No test cases to upload")
        sys.exit(1)
    
    # Upload test cases
    results = api.bulk_create_test_cases(test_cases)
    
    # Print summary
    print_summary(results)
    
    # Exit with appropriate code
    failed_count = sum(1 for r in results if not r["success"])
    sys.exit(0 if failed_count == 0 else 1)


if __name__ == "__main__":
    main()
```

### Usage Instructions

1. **Install dependencies**:
   ```bash
   pip install requests
   ```

2. **Set environment variables**:
   ```bash
   export POLARION_URL="https://your-polarion-instance.com"
   export POLARION_PROJECT="nfs-ganesha-grpc"
   export POLARION_USER="your-username"
   export POLARION_PASSWORD="your-password"
   ```

3. **Run the script**:
   ```bash
   python polarion_api_upload.py
   ```

4. **For production use**, modify the script to load all 40 test cases from a JSON file or database.

---

## Bash Upload Script

### File: `upload_test_cases.sh`

```bash
#!/bin/bash
#
# Polarion Test Case Upload Script
# Uploads test cases via Polarion CLI
#

set -e

# Configuration
PROJECT_ID="${POLARION_PROJECT:-nfs-ganesha-grpc}"
CSV_FILE="${1:-polarion_test_cases.csv}"
LOG_FILE="upload_$(date +%Y%m%d_%H%M%S).log"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
log() {
    echo -e "${GREEN}[INFO]${NC} $1" | tee -a "$LOG_FILE"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1" | tee -a "$LOG_FILE"
}

warn() {
    echo -e "${YELLOW}[WARN]${NC} $1" | tee -a "$LOG_FILE"
}

check_prerequisites() {
    log "Checking prerequisites..."
    
    # Check if Polarion CLI is installed
    if ! command -v polarion-cli &> /dev/null; then
        error "Polarion CLI not found. Please install it first."
        exit 1
    fi
    
    # Check if CSV file exists
    if [ ! -f "$CSV_FILE" ]; then
        error "CSV file not found: $CSV_FILE"
        exit 1
    fi
    
    # Test Polarion connection
    if ! polarion-cli test-connection &> /dev/null; then
        error "Cannot connect to Polarion. Please check your configuration."
        exit 1
    fi
    
    log "Prerequisites check passed"
}

backup_existing() {
    log "Creating backup of existing test cases..."
    
    polarion-cli workitem export \
        --project "$PROJECT_ID" \
        --type testcase \
        --output "backup_$(date +%Y%m%d_%H%M%S).csv" \
        2>&1 | tee -a "$LOG_FILE"
    
    log "Backup created"
}

upload_test_cases() {
    log "Starting test case upload..."
    log "Project: $PROJECT_ID"
    log "CSV File: $CSV_FILE"
    
    # Count test cases in CSV (excluding header)
    local count=$(($(wc -l < "$CSV_FILE") - 1))
    log "Test cases to upload: $count"
    
    # Upload via Polarion CLI
    polarion-cli workitem import \
        --project "$PROJECT_ID" \
        --file "$CSV_FILE" \
        --format csv \
        --skip-errors \
        --log "$LOG_FILE" \
        2>&1 | tee -a "$LOG_FILE"
    
    local exit_code=$?
    
    if [ $exit_code -eq 0 ]; then
        log "Upload completed successfully"
        return 0
    else
        error "Upload failed with exit code $exit_code"
        return 1
    fi
}

verify_upload() {
    log "Verifying uploaded test cases..."
    
    # Query uploaded test cases
    local uploaded_count=$(polarion-cli workitem query \
        --project "$PROJECT_ID" \
        --query "type:testcase AND title:\"Verify gRPC*\"" \
        --count-only 2>/dev/null || echo "0")
    
    log "Test cases found in Polarion: $uploaded_count"
    
    if [ "$uploaded_count" -gt 0 ]; then
        log "Verification passed"
        return 0
    else
        warn "No test cases found. Verification inconclusive."
        return 1
    fi
}

print_summary() {
    echo ""
    echo "=========================================="
    echo "UPLOAD SUMMARY"
    echo "=========================================="
    echo "Project: $PROJECT_ID"
    echo "CSV File: $CSV_FILE"
    echo "Log File: $LOG_FILE"
    echo ""
    echo "Check the log file for detailed results."
    echo "=========================================="
}

# Main execution
main() {
    log "NFS-Ganesha gRPC Test Case Upload"
    log "=================================="
    
    check_prerequisites
    
    # Optional: Create backup
    read -p "Create backup of existing test cases? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        backup_existing
    fi
    
    # Upload test cases
    if upload_test_cases; then
        verify_upload
        print_summary
        exit 0
    else
        error "Upload failed. Check log file: $LOG_FILE"
        print_summary
        exit 1
    fi
}

# Run main function
main "$@"
```

### Usage

```bash
# Make script executable
chmod +x upload_test_cases.sh

# Run with default CSV file
./upload_test_cases.sh

# Run with custom CSV file
./upload_test_cases.sh /path/to/custom_test_cases.csv
```

---

## Sample Test Case Data

### JSON Format for API Upload

Create a file named `test_cases.json`:

```json
[
  {
    "title": "Verify gRPC Local Communication via Unix Domain Socket",
    "description": "Verify that NFS-Ganesha services can communicate locally using gRPC over Unix Domain Sockets (UDS) on a single node.",
    "test_steps": "1. Deploy NFS-Ganesha with gRPC enabled on single node\n2. Verify gRPC server is listening on configured UDS path\n3. Execute ExportMgr.AddExport RPC via gRPC client\n4. Execute Admin.ShowExports RPC to list exports\n5. Execute ClientMgr.ShowClients RPC to list connected clients\n6. Verify all RPCs complete successfully with expected responses",
    "expected_results": "- gRPC server binds to UDS path successfully\n- All management RPCs (ExportMgr, Admin, ClientMgr) respond correctly\n- Response times are within acceptable limits (< 100ms for simple queries)\n- No errors in ganesha.log related to gRPC communication",
    "priority": "High",
    "component": "gRPC Core",
    "test_type": "Functional",
    "automation_status": "To Be Automated",
    "fsal": "CephFS, GPFS",
    "requirement_id": "R1",
    "preconditions": "- NFS-Ganesha compiled with -DUSE_GRPC=ON\n- Single node deployment configured\n- gRPC server listening on UDS path",
    "test_data": "N/A"
  },
  {
    "title": "Verify gRPC Local Communication via TCP Loopback",
    "description": "Verify that NFS-Ganesha services can communicate locally using gRPC over TCP loopback interface.",
    "test_steps": "1. Configure gRPC server to listen on 127.0.0.1:50051\n2. Start NFS-Ganesha service\n3. Verify gRPC server is listening on TCP port\n4. Execute Admin.GracePeriod RPC via TCP connection\n5. Execute Log.SetLogLevel RPC to change log verbosity\n6. Verify log level changes take effect",
    "expected_results": "- gRPC server binds to TCP loopback successfully\n- All admin and log management RPCs respond correctly\n- Configuration changes via gRPC take immediate effect\n- No connection errors in logs",
    "priority": "Medium",
    "component": "gRPC Core",
    "test_type": "Functional",
    "automation_status": "To Be Automated",
    "fsal": "CephFS, GPFS",
    "requirement_id": "R1",
    "preconditions": "- NFS-Ganesha compiled with -DUSE_GRPC=ON\n- gRPC server configured to listen on localhost TCP port",
    "test_data": "N/A"
  }
]
```

### Converting Markdown to JSON

Python script to convert test cases from markdown to JSON:

```python
#!/usr/bin/env python3
"""
Convert test cases from markdown to JSON format
"""

import json
import re

def parse_test_case_markdown(markdown_text):
    """Parse a single test case from markdown format"""
    test_case = {}
    
    # Extract title
    title_match = re.search(r'### (TC-GRPC-\d+): (.+)', markdown_text)
    if title_match:
        test_case['id'] = title_match.group(1)
        test_case['title'] = title_match.group(2)
    
    # Extract fields
    fields = {
        'Component': 'component',
        'FSAL': 'fsal',
        'Priority': 'priority',
        'Test Type': 'test_type',
        'Automation Status': 'automation_status',
        'Requirement': 'requirement_id'
    }
    
    for md_field, json_field in fields.items():
        pattern = rf'\*\*{md_field}\*\*:\s*(.+)'
        match = re.search(pattern, markdown_text)
        if match:
            test_case[json_field] = match.group(1).strip()
    
    # Extract multi-line fields
    desc_match = re.search(r'\*\*Description\*\*:\s*\n(.+?)(?=\n\*\*)', markdown_text, re.DOTALL)
    if desc_match:
        test_case['description'] = desc_match.group(1).strip()
    
    steps_match = re.search(r'\*\*Test Steps\*\*:\s*\n(.+?)(?=\n\*\*)', markdown_text, re.DOTALL)
    if steps_match:
        test_case['test_steps'] = steps_match.group(1).strip()
    
    results_match = re.search(r'\*\*Expected Results\*\*:\s*\n(.+?)(?=\n\*\*|\Z)', markdown_text, re.DOTALL)
    if results_match:
        test_case['expected_results'] = results_match.group(1).strip()
    
    return test_case

# Usage example
if __name__ == "__main__":
    # Read markdown file
    with open('nfs_ganesha_grpc_test_cases.md', 'r') as f:
        content = f.read()
    
    # Split into individual test cases
    test_cases = re.split(r'\n---\n', content)
    
    # Parse each test case
    parsed_cases = []
    for tc in test_cases:
        if 'TC-GRPC-' in tc:
            parsed = parse_test_case_markdown(tc)
            if parsed:
                parsed_cases.append(parsed)
    
    # Write to JSON
    with open('test_cases.json', 'w') as f:
        json.dump(parsed_cases, f, indent=2)
    
    print(f"Converted {len(parsed_cases)} test cases to JSON")
```

---

## Quick Start Guide

### For CSV Upload (Recommended for First-Time Upload)

1. **Prepare CSV file**:
   - Copy the CSV template above
   - Add all 40 test cases
   - Save as `polarion_test_cases.csv`

2. **Upload via Polarion Web UI**:
   - Log in to Polarion
   - Navigate to Work Items → Import
   - Select CSV format
   - Upload file and map fields
   - Review and import

### For API Upload (Recommended for Automation)

1. **Set up environment**:
   ```bash
   pip install requests
   export POLARION_URL="https://your-instance.com"
   export POLARION_PROJECT="your-project"
   export POLARION_USER="username"
   export POLARION_PASSWORD="password"
   ```

2. **Prepare test case data**:
   - Create `test_cases.json` with all test cases
   - Or modify script to load from database

3. **Run upload script**:
   ```bash
   python polarion_api_upload.py
   ```

### For CLI Upload (Recommended for Scripts)

1. **Install and configure Polarion CLI**:
   ```bash
   polarion-cli config set url https://your-instance.com
   polarion-cli config set project your-project
   polarion-cli config set username your-username
   ```

2. **Run upload script**:
   ```bash
   chmod +x upload_test_cases.sh
   ./upload_test_cases.sh polarion_test_cases.csv
   ```

---

## Notes

- All scripts include error handling and logging
- CSV template includes first 10 test cases as examples
- Modify scripts to include all 40 test cases from the test case document
- Test with a small batch (5-10 test cases) before full upload
- Keep backups of all upload files and logs

---

**Document Version**: 1.0  
**Last Updated**: June 2026  
**Maintained By**: Test Team