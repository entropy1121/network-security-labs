# Lab 07 · 基于路由器的 IPsec VPN

[课程实验总览](../README.md) · [实验报告（PDF）](report/Lab07_IPsec_VPN_report_public.pdf) · [代码与配置](configs/) · [验证记录](docs/acceptance_matrix.csv)

使用 Cisco Packet Tracer 9.0.1 构建四台 2811 路由器、2960 交换机和两台终端，复现 VLAN、动态路由、IKEv1 与站点间 ESP 隧道。原 GNS3 布线方案因缺少兼容授权 IOS 镜像未运行；本次结果来自 Packet Tracer 模拟环境。

## 结果与证据

- SW 的 VLAN 10/100 活跃，Fa0/1 802.1Q Trunk 的生成树转发列表为 1、10、100；EIGRP 100 邻接和总部 RIPv2 路由已观察。
- R3 以 192.168.3.1 为源访问 192.168.2.1：首次 4/5，复测 10/10；反向 5/5。R1 outside ACL 生效后公网与受保护业务均为 5/5。
- 双端 IKE SA 为 QM_IDLE/ACTIVE；R1 出站/R2 入站 SPI 为 `0x5C533690`，反向为 `0xAAE6FBE8`。两端封装/加密和解封/解密计数按阶段由 4 增至 14、19、24。
- Simulation PDU 分别显示内层 ICMP 和公网 ESP（协议 50）；反向 Trunk 帧显示 VLAN 10。截图不是 PCAP，不能据此断言各图属于同一报文事件。

## 文件索引

- [公开版实验报告（PDF）](report/Lab07_IPsec_VPN_report_public.pdf)
- [公开版 Packet Tracer 工程](topology/Lab07_IPsec_VPN_public.pkt)
- [设备配置（已移除预共享密钥）](configs/)
- [实施步骤与复现说明](docs/reproduction.md)
- [IPsec 报文分析](docs/ipsec-analysis.md)
- [R01–R20 验收矩阵](docs/acceptance_matrix.csv)
- [CLI 验证节选](evidence/cli/)；[Simulation 实际截图](evidence/screenshots/)

## 复现与限制

公开工程为本次保存工程的脱敏副本，已移除双端预共享密钥、终端模板自带账户字段及本机历史文件路径。打开后须在 R1、R2 重新配置相同的实验密钥，不能直接把脱敏副本视作已复测；源工程保留在本地。PC 和 Server 的地址及网关可从保存工程核对，未取得独立网关 Ping。未取得 PCAP、ACL 负向测试、完整同一报文事件链或 R2 两项独立加密策略 show 输出。R4 Fa0/1 父口和 R2/R3 未连接 Fa0/1 保留额外地址 `6.1.1.1/8`，不是课程设计地址。

3DES、SHA-1、DH 第 1 组和 Telnet 仅用于旧课件复现，不适合作为生产环境安全基线。所有实验仅在隔离仿真环境中进行。
