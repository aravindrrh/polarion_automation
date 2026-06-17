 NFS-Ganesha with gRPC enabled
- Ability to generate high load

**Test Steps**:
1. Generate high concurrent gRPC request load (1000+ concurrent)
2. Monitor memory usage
3. Monitor connection pool exhaustion
4. Verify server handles gracefully (returns RESOURCE_EXHAUSTED)
5. Verify server does not crash
6. Reduce load and verify recovery

**Expected Results**:
- Server returns appropriate error codes when resources exhausted
- No crashes or memory leaks
- Server recovers when load decreases
- Error messages are logged

**Test Data**: N/A

---

### TC-GRPC-103: Verify Timeout Handling
**Test Case ID**: TC-GRPC-103  
**Component**: Error Handling  
**FSAL**: CephFS, GPFS  
**Priority**: Medium  
**Test Type**: Negative  
**Automation Status**: To Be Automated  
**Requirement**: R2  

**Description**:  
Verify that gRPC request timeouts are handled correctly.

**Preconditions**:
- NFS-Ganesha with gRPC enabled
- Ability to simulate slow operations

**Test Steps**:
1. Configure short gRPC timeout (e.g., 5 seconds)
2. Execute RPC that takes longer than timeout
3. Verify client receives DEADLINE_EXCEEDED error
4. Verify server cleans up operation correctly
5. Verify subsequent requests work normally

**Expected Results**:
- Timeout errors are returned appropriately
- Server-side cleanup occurs
- No resource leaks
- Subsequent operations succeed

**Test Data**: N/A

---

## Summary Statistics

### Test Cases by Category
- **Category 1: gRPC Local Communication**: 3 test cases
- **Category 2: gRPC Inter-Node Communication**: 3 test cases
- **Category 3: Protocol Buffer API Validation**: 2 test cases
- **Category 4: Authentication & Security**: 3 test cases
- **Category 5: D-Bus to gRPC Parity**: 5 test cases
- **Category 6: Cluster & HA Testing**: 4 test cases
- **Category 7: Performance & Load Testing**: 4 test cases
- **Category 8: Protocol Regression Testing**: 4 test cases
- **Category 9: Build and Configuration**: 4 test cases
- **Category 10: CephCI Integration**: 4 test cases
- **Category 11: Error Handling and Edge Cases**: 4 test cases

**Total Test Cases**: 40

### Test Cases by Priority
- **Critical**: 18 test cases
- **High**: 15 test cases
- **Medium**: 7 test cases

### Test Cases by FSAL
- **Both CephFS and GPFS**: 32 test cases
- **CephFS only**: 5 test cases
- **GPFS only**: 3 test cases

### Test Cases by Type
- **Functional**: 18 test cases
- **HA/Failover**: 4 test cases
- **Security**: 3 test cases
- **Performance**: 4 test cases
- **Regression**: 4 test cases
- **Build/Deployment**: 4 test cases
- **Integration**: 4 test cases
- **Negative/Error**: 4 test cases

---

## Appendix A: Polarion Field Mapping

### Standard Polarion Fields for Test Cases

| Polarion Field | Description | Example Value |
|----------------|-------------|---------------|
| **Work Item ID** | Unique identifier | TC-GRPC-001 |
| **Title** | Test case name | Verify gRPC Local Communication via Unix Domain Socket |
| **Description** | Detailed description | Verify that NFS-Ganesha services can communicate locally... |
| **Test Steps** | Step-by-step procedure | 1. Deploy NFS-Ganesha...<br>2. Verify gRPC server... |
| **Expected Results** | Expected outcome | gRPC server binds to UDS path successfully... |
| **Priority** | Test priority | Critical, High, Medium, Low |
| **Status** | Current status | Draft, Ready, Approved |
| **Component** | Component under test | gRPC Core, ExportMgr, ClientMgr |
| **Test Type** | Type of test | Functional, Performance, Security |
| **Automation Status** | Automation state | To Be Automated, Automated, Manual |
| **Preconditions** | Setup requirements | NFS-Ganesha compiled with -DUSE_GRPC=ON |
| **Test Data** | Required test data | Sample export configurations |

### Custom Fields for NFS-Ganesha Project

