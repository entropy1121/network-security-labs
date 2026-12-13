# CXY Lab09–11 · CHR 实测和证据索引

2026-12-14 在隔离的 GNS3 2.2.61 工程中依次运行，设备为 RouterOS CHR 7.23.8，Lab10 另用 VPCS。证据保存在本机交付目录 CXY-Lab09-11/CHR-实测。各实验的原始串口、文本、PCAP 与运行拓扑 API 记录按实验分目录。Git 保存观察结果、证据名与 SHA-256。

| 实验 | 逐项结果 | 本机证据校验 |
| --- | --- | --- |
| Lab09 路由 | [结果](../lab09-asa-routing/evidence/chr-phase2-results.csv) | [SHA-256](../lab09-asa-routing/evidence/chr-phase2-sha256.csv) |
| Lab10 NAT 与 ACL | [结果](../lab10-asa-nat-acl/evidence/chr-phase2-results.csv) | [SHA-256](../lab10-asa-nat-acl/evidence/chr-phase2-sha256.csv) |
| Lab11 基础配置 | [结果](../lab11-asa-basic-configuration/evidence/chr-phase2-results.csv) | [SHA-256](../lab11-asa-basic-configuration/evidence/chr-phase2-sha256.csv) |

Lab09 保留初次 RIP 参数失败及修复后的复测。Lab10 导入所需的交换机端口名称沿用 Lab08 实际交付工程的字段。Lab11 保存首次 Telnet 登录和后续 SSH 会话经控制台返回的复测。第三阶段按这里的逐项结果编写和归档，原厂 ASA 的状态见[原厂记录](cxy-asa-labs.md)。
