# Polarion Test Case Upload Guide
## NFS-Ganesha gRPC Migration Test Cases

---

## Document Information
- **Project**: NFS-Ganesha gRPC Migration
- **Version**: 1.0
- **Date**: June 2026
- **Purpose**: Guide for uploading test cases to Polarion

---

## Table of Contents
1. [Overview](#overview)
2. [Upload Methods Comparison](#upload-methods-comparison)
3. [Method 1: CSV Import (Recommended)](#method-1-csv-import-recommended)
4. [Method 2: Polarion REST API](#method-2-polarion-rest-api)
5. [Method 3: Polarion CLI](#method-3-polarion-cli)
6. [Best Practices](#best-practices)
7. [Troubleshooting](#troubleshooting)

---

## Overview

This guide provides detailed instructions for uploading the 40 NFS-Ganesha gRPC migration test cases to Polarion. Three methods are available, each with different advantages:

- **CSV Import**: Best for bulk uploads, easy to prepare, no coding required
- **REST API**: Best for automation, integration with CI/CD, programmatic control
- **Polarion CLI**: Best for command-line workflows, scriptable, good for updates

---

## Upload Methods Comparison

| Feature | CSV Import | REST API | Polarion CLI |
|---------|-----------|----------|--------------|
| **Ease of Use** | ⭐⭐⭐⭐⭐ Easy | ⭐⭐⭐ Moderate | ⭐⭐⭐⭐ Easy |
| **Bulk Upload** | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐ Good | ⭐⭐⭐⭐ Good |
| **Automation** | ⭐⭐ Limited | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐ Good |
| **Setup Required** | ⭐⭐⭐⭐⭐ Minimal | ⭐⭐ Significant | ⭐⭐⭐ Moderate |
| **Error Handling** | ⭐⭐⭐ Basic | ⭐⭐⭐⭐⭐ Advanced | ⭐⭐⭐⭐ Good |
| **Update Capability** | ⭐⭐⭐ Limited | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐ Good |
| **Learning Curve** | ⭐⭐⭐⭐⭐ Low | ⭐⭐ High | ⭐⭐⭐ Moderate |
| **Best For** | Initial bulk upload | CI/CD integration | Script-based workflows |

**Recommendation**: Start with **CSV Import** for the initial upload of all 40 test cases, then use **REST API** for ongoing updates and automation.

---

## Method 1: CSV Import (Recommended)

### Overview
CSV import is the simplest method for bulk uploading test cases to Polarion. It requires minimal setup and is ideal for the initial upload of all 40 test cases.

### Prerequisites
- Access to Polarion with test case creation permissions
- Excel or text editor for CSV preparation
- Test case document ([`nfs_ganesha_grpc_test_cases.md`](nfs_ganesha_grpc_test_cases.md))

### Step 1: Prepare CSV File

Create a CSV file with the following columns (see [`polarion_test_cases.csv`](polarion_test_cases.csv) template):

**Required Columns**:
- `Work Item ID` - Unique identifier (e.g., TC-GRPC-001)
- `Title` - Test case name
- `Description` - Detailed description
- `Test Steps` - Step-by-step procedure
- `Expected Results` - Expected outcomes
- `Priority` - Critical, High, Medium, Low
- `Status` - Draft, Ready, Approved
- `Component` - Component under test
- `Test Type` - Functional, Performance, Security, etc.

**Optional/Custom Columns**:
- `Automation Status` - To Be Automated, Automated, Manual
- `Preconditions` - Setup requirements
- `Test Data` - Required test data
- `FSAL` - CephFS, GPFS, Both
- `Requirement ID` - R1, R2, G1, etc.
- `Test Layer` - Unit, Integration, System, HA
- `Risk Category` - Associated risk area

### Step 2: Format CSV Content

**Important Formatting Rules**:
1. **Multi-line fields**: Enclose in double quotes and use `\n` or actual line breaks
2. **Commas in content**: Enclose field in double quotes
3. **Quotes in content**: Escape with double quotes (`""`)
4. **Numbered lists**: Use `1.`, `2.`, etc. with line breaks
5. **Bullet points**: Use `-` or `•` with line breaks

**Example CSV Row**:
```csv
Work Item ID,Title,Description,Test Steps,Expected Results,Priority,Status,Component,Test Type,Automation Status,FSAL,Requirement ID
TC-GRPC-001,Verify gRPC Local Communication via Unix Domain Socket,"Verify that NFS-Ganesha services can communicate locally using gRPC over Unix Domain Sockets (UDS) on a single node.","1. Deploy NFS-Ganesha with gRPC enabled on single node
2. Verify gRPC server is listening on configured UDS path
3. Execute ExportMgr.AddExport RPC via gRPC client
4. Execute Admin.ShowExports RPC to list exports
5. Execute ClientMgr.ShowClients RPC to list connected clients
6. Verify all RPCs complete successfully with expected responses","- gRPC server binds to UDS path successfully
- All management RPCs (ExportMgr, Admin, ClientMgr) respond correctly
- Response times are within acceptable limits (< 100ms for simple queries)
- No errors in ganesha.log related to gRPC communication",High,Draft,gRPC Core,Functional,To Be Automated,"CephFS, GPFS",R1
```

### Step 3: Upload to Polarion

#### Option A: Via Polarion Web UI
1. Log in to Polarion
2. Navigate to your project workspace
3. Go to **Work Items** → **Import**
4. Select **CSV** as import format
5. Click **Choose File** and select your CSV file
6. Map CSV columns to Polarion fields:
   - Ensure all required fields are mapped
   - Map custom fields if configured
7. Click **Preview** to review the import
8. Review any warnings or errors
9. Click **Import** to complete the upload
10. Verify test cases are created successfully

#### Option B: Via Polarion Excel Add-in
1. Open the CSV file in Excel
2. Install Polarion Excel Add-in (if not already installed)
3. Connect to Polarion from Excel
4. Select the data range
5. Click **Polarion** → **Import to Polarion**
6. Map columns and import

### Step 4: Verify Import

After import, verify:
1. All 40 test cases are created
2. Test case IDs are correct (TC-GRPC-001 through TC-GRPC-103)
3. All fields are populated correctly
4. Links and references are intact
5. Custom fields are set properly

### Step 5: Post-Import Cleanup

1. Review any import warnings or errors
2. Manually fix any formatting issues
3. Add any missing relationships or links
4. Set appropriate permissions
5. Notify team members

---

## Method 2: Polarion REST API

### Overview
The Polarion REST API provides programmatic access for creating and managing test cases. This method is ideal for automation and CI/CD integration.

### Prerequisites
- Polarion REST API access enabled
- API credentials (username/password or API token)
- Python 3.7+ or similar programming environment
- `requests` library for Python

### Step 1: Set Up API Access

1. **Obtain API Credentials**:
   ```bash
   # Set environment variables
   export POLARION_URL="https://your-polarion-instance.com"
   export POLARION_USER="your-username"
   export POLARION_PASSWORD="your-password"
   export POLARION_PROJECT="your-project-id"
   ```

2. **Test API Connection**:
   ```python
   import requests
   from requests.auth import HTTPBasicAuth
   
   url = f"{POLARION_URL}/polarion/rest/v1/projects/{POLARION_PROJECT}"
   auth = HTTPBasicAuth(POLARION_USER, POLARION_PASSWORD)
   
   response = requests.get(url, auth=auth)
   if response.status_code == 200:
       print("API connection successful")
   else:
       print(f"Connection failed: {response.status_code}")
   ```

### Step 2: Create Python Upload Script

See [`polarion_api_upload.py`](polarion_api_upload.py) for complete implementation.

**Key Script Components**:

```python
import requests
import json
from requests.auth import HTTPBasicAuth

class PolarionAPI:
    def __init__(self, base_url, project_id, username, password):
        self.base_url = base_url
        self.project_id = project_id
        self.auth = HTTPBasicAuth(username, password)
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
    
    def create_test_case(self, test_case_data):
        """Create a single test case in Polarion"""
        url = f"{self.base_url}/polarion/rest/v1/projects/{self.project_id}/workitems"
        
        payload = {
            "type": "testcase",
            "title": test_case_data["title"],
            "description": {
                "type": "text/html",
                "value": test_case_data["description"]
            },
            "customFields": {
                "testSteps": test_case_data["test_steps"],
                "expectedResults": test_case_data["expected_results"],
                "priority": test_case_data["priority"],
                "component": test_case_data["component"],
                "testType": test_case_data["test_type"],
                "automationStatus": test_case_data.get("automation_status", "To Be Automated"),
                "fsal": test_case_data.get("fsal", "Both"),
                "requirementId": test_case_data.get("requirement_id", "")
            }
        }
        
        response = requests.post(url, auth=self.auth, headers=self.headers, json=payload)
        
        if response.status_code == 201:
            return response.json()
        else:
            raise Exception(f"Failed to create test case: {response.status_code} - {response.text}")
    
    def bulk_create_test_cases(self, test_cases):
        """Create multiple test cases"""
        results = []
        for tc in test_cases:
            try:
                result = self.create_test_case(tc)
                results.append({"success": True, "id": result["id"], "title": tc["title"]})
                print(f"✓ Created: {tc['title']}")
            except Exception as e:
                results.append({"success": False, "title": tc["title"], "error": str(e)})
                print(f"✗ Failed: {tc['title']} - {e}")
        return results
```

### Step 3: Prepare Test Case Data

Convert markdown test cases to JSON format:

```python
test_cases = [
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
            - All management RPCs respond correctly
            - Response times are within acceptable limits
            - No errors in ganesha.log
        """,
        "priority": "High",
        "component": "gRPC Core",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "requirement_id": "R1"
    },
    # Add remaining 39 test cases...
]
```

### Step 4: Execute Upload

```python
# Initialize API client
api = PolarionAPI(
    base_url=os.getenv("POLARION_URL"),
    project_id=os.getenv("POLARION_PROJECT"),
    username=os.getenv("POLARION_USER"),
    password=os.getenv("POLARION_PASSWORD")
)

# Upload test cases
results = api.bulk_create_test_cases(test_cases)

# Print summary
success_count = sum(1 for r in results if r["success"])
print(f"\nUpload complete: {success_count}/{len(test_cases)} test cases created successfully")
```

### Step 5: Error Handling and Retry

```python
def upload_with_retry(api, test_cases, max_retries=3):
    """Upload with automatic retry on failure"""
    failed_cases = []
    
    for tc in test_cases:
        for attempt in range(max_retries):
            try:
                api.create_test_case(tc)
                print(f"✓ Created: {tc['title']}")
                break
            except Exception as e:
                if attempt == max_retries - 1:
                    failed_cases.append({"test_case": tc, "error": str(e)})
                    print(f"✗ Failed after {max_retries} attempts: {tc['title']}")
                else:
                    print(f"⚠ Retry {attempt + 1}/{max_retries}: {tc['title']}")
                    time.sleep(2)  # Wait before retry
    
    return failed_cases
```

---

## Method 3: Polarion CLI

### Overview
Polarion CLI provides command-line tools for managing work items. This method is good for scripting and automation without writing custom code.

### Prerequisites
- Polarion CLI installed
- CLI configured with credentials
- Access to Polarion project

### Step 1: Install Polarion CLI

```bash
# Download Polarion CLI from your Polarion instance
# Installation location varies by OS

# Linux/Mac
sudo dpkg -i polarion-cli.deb
# or
sudo rpm -i polarion-cli.rpm

# Windows
# Run polarion-cli-installer.exe
```

### Step 2: Configure CLI

```bash
# Configure connection
polarion-cli config set url https://your-polarion-instance.com
polarion-cli config set project your-project-id
polarion-cli config set username your-username
polarion-cli config set password your-password

# Test connection
polarion-cli test-connection
```

### Step 3: Create Test Cases via CLI

**Single Test Case**:
```bash
polarion-cli workitem create \
  --type testcase \
  --title "Verify gRPC Local Communication via Unix Domain Socket" \
  --description "Verify that NFS-Ganesha services can communicate locally..." \
  --field priority=High \
  --field component="gRPC Core" \
  --field testType=Functional \
  --field automationStatus="To Be Automated"
```

**Bulk Upload from JSON**:
```bash
# Create JSON file with test cases
cat > test_cases.json << 'EOF'
[
  {
    "type": "testcase",
    "title": "Verify gRPC Local Communication via Unix Domain Socket",
    "description": "Verify that NFS-Ganesha services...",
    "fields": {
      "priority": "High",
      "component": "gRPC Core",
      "testType": "Functional"
    }
  }
]
EOF

# Import from JSON
polarion-cli workitem import --file test_cases.json
```

**Bulk Upload from CSV**:
```bash
polarion-cli workitem import \
  --file polarion_test_cases.csv \
  --format csv \
  --mapping mapping.json
```

### Step 4: Create Upload Script

```bash
#!/bin/bash
# upload_test_cases.sh

set -e

PROJECT_ID="nfs-ganesha-grpc"
CSV_FILE="polarion_test_cases.csv"

echo "Starting test case upload to Polarion..."

# Verify CLI is configured
if ! polarion-cli test-connection; then
    echo "Error: Cannot connect to Polarion"
    exit 1
fi

# Import test cases
echo "Importing test cases from $CSV_FILE..."
polarion-cli workitem import \
    --project "$PROJECT_ID" \
    --file "$CSV_FILE" \
    --format csv \
    --skip-errors \
    --log upload.log

# Check results
if [ $? -eq 0 ]; then
    echo "✓ Upload completed successfully"
    echo "Check upload.log for details"
else
    echo "✗ Upload failed"
    echo "Check upload.log for errors"
    exit 1
fi
```

---

## Best Practices

### 1. Data Preparation
- ✅ **Validate data** before upload (check for missing required fields)
- ✅ **Use consistent formatting** across all test cases
- ✅ **Test with small batch** first (5-10 test cases)
- ✅ **Backup existing data** before bulk operations
- ✅ **Use unique IDs** to avoid duplicates

### 2. Upload Process
- ✅ **Upload during off-peak hours** to minimize impact
- ✅ **Monitor progress** and check for errors
- ✅ **Verify results** after upload
- ✅ **Keep upload logs** for troubleshooting
- ✅ **Have rollback plan** in case of issues

### 3. Error Handling
- ✅ **Implement retry logic** for transient failures
- ✅ **Log all errors** with details
- ✅ **Handle partial failures** gracefully
- ✅ **Validate data** before and after upload
- ✅ **Test error scenarios** before production upload

### 4. Maintenance
- ✅ **Version control** your upload scripts and CSV files
- ✅ **Document custom fields** and their usage
- ✅ **Keep mapping files** updated
- ✅ **Regular backups** of Polarion data
- ✅ **Audit trail** of all uploads

### 5. Security
- ✅ **Use API tokens** instead of passwords when possible
- ✅ **Store credentials securely** (environment variables, secrets manager)
- ✅ **Limit API permissions** to minimum required
- ✅ **Rotate credentials** regularly
- ✅ **Audit API access** logs

---

## Troubleshooting

### Common Issues and Solutions

#### Issue 1: CSV Import Fails with "Invalid Format"
**Symptoms**: Import fails with format error
**Solutions**:
- Verify CSV encoding is UTF-8
- Check for special characters in content
- Ensure all required columns are present
- Validate column headers match Polarion fields
- Remove any BOM (Byte Order Mark) from file

#### Issue 2: API Authentication Fails
**Symptoms**: 401 Unauthorized error
**Solutions**:
- Verify credentials are correct
- Check if API access is enabled for your account
- Ensure API token hasn't expired
- Verify Polarion URL is correct
- Check network connectivity and firewall rules

#### Issue 3: Test Cases Created but Fields Missing
**Symptoms**: Test cases exist but some fields are empty
**Solutions**:
- Verify custom fields are configured in Polarion
- Check field mapping in import configuration
- Ensure field names match exactly (case-sensitive)
- Verify field types are compatible
- Check field permissions

#### Issue 4: Duplicate Test Cases Created
**Symptoms**: Multiple test cases with same content
**Solutions**:
- Use unique Work Item IDs
- Check for duplicate entries in CSV
- Implement duplicate detection in upload script
- Use update instead of create for existing items
- Clean up duplicates using Polarion query

#### Issue 5: Performance Issues During Upload
**Symptoms**: Upload is very slow or times out
**Solutions**:
- Reduce batch size (upload in smaller chunks)
- Upload during off-peak hours
- Increase timeout values
- Use bulk API endpoints if available
- Check Polarion server performance

#### Issue 6: Special Characters Not Displaying Correctly
**Symptoms**: Special characters appear as garbled text
**Solutions**:
- Ensure CSV file is UTF-8 encoded
- Use HTML entities for special characters
- Check Polarion's character encoding settings
- Test with simple ASCII first
- Use API with proper encoding headers

---

## Recommended Workflow

### Initial Upload (All 40 Test Cases)

**Phase 1: Preparation** (1-2 hours)
1. Review test case document
2. Create CSV file from markdown
3. Validate CSV format and content
4. Test upload with 5 sample test cases
5. Review and fix any issues

**Phase 2: Bulk Upload** (30 minutes)
1. Upload all 40 test cases via CSV import
2. Monitor upload progress
3. Review import log for errors
4. Verify test cases in Polarion

**Phase 3: Verification** (1 hour)
1. Check all 40 test cases are created
2. Verify all fields are populated correctly
3. Test links and relationships
4. Fix any formatting issues
5. Set appropriate permissions

**Phase 4: Documentation** (30 minutes)
1. Document any issues encountered
2. Update upload procedures if needed
3. Notify team of completion
4. Archive upload files and logs

### Ongoing Updates

**For Individual Test Case Updates**:
- Use Polarion Web UI for quick edits
- Use API for programmatic updates
- Keep changes tracked in version control

**For Bulk Updates**:
- Export current test cases
- Make changes in CSV
- Re-import with update mode
- Verify changes

---

## Next Steps

1. **Choose your upload method** based on your needs:
   - CSV Import for initial bulk upload
   - REST API for automation
   - CLI for scripting

2. **Prepare your data**:
   - Use provided CSV template
   - Validate all required fields
   - Test with small batch

3. **Execute upload**:
   - Follow step-by-step instructions
   - Monitor for errors
   - Verify results

4. **Set up automation** (optional):
   - Implement API upload script
   - Integrate with CI/CD
   - Schedule regular updates

---

## Support and Resources

### Polarion Documentation
- Polarion REST API Documentation
- Polarion CSV Import Guide
- Polarion CLI Reference

### Project Resources
- Test Case Document: [`nfs_ganesha_grpc_test_cases.md`](nfs_ganesha_grpc_test_cases.md)
- CSV Template: [`polarion_test_cases.csv`](polarion_test_cases.csv)
- API Upload Script: [`polarion_api_upload.py`](polarion_api_upload.py)

### Contact
For questions or issues:
- Project Team: [team-email]
- Polarion Admin: [admin-email]
- Documentation: [wiki-link]

---

## Appendix: Field Mapping Reference

### Standard Polarion Fields

| CSV Column | Polarion Field | Type | Required | Example |
|------------|----------------|------|----------|---------|
| Work Item ID | id | String | Yes | TC-GRPC-001 |
| Title | title | String | Yes | Verify gRPC Local Communication |
| Description | description | Text/HTML | Yes | Verify that NFS-Ganesha... |
| Test Steps | testSteps | Text/HTML | Yes | 1. Deploy...<br>2. Verify... |
| Expected Results | expectedResults | Text/HTML | Yes | - Server binds successfully... |
| Priority | priority | Enum | Yes | Critical, High, Medium, Low |
| Status | status | Enum | Yes | Draft, Ready, Approved |
| Component | component | String | No | gRPC Core, ExportMgr |
| Test Type | testType | Enum | No | Functional, Performance |

### Custom Fields (Project-Specific)

| CSV Column | Polarion Field | Type | Required | Example |
|------------|----------------|------|----------|---------|
| Automation Status | automationStatus | Enum | No | To Be Automated, Automated |
| FSAL | fsal | String | No | CephFS, GPFS, Both |
| Requirement ID | requirementId | String | No | R1, R2, G1 |
| Test Layer | testLayer | Enum | No | Unit, Integration, System |
| Risk Category | riskCategory | String | No | Dynamic Export, Grace Recovery |
| Preconditions | preconditions | Text | No | NFS-Ganesha compiled with... |
| Test Data | testData | Text | No | Sample export configurations |

---

**Document Version**: 1.0  
**Last Updated**: June 2026  
**Maintained By**: Test Team