| Custom Field | Description | Example Value |
|--------------|-------------|---------------|
| **FSAL** | File System Abstraction Layer | CephFS, GPFS, Both |
| **Requirement ID** | Traceability to requirements | R1, R2, G1, G2 |
| **Test Layer** | Test pyramid layer | Unit, Integration, System, HA |
| **Risk Category** | Associated risk area | Dynamic Export, Grace Recovery, Stats Under Load |
| **CephCI Suite** | Associated CephCI test suite | tier0, tier1, upstream_nfs |
| **Baseline Comparison** | D-Bus baseline available | Yes, No |

---

## Appendix B: Test Case Template

```
### TC-GRPC-XXX: [Test Case Title]
**Test Case ID**: TC-GRPC-XXX  
**Component**: [Component Name]  
**FSAL**: [CephFS | GPFS | Both]  
**Priority**: [Critical | High | Medium | Low]  
**Test Type**: [Functional | Performance | Security | HA | etc.]  
**Automation Status**: [To Be Automated | Automated | Manual]  
**Requirement**: [R1, R2, etc.]  

**Description**:  
[Brief description of what is being tested and why]

**Preconditions**:
- [Precondition 1]
- [Precondition 2]

**Test Steps**:
1. [Step 1]
2. [Step 2]
3. [Step 3]

**Expected Results**:
- [Expected result 1]
- [Expected result 2]
- [Expected result 3]

**Test Data**: [Required test data or N/A]
```

---

## Appendix C: Traceability Matrix

| Requirement | Test Cases | Coverage |
|-------------|------------|----------|
| **R1: Local gRPC Communication** | TC-GRPC-001, TC-GRPC-002, TC-GRPC-003 | 3 tests |
| **R2: Inter-Node gRPC** | TC-GRPC-010, TC-GRPC-011, TC-GRPC-012, TC-GRPC-050, TC-GRPC-051, TC-GRPC-052, TC-GRPC-053, TC-GRPC-100, TC-GRPC-103 | 9 tests |
| **R3: Protobuf APIs** | TC-GRPC-020, TC-GRPC-021, TC-GRPC-101 | 3 tests |
| **R4: Authentication** | TC-GRPC-030, TC-GRPC-031, TC-GRPC-032 | 3 tests |
| **G1: Replace D-Bus** | TC-GRPC-003, TC-GRPC-011, TC-GRPC-012, TC-GRPC-040, TC-GRPC-041, TC-GRPC-042, TC-GRPC-043, TC-GRPC-044, TC-GRPC-052, TC-GRPC-070, TC-GRPC-071, TC-GRPC-072, TC-GRPC-073, TC-GRPC-080, TC-GRPC-081, TC-GRPC-082, TC-GRPC-083, TC-GRPC-090, TC-GRPC-091, TC-GRPC-092 | 20 tests |
| **G2: Secure Inter-Node** | TC-GRPC-030, TC-GRPC-032, TC-GRPC-050, TC-GRPC-051 | 4 tests |
| **G3: Standardize APIs** | TC-GRPC-021 | 1 test |
| **G4: Performance** | TC-GRPC-060, TC-GRPC-061, TC-GRPC-062, TC-GRPC-063, TC-GRPC-093, TC-GRPC-102 | 6 tests |

---

## Appendix D: Risk Coverage Matrix

| Risk Area | Test Cases | Mitigation |
|-----------|------------|------------|
| **Wrong Dynamic Export** | TC-GRPC-003, TC-GRPC-012, TC-GRPC-041, TC-GRPC-052 | Export coordination tests during I/O |
| **Grace/Lock Recovery** | TC-GRPC-011, TC-GRPC-050, TC-GRPC-051, TC-GRPC-072 | HA failover + lock tests |
| **Stats Under Load** | TC-GRPC-044, TC-GRPC-061, TC-GRPC-062, TC-GRPC-093 | Stats polling during scale tests |
| **Build Wrong IPC Stack** | TC-GRPC-080, TC-GRPC-081, TC-GRPC-082, TC-GRPC-083 | Build verification + bootstrap scripts |

---

## Document Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | June 2026 | Test Team | Initial test case document created from test plan |
