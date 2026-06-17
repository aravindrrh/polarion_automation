# NFS-Ganesha gRPC Test Cases - Polarion Upload

This directory contains all files needed to upload NFS-Ganesha gRPC migration test cases to Polarion.

## Files

- **polarion_api_upload.py** - Python script to upload test cases via Polarion REST API
- **test_cases.json** - Test case data in JSON format (currently has 3 sample test cases)
- **.env** - Environment configuration (Polarion URL and access token)
- **nfs_ganesha_grpc_test_cases.md** - Complete test case documentation (40 test cases)
- **polarion_upload_guide.md** - Detailed guide for uploading to Polarion
- **polarion_templates_and_scripts.md** - Templates and additional scripts

## Quick Start

### 1. Install Dependencies

```bash
cd /Users/arunravi/work/polarion
pip install requests python-dotenv
```

### 2. Verify Configuration

Your `.env` file should contain:
```
POLARION_URL=https://polarion.engineering.redhat.com/
POLARION_ACCESS_TOKEN=your_token_here
```

Optional: Add project name (defaults to Red_Hat_Ceph_Storage)
```
POLARION_PROJECT=Red_Hat_Ceph_Storage
```

### 3. Test with Sample Test Cases

Run the script with the 3 sample test cases:

```bash
python polarion_api_upload.py
```

This will:
1. Create the requirement "Ceph-NFS-Ganesha-GRPC"
2. Upload 3 sample test cases
3. Link them to the requirement

### 4. Upload All 40 Test Cases

To upload all 40 test cases, you need to:

1. **Option A: Manually create test_cases.json** with all 40 test cases from `nfs_ganesha_grpc_test_cases.md`

2. **Option B: Use CSV import** (recommended for bulk upload)
   - See `polarion_upload_guide.md` for CSV import instructions

## What the Script Does

1. **Connects to Polarion** using your access token
2. **Creates Requirement**: "Ceph-NFS-Ganesha-GRPC" (if it doesn't exist)
3. **Uploads Test Cases**: Creates each test case from test_cases.json
4. **Links Test Cases**: Automatically links all test cases to the requirement
5. **Reports Results**: Shows success/failure for each test case

## Project Structure

```
Project: Red Hat Ceph Storage
└── Requirement: Ceph-NFS-Ganesha-GRPC
    ├── TC-GRPC-001: Verify gRPC Local Communication via Unix Domain Socket
    ├── TC-GRPC-002: Verify gRPC Local Communication via TCP Loopback
    ├── TC-GRPC-003: Verify ExportMgr Service Operations
    └── ... (37 more test cases)
```

## Test Case Categories

The 40 test cases cover:

1. **gRPC Local Communication (R1)** - 3 test cases
2. **gRPC Inter-Node Communication (R2)** - 3 test cases
3. **Protocol Buffer API Validation (R3)** - 2 test cases
4. **Authentication & Security (R4)** - 3 test cases
5. **D-Bus to gRPC Parity (G1)** - 5 test cases
6. **Cluster & HA Testing (G2)** - 4 test cases
7. **Performance & Load Testing (G4)** - 4 test cases
8. **Protocol Regression Testing** - 4 test cases
9. **Build and Configuration** - 4 test cases
10. **CephCI Integration** - 4 test cases
11. **Error Handling and Edge Cases** - 4 test cases

## Troubleshooting

### Authentication Error
```
✗ API connection failed: 401
```
**Solution**: Check that your POLARION_ACCESS_TOKEN in .env is valid and not expired.

### Connection Error
```
✗ Connection error: ...
```
**Solution**: 
- Verify you're on Red Hat network or VPN
- Check POLARION_URL is correct
- Test connection: `curl https://polarion.engineering.redhat.com/`

### Test Case Creation Failed
```
✗ Failed to create test case: 400
```
**Solution**: 
- Check test case data format in test_cases.json
- Verify all required fields are present
- Check Polarion project permissions

### Module Not Found: dotenv
```
ModuleNotFoundError: No module named 'dotenv'
```
**Solution**: Install python-dotenv
```bash
pip install python-dotenv
```

## Next Steps

1. **Test the upload** with the 3 sample test cases
2. **Verify in Polarion** that test cases were created correctly
3. **Prepare full test_cases.json** with all 40 test cases
4. **Upload all test cases** to Polarion
5. **Review and organize** test cases in Polarion

## Support

For questions or issues:
- Review `polarion_upload_guide.md` for detailed instructions
- Check `nfs_ganesha_grpc_test_cases.md` for complete test case details
- Contact: aravindrrh@redhat.com

## Commands Summary

```bash
# Install dependencies
pip install requests python-dotenv

# Test connection and upload sample test cases
python polarion_api_upload.py

# Check what will be uploaded
cat test_cases.json | python -m json.tool

# View environment configuration
cat .env
```

---

**Project**: Red Hat Ceph Storage  
**Requirement**: Ceph-NFS-Ganesha-GRPC  
**Total Test Cases**: 40  
**Current Sample**: 3