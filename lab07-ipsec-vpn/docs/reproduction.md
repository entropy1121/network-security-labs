# 实施步骤与复现说明

1. 在 Packet Tracer 9.0.1 打开 [脱敏工程](../topology/Lab07_IPsec_VPN_public.pkt)。拓扑及各接口以 [配置文件](../configs/) 与实验报告为准，SW Fa0/1 为 Trunk，Fa0/2、3 为 VLAN 10，Fa0/24 为 VLAN 100。
2. 检查 VLAN 10/100 已创建且 Trunk 在生成树中转发；核对 R4 子接口 dot1Q 10/100、EIGRP AS 100、R1/R3 RIPv2 与三台默认路由。
3. 公共副本已删除双端预共享密钥。仅在隔离实验环境中，为 R1 与 R2 分别配置同一个临时教学密钥，分别指向 200.100.24.2 和 200.100.14.1；检查镜像选择器、变换集及 Fa0/0 的 Crypto Map。
4. 使用 R3 的交互式 Extended Ping，指定源 192.168.3.1、目标 192.168.2.1；记录双端 `show crypto isakmp sa` 与 `show crypto ipsec sa`。不同运行的 SPI 和计数会变化。
5. 检查 R1 Fa0/0 的 outside 入站 ACL，再复测公网及 VPN；`show access-lists` 的计数应以本次实际输出为准。Simulation PDU 与真正抓包应分别标注。

公开副本去除了敏感字段，未重新运行完整验证；原始实验结果详见 [CLI](../evidence/cli/) 和 [报告](../report/Lab07_IPsec_VPN_report_public.pdf)。
