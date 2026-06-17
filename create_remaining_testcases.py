#!/usr/bin/env python3
"""
Create testcases_all.json with the remaining 37 test cases
(excluding the 3 already uploaded)
"""

import json

# Remaining 37 test cases (4-40)
remaining_test_cases = [
    # Test Case 4
    {
        "title": "Verify gRPC Communication Between Cluster Nodes",
        "description": "Verify that NFS-Ganesha nodes in a cluster can communicate with each other using gRPC over TCP.",
        "test_steps": "1. Deploy 3-node NFS-Ganesha cluster with gRPC enabled\n2. Verify gRPC servers on all nodes are listening on cluster network\n3. From node1, execute admin RPC targeting node2\n4. From node2, execute admin RPC targeting node3\n5. Verify bidirectional communication between all node pairs\n6. Check gRPC connection metrics and health status",
        "expected_results": "- All nodes can establish gRPC connections to each other\n- RPCs execute successfully across nodes\n- Connection pooling works correctly\n- No connection timeouts or failures\n- Cluster state is consistent across all nodes",
        "priority": "Critical",
        "component": "gRPC Cluster",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Multi-node NFS-Ganesha cluster deployed\n- gRPC configured for inter-node communication\n- Network connectivity between nodes verified",
        "test_data": "N/A"
    },
    # Test Case 5
    {
        "title": "Verify Grace Period Coordination via gRPC",
        "description": "Verify that grace period state is correctly coordinated between cluster nodes using gRPC messages.",
        "test_steps": "1. Establish NFS clients with file locks on node1\n2. Initiate grace period on node1 via gRPC Admin.GracePeriod\n3. Verify grace period notification propagates to node2 and node3 via gRPC\n4. Verify all nodes enter grace period state\n5. Verify clients can reclaim locks during grace period\n6. Wait for grace period expiration\n7. Verify all nodes exit grace period synchronously",
        "expected_results": "- Grace period state propagates to all cluster nodes via gRPC\n- All nodes honor grace period restrictions\n- Lock reclaim succeeds during grace period\n- Grace period expiration is coordinated across cluster\n- No lock state inconsistencies between nodes",
        "priority": "Critical",
        "component": "Grace Management",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Multi-node cluster with shared grace database\n- Active NFS clients with locks",
        "test_data": "N/A"
    },
    # Test Case 6
    {
        "title": "Verify Export Coordination in Multi-Node Cluster",
        "description": "Verify that export add/remove/update operations are coordinated across cluster nodes via gRPC.",
        "test_steps": "1. From node1, add new export via gRPC ExportMgr.AddExport\n2. Verify export appears on node2 and node3 within 5 seconds\n3. Mount export from client via node2\n4. From node3, update export configuration via gRPC\n5. Verify updated config is visible on all nodes\n6. From node1, remove export via gRPC\n7. Verify export is removed from all nodes\n8. Verify client mount becomes inaccessible",
        "expected_results": "- Export changes propagate to all nodes via gRPC notifications\n- Export configuration remains consistent across cluster\n- Active client connections are handled gracefully during updates\n- No split-brain scenarios occur\n- All nodes reflect identical export list",
        "priority": "High",
        "component": "ExportMgr Cluster",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Multi-node cluster operational\n- Shared export configuration backend",
        "test_data": "Sample export configurations"
    },
    # Test Case 7
    {
        "title": "Verify Protocol Buffer Schema Compatibility",
        "description": "Verify that protocol buffer schemas are correctly defined and backward compatible.",
        "test_steps": "1. Compile all .proto files and verify no syntax errors\n2. Generate Python client stubs from .proto files\n3. Execute sample RPCs using generated Python clients\n4. Verify request/response serialization works correctly\n5. Test with older proto version to verify backward compatibility\n6. Verify field additions don't break existing clients",
        "expected_results": "- All .proto files compile without errors\n- Generated code is syntactically correct\n- Serialization/deserialization works correctly\n- Backward compatibility is maintained\n- Optional fields handle missing values gracefully",
        "priority": "High",
        "component": "Protocol Buffers",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Access to .proto files\n- Protocol buffer compiler available",
        "test_data": "Sample .proto files"
    },
    # Test Case 8
    {
        "title": "Verify gRPC API Contract Tests",
        "description": "Verify that gRPC APIs conform to defined contracts and return expected data structures.",
        "test_steps": "1. For each gRPC service execute each RPC method with valid inputs\n2. Verify response structure matches proto definition\n3. Verify all required fields are populated\n4. Verify data types are correct\n5. Test error cases with invalid inputs\n6. Verify appropriate error codes are returned",
        "expected_results": "- All RPCs return responses matching proto schema\n- Required fields are always present\n- Optional fields are handled correctly\n- Error responses include meaningful error messages\n- Status codes follow gRPC conventions",
        "priority": "High",
        "component": "gRPC APIs",
        "test_type": "Contract",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- API contract specifications available",
        "test_data": "Valid and invalid RPC payloads"
    },
    # Test Case 9
    {
        "title": "Verify mTLS Authentication Between Nodes",
        "description": "Verify that mutual TLS authentication is enforced for inter-node gRPC communication.",
        "test_steps": "1. Configure cluster with mTLS enabled\n2. Verify node1 can connect to node2 with valid certificates\n3. Attempt connection with invalid certificate - verify rejection\n4. Attempt connection without client certificate - verify rejection\n5. Test with expired certificate - verify rejection",
        "expected_results": "- Connections with valid certificates succeed\n- Connections with invalid/missing/expired certificates are rejected\n- Certificate validation errors are logged\n- No plaintext communication occurs",
        "priority": "Critical",
        "component": "Security",
        "test_type": "Security",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Multi-node cluster with mTLS configured\n- Valid certificates deployed",
        "test_data": "Valid and invalid TLS certificates"
    },
    # Test Case 10
    {
        "title": "Verify Admin RPC Authorization",
        "description": "Verify that admin RPCs require proper authorization and unauthorized requests are rejected.",
        "test_steps": "1. Execute admin RPC with valid credentials - verify success\n2. Execute admin RPC without credentials - verify UNAUTHENTICATED\n3. Execute admin RPC with invalid credentials - verify rejection\n4. Execute read-only RPC with read-only credentials - verify success\n5. Execute write RPC with read-only credentials - verify PERMISSION_DENIED",
        "expected_results": "- Valid credentials allow authorized operations\n- Missing credentials result in UNAUTHENTICATED error\n- Invalid credentials result in UNAUTHENTICATED error\n- Insufficient permissions result in PERMISSION_DENIED error",
        "priority": "High",
        "component": "Security",
        "test_type": "Security",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC authorization enabled",
        "test_data": "Valid and invalid credentials"
    },
    # Test Case 11
    {
        "title": "Verify TLS Encryption for Inter-Node Communication",
        "description": "Verify that all inter-node gRPC communication is encrypted using TLS.",
        "test_steps": "1. Configure cluster with TLS encryption\n2. Start packet capture on cluster network\n3. Execute admin RPCs between nodes\n4. Stop packet capture and analyze\n5. Verify all gRPC traffic is encrypted\n6. Verify TLS handshake occurs for each connection",
        "expected_results": "- All gRPC traffic is encrypted\n- No plaintext protocol buffer messages visible\n- TLS version is 1.2 or higher\n- Strong cipher suites are used",
        "priority": "High",
        "component": "Security",
        "test_type": "Security",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Multi-node cluster with TLS enabled\n- Packet capture capability",
        "test_data": "N/A"
    },
    # Test Case 12
    {
        "title": "Verify ClientMgr API Parity",
        "description": "Verify that gRPC ClientMgr APIs provide functional parity with D-Bus ClientMgr APIs.",
        "test_steps": "1. Execute ClientMgr.ShowClients via gRPC\n2. Compare output with D-Bus ShowClients\n3. Verify all client information is present\n4. Execute ClientMgr.RemoveClient via gRPC\n5. Verify client is disconnected\n6. Execute ClientMgr.GetClientStats via gRPC",
        "expected_results": "- gRPC ShowClients returns same information as D-Bus\n- Client removal works identically\n- Statistics are accurate and complete\n- No functionality regression",
        "priority": "Critical",
        "component": "ClientMgr",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Active NFS clients",
        "test_data": "N/A"
    },
    # Test Case 13
    {
        "title": "Verify ExportMgr API Parity",
        "description": "Verify that gRPC ExportMgr APIs provide functional parity with D-Bus ExportMgr APIs.",
        "test_steps": "1. Execute all ExportMgr operations via gRPC\n2. Compare behavior with D-Bus equivalents\n3. Verify export lifecycle is identical\n4. Test edge cases\n5. Verify error handling matches D-Bus",
        "expected_results": "- All gRPC ExportMgr operations behave identically to D-Bus\n- Export configuration format is compatible\n- Error messages are equivalent or improved",
        "priority": "Critical",
        "component": "ExportMgr",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled",
        "test_data": "Export configurations"
    },
    # Test Case 14
    {
        "title": "Verify Admin API Parity",
        "description": "Verify that gRPC Admin APIs provide functional parity with D-Bus Admin APIs.",
        "test_steps": "1. Execute Admin.Shutdown via gRPC\n2. Verify graceful shutdown matches D-Bus\n3. Execute Admin.GracePeriod via gRPC\n4. Execute Admin.Reload via gRPC\n5. Test all admin commands",
        "expected_results": "- All admin operations behave identically to D-Bus\n- Shutdown is graceful\n- Grace period coordination works\n- Configuration reload is seamless",
        "priority": "High",
        "component": "Admin",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled",
        "test_data": "N/A"
    },
    # Test Case 15
    {
        "title": "Verify Log Management API Parity",
        "description": "Verify that gRPC Log management APIs provide functional parity with D-Bus Log APIs.",
        "test_steps": "1. Execute Log.SetLogLevel via gRPC\n2. Verify log level changes take effect\n3. Execute Log.GetLogLevel via gRPC\n4. Test log level persistence\n5. Compare with D-Bus behavior",
        "expected_results": "- Log level changes work identically to D-Bus\n- All log components are accessible\n- Log level queries return accurate information",
        "priority": "Medium",
        "component": "Log Management",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled",
        "test_data": "N/A"
    },
    # Test Case 16
    {
        "title": "Verify Stats API Parity",
        "description": "Verify that gRPC statistics APIs provide functional parity with D-Bus statistics APIs.",
        "test_steps": "1. Generate NFS I/O load\n2. Execute Stats.GetIOStats via gRPC\n3. Verify statistics are accurate\n4. Execute Stats.ResetStats via gRPC\n5. Compare with D-Bus version",
        "expected_results": "- gRPC statistics match D-Bus statistics\n- All counters are present and accurate\n- Statistics reset works correctly",
        "priority": "Medium",
        "component": "Statistics",
        "test_type": "Functional",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Active NFS I/O",
        "test_data": "N/A"
    },
    # Test Case 17
    {
        "title": "Verify CephFS HA Failover with gRPC",
        "description": "Verify that CephFS NFS HA failover works correctly with gRPC communication.",
        "test_steps": "1. Deploy CephFS NFS cluster with ingress VIP\n2. Mount NFS export via VIP\n3. Start continuous I/O operations\n4. Simulate failure of active gateway\n5. Verify VIP fails over\n6. Verify gRPC grace period coordination\n7. Verify clients reclaim locks and resume I/O",
        "expected_results": "- VIP fails over within 30 seconds\n- gRPC grace period messages propagate\n- Clients successfully reclaim locks\n- I/O resumes without errors\n- No data loss or corruption",
        "priority": "Critical",
        "component": "HA/Failover",
        "test_type": "HA",
        "automation_status": "To Be Automated",
        "fsal": "CephFS",
        "preconditions": "- CephFS NFS cluster with ingress VIP\n- Multiple NFS gateway nodes",
        "test_data": "N/A"
    },
    # Test Case 18
    {
        "title": "Verify GPFS Multi-Node HA with gRPC",
        "description": "Verify that GPFS multi-node NFS cluster handles node failures correctly with gRPC.",
        "test_steps": "1. Deploy 3-node GPFS NFS cluster\n2. Mount exports from clients\n3. Start I/O operations\n4. Simulate node crash\n5. Verify gRPC cluster detects failure\n6. Verify remaining nodes continue\n7. Restart failed node\n8. Verify node rejoins cluster",
        "expected_results": "- Node failure detected within 10 seconds\n- Remaining nodes continue operation\n- Grace period coordination works\n- Failed node rejoins successfully\n- No split-brain scenarios",
        "priority": "Critical",
        "component": "HA/Failover",
        "test_type": "HA",
        "automation_status": "To Be Automated",
        "fsal": "GPFS",
        "preconditions": "- GPFS cluster with multiple NFS nodes\n- Shared GPFS filesystem",
        "test_data": "N/A"
    },
    # Test Case 19
    {
        "title": "Verify Export Edit During Active I/O",
        "description": "Verify that export configuration can be updated via gRPC while clients are actively performing I/O.",
        "test_steps": "1. Mount NFS export\n2. Start continuous I/O operations\n3. Update export configuration via gRPC\n4. Verify gRPC UpdateExport succeeds\n5. Verify changes propagate to all nodes\n6. Verify I/O continues without interruption",
        "expected_results": "- Export update succeeds during active I/O\n- Configuration changes propagate via gRPC\n- Active I/O is not disrupted\n- New configuration takes effect",
        "priority": "High",
        "component": "ExportMgr",
        "test_type": "HA",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS cluster operational\n- Active NFS clients with I/O",
        "test_data": "Export configuration changes"
    },
    # Test Case 20
    {
        "title": "Verify Network Partition Handling",
        "description": "Verify that cluster handles network partitions correctly with gRPC communication.",
        "test_steps": "1. Deploy 3-node cluster\n2. Create network partition\n3. Verify gRPC connections fail\n4. Verify majority partition continues\n5. Restore network\n6. Verify connections re-establish\n7. Verify cluster state reconciles",
        "expected_results": "- Network partition detected via gRPC failures\n- Majority partition continues operation\n- Network restoration triggers reconnection\n- Cluster state reconciles correctly",
        "priority": "High",
        "component": "Cluster",
        "test_type": "HA",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Multi-node cluster\n- Network isolation capability",
        "test_data": "N/A"
    },
    # Test Case 21
    {
        "title": "Verify gRPC Admin Performance Under Load",
        "description": "Verify that gRPC admin operations maintain acceptable performance under load.",
        "test_steps": "1. Establish baseline\n2. Generate load on gRPC admin endpoints\n3. Measure latency percentiles\n4. Measure throughput\n5. Monitor CPU and memory\n6. Compare with baseline",
        "expected_results": "- gRPC p99 latency < 100ms\n- No memory leaks\n- CPU usage reasonable\n- No connection failures",
        "priority": "High",
        "component": "Performance",
        "test_type": "Performance",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Performance testing tools available",
        "test_data": "N/A"
    },
    # Test Case 22
    {
        "title": "Verify Stats Collection Performance",
        "description": "Verify that statistics collection via gRPC does not impact NFS I/O performance.",
        "test_steps": "1. Run baseline I/O test\n2. Start continuous stats polling\n3. Run same I/O test\n4. Compare results\n5. Increase polling rate\n6. Measure impact",
        "expected_results": "- Stats collection at 1 req/sec has < 5% impact\n- Stats collection at 10 req/sec has < 10% impact\n- No I/O errors\n- Stats remain accurate",
        "priority": "Medium",
        "component": "Performance",
        "test_type": "Performance",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- NFS clients generating I/O",
        "test_data": "fio workload configurations"
    },
    # Test Case 23
    {
        "title": "Verify ShowClients Performance with Many Clients",
        "description": "Verify that ShowClients RPC performs acceptably with large numbers of connected clients.",
        "test_steps": "1. Connect 100 NFS clients\n2. Execute ShowClients and measure\n3. Increase to 500 clients\n4. Execute ShowClients and measure\n5. Increase to 1000 clients\n6. Verify response time scales linearly",
        "expected_results": "- ShowClients < 1 second for 100 clients\n- ShowClients < 5 seconds for 500 clients\n- ShowClients < 10 seconds for 1000 clients\n- No memory exhaustion",
        "priority": "Medium",
        "component": "Performance",
        "test_type": "Performance",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Capability to simulate many clients",
        "test_data": "N/A"
    },
    # Test Case 24
    {
        "title": "Verify Export Operations Performance",
        "description": "Verify that export add/remove operations via gRPC perform acceptably.",
        "test_steps": "1. Measure time to add 1 export\n2. Measure time to add 10 exports\n3. Measure time to add 100 exports\n4. Measure time to remove all exports\n5. Test concurrent export additions",
        "expected_results": "- Single export add < 500ms\n- 100 sequential adds < 60 seconds\n- Export removal fast\n- Concurrent additions work correctly",
        "priority": "Medium",
        "component": "Performance",
        "test_type": "Performance",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled",
        "test_data": "Export configuration templates"
    },
    # Test Case 25
    {
        "title": "Verify Cthon04 Test Suite with gRPC",
        "description": "Verify that NFS protocol compliance (Cthon04) is maintained with gRPC implementation.",
        "test_steps": "1. Mount NFS export\n2. Run complete Cthon04 test suite\n3. Verify all tests pass\n4. Compare results with baseline",
        "expected_results": "- All Cthon04 tests pass\n- No new failures compared to D-Bus\n- Test duration comparable\n- No protocol violations",
        "priority": "Critical",
        "component": "NFS Protocol",
        "test_type": "Regression",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Cthon04 test suite available",
        "test_data": "N/A"
    },
    # Test Case 26
    {
        "title": "Verify Pynfs Test Suite with gRPC",
        "description": "Verify that NFSv4 protocol compliance (pynfs) is maintained with gRPC implementation.",
        "test_steps": "1. Configure NFSv4 export\n2. Run pynfs test suite\n3. Verify test results\n4. Compare with baseline\n5. Investigate any new failures",
        "expected_results": "- Pynfs test pass rate >= baseline\n- No new critical failures\n- Known failures documented\n- NFSv4 protocol compliance maintained",
        "priority": "Critical",
        "component": "NFS Protocol",
        "test_type": "Regression",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC and NFSv4\n- Pynfs test suite available",
        "test_data": "N/A"
    },
    # Test Case 27
    {
        "title": "Verify Lock Tests with gRPC",
        "description": "Verify that NFS locking functionality works correctly with gRPC implementation.",
        "test_steps": "1. Mount NFS export from multiple clients\n2. Run multilock test suite\n3. Test exclusive locks\n4. Test shared locks\n5. Test lock upgrades and downgrades\n6. Test lock recovery after server restart",
        "expected_results": "- All lock tests pass\n- Lock semantics are correct\n- No lock leaks or deadlocks\n- Lock recovery works correctly",
        "priority": "Critical",
        "component": "NFS Locking",
        "test_type": "Regression",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Lock test tools available",
        "test_data": "N/A"
    },
    # Test Case 28
    {
        "title": "Verify POSIX Compliance with gRPC",
        "description": "Verify that POSIX filesystem semantics are maintained with gRPC implementation.",
        "test_steps": "1. Mount NFS export\n2. Run pjdfstest suite\n3. Verify all tests pass\n4. Compare with baseline\n5. Test specific POSIX operations",
        "expected_results": "- pjdfstest pass rate >= 95%\n- No regressions compared to D-Bus\n- POSIX semantics are correct\n- No data corruption",
        "priority": "High",
        "component": "POSIX Compliance",
        "test_type": "Regression",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- pjdfstest suite available",
        "test_data": "N/A"
    },
    # Test Case 29
    {
        "title": "Verify gRPC Build Configuration",
        "description": "Verify that NFS-Ganesha builds correctly with gRPC enabled.",
        "test_steps": "1. Clone NFS-Ganesha repository\n2. Configure build with -DUSE_GRPC=ON\n3. Verify gRPC dependencies detected\n4. Build NFS-Ganesha\n5. Verify build completes without errors\n6. Verify gRPC libraries are linked",
        "expected_results": "- Build completes successfully\n- gRPC libraries properly linked\n- No build warnings\n- Binary size reasonable\n- All gRPC features available",
        "priority": "Critical",
        "component": "Build System",
        "test_type": "Build",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Build environment configured\n- All dependencies available",
        "test_data": "N/A"
    },
    # Test Case 30
    {
        "title": "Verify Dual-Stack Build (D-Bus + gRPC)",
        "description": "Verify that NFS-Ganesha can be built with both D-Bus and gRPC enabled simultaneously.",
        "test_steps": "1. Configure build with both D-Bus and gRPC\n2. Build NFS-Ganesha\n3. Verify both are available at runtime\n4. Test D-Bus operations\n5. Test gRPC operations\n6. Verify no conflicts",
        "expected_results": "- Build completes successfully\n- Both D-Bus and gRPC work independently\n- No runtime conflicts\n- Configuration allows choosing IPC mechanism",
        "priority": "High",
        "component": "Build System",
        "test_type": "Build",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Build environment configured\n- Both dependencies available",
        "test_data": "N/A"
    },
    # Test Case 31
    {
        "title": "Verify CephFS Bootstrap Script with gRPC",
        "description": "Verify that CephFS NFS deployment via cephadm works with gRPC-enabled builds.",
        "test_steps": "1. Deploy NFS service via cephadm with gRPC image\n2. Verify NFS pods start successfully\n3. Verify gRPC is enabled\n4. Test NFS export creation\n5. Verify gRPC communication between pods\n6. Test HA failover",
        "expected_results": "- Deployment succeeds\n- gRPC properly configured\n- NFS service functional\n- HA works correctly\n- No D-Bus dependencies",
        "priority": "High",
        "component": "Deployment",
        "test_type": "Deployment",
        "automation_status": "To Be Automated",
        "fsal": "CephFS",
        "preconditions": "- Ceph cluster deployed\n- cephadm available",
        "test_data": "N/A"
    },
    # Test Case 32
    {
        "title": "Verify GPFS Bootstrap Script with gRPC",
        "description": "Verify that GPFS NFS deployment script works with gRPC.",
        "test_steps": "1. Update bootstrap script for gRPC\n2. Run bootstrap script\n3. Verify build completes\n4. Verify NFS service starts\n5. Test GPFS export creation\n6. Verify gRPC communication",
        "expected_results": "- Bootstrap script builds with gRPC\n- Deployment completes\n- NFS service functional with GPFS\n- gRPC communication works\n- No D-Bus dependencies",
        "priority": "High",
        "component": "Deployment",
        "test_type": "Deployment",
        "automation_status": "To Be Automated",
        "fsal": "GPFS",
        "preconditions": "- GPFS cluster deployed\n- Bootstrap script available",
        "test_data": "N/A"
    },
    # Test Case 33
    {
        "title": "Verify CephCI Tier0 Suite with gRPC",
        "description": "Verify that CephCI tier0 NFS test suite passes with gRPC-enabled NFS-Ganesha.",
        "test_steps": "1. Configure CephCI for gRPC NFS image\n2. Run tier0 NFS test suite\n3. Verify all tests pass\n4. Compare with baseline\n5. Investigate any failures",
        "expected_results": "- Tier0 suite passes completely\n- No new failures\n- Test duration comparable\n- All NFS operations work",
        "priority": "Critical",
        "component": "CephCI",
        "test_type": "Integration",
        "automation_status": "To Be Automated",
        "fsal": "CephFS",
        "preconditions": "- CephCI environment configured\n- gRPC NFS image available",
        "test_data": "N/A"
    },
    # Test Case 34
    {
        "title": "Verify CephCI Tier1 Suite with gRPC",
        "description": "Verify that CephCI tier1 NFS test suite passes with gRPC-enabled NFS-Ganesha.",
        "test_steps": "1. Configure CephCI for gRPC NFS image\n2. Run tier1 NFS test suite\n3. Verify all tests pass\n4. Compare with baseline",
        "expected_results": "- Tier1 suite passes completely\n- HA and failover tests work\n- Scale tests show no regression\n- No new failures",
        "priority": "High",
        "component": "CephCI",
        "test_type": "Integration",
        "automation_status": "To Be Automated",
        "fsal": "CephFS",
        "preconditions": "- CephCI environment configured\n- gRPC NFS image available",
        "test_data": "N/A"
    },
    # Test Case 35
    {
        "title": "Verify GPFS Upstream Suite with gRPC",
        "description": "Verify that GPFS upstream test suite passes with gRPC.",
        "test_steps": "1. Build NFS-Ganesha with gRPC for GPFS\n2. Run upstream test modules\n3. Verify all tests pass\n4. Compare with baseline",
        "expected_results": "- All upstream tests pass\n- No regressions in GPFS functionality\n- Lock tests work\n- HA scenarios pass",
        "priority": "Critical",
        "component": "CephCI",
        "test_type": "Integration",
        "automation_status": "To Be Automated",
        "fsal": "GPFS",
        "preconditions": "- CephCI nfs_upstream branch\n- GPFS cluster available",
        "test_data": "N/A"
    },
    # Test Case 36
    {
        "title": "Verify CephCI Scale Tests with gRPC",
        "description": "Verify that CephCI scale tests work with gRPC.",
        "test_steps": "1. Run scale tests with gRPC NFS\n2. Monitor gRPC stats collection\n3. Verify test completes\n4. Compare duration with baseline\n5. Verify no performance regression",
        "expected_results": "- Scale test completes successfully\n- gRPC stats collection works under load\n- No performance regression\n- No errors or timeouts",
        "priority": "High",
        "component": "CephCI",
        "test_type": "Scale",
        "automation_status": "To Be Automated",
        "fsal": "CephFS",
        "preconditions": "- CephCI environment with multiple clients\n- gRPC NFS image",
        "test_data": "N/A"
    },
    # Test Case 37
    {
        "title": "Verify gRPC Connection Failure Handling",
        "description": "Verify that NFS-Ganesha handles gRPC connection failures gracefully.",
        "test_steps": "1. Establish gRPC connections\n2. Simulate network failure\n3. Verify connection failure detected\n4. Verify error handling\n5. Verify retry logic\n6. Restore network\n7. Verify connections re-establish",
        "expected_results": "- Connection failures detected promptly\n- Error messages logged\n- Retry logic attempts reconnection\n- Connections recover automatically\n- No crashes or hangs",
        "priority": "High",
        "component": "Error Handling",
        "test_type": "Negative",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- Multi-node cluster operational",
        "test_data": "N/A"
    },
    # Test Case 38
    {
        "title": "Verify Invalid RPC Request Handling",
        "description": "Verify that invalid gRPC requests are handled correctly.",
        "test_steps": "1. Send RPC with invalid protobuf message\n2. Verify appropriate error returned\n3. Send RPC with missing required fields\n4. Send RPC with invalid field values\n5. Verify server remains stable",
        "expected_results": "- Invalid requests return appropriate error codes\n- Error messages are descriptive\n- Server does not crash\n- Subsequent valid requests work",
        "priority": "Medium",
        "component": "Error Handling",
        "test_type": "Negative",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled",
        "test_data": "Invalid protobuf messages"
    },
    # Test Case 39
    {
        "title": "Verify Resource Exhaustion Handling",
        "description": "Verify that NFS-Ganesha handles resource exhaustion gracefully with gRPC.",
        "test_steps": "1. Generate high concurrent gRPC request load\n2. Monitor memory usage\n3. Monitor connection pool exhaustion\n4. Verify server handles gracefully\n5. Verify server does not crash\n6. Reduce load and verify recovery",
        "expected_results": "- Server returns appropriate error codes when exhausted\n- No crashes or memory leaks\n- Server recovers when load decreases\n- Error messages logged",
        "priority": "Medium",
        "component": "Error Handling",
        "test_type": "Negative",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Ability to generate high load",
        "test_data": "N/A"
    },
    # Test Case 40
    {
        "title": "Verify Timeout Handling",
        "description": "Verify that gRPC request timeouts are handled correctly.",
        "test_steps": "1. Configure short gRPC timeout\n2. Execute RPC that takes longer than timeout\n3. Verify client receives DEADLINE_EXCEEDED\n4. Verify server cleans up operation\n5. Verify subsequent requests work",
        "expected_results": "- Timeout errors returned appropriately\n- Server-side cleanup occurs\n- No resource leaks\n- Subsequent operations succeed",
        "priority": "Medium",
        "component": "Error Handling",
        "test_type": "Negative",
        "automation_status": "To Be Automated",
        "fsal": "CephFS, GPFS",
        "preconditions": "- NFS-Ganesha with gRPC enabled\n- Ability to simulate slow operations",
        "test_data": "N/A"
    }
]

print(f"Creating testcases_all.json with {len(remaining_test_cases)} test cases...")

# Write to file
with open('/Users/arunravi/work/polarion/testcases_all.json', 'w') as f:
    json.dump(remaining_test_cases, f, indent=2)

print(f"✓ Complete! Created testcases_all.json")
print(f"Total test cases: {len(remaining_test_cases)}")
print("\nThese are test cases 4-40 (excluding the 3 already uploaded)")
print("\nTo upload:")
print("  cd /Users/arunravi/work/polarion")
print("  source venv/bin/activate")
print("  python polarion_api_upload.py")
print("\nNote: Update polarion_api_upload.py to use 'testcases_all.json' instead of 'test_cases.json'")

# Made with Bob
