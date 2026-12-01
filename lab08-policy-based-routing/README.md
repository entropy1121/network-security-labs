# Lab 08：策略路由（RouterOS 对照实验）

在隔离 GNS3 2.2.61 拓扑中，使用 MikroTik RouterOS CHR 7.23.8、GNS3 二层交换机与 VPCS 构建 14 节点、15 链路的策略路由对照实验。教师课件使用 Cisco IOSvL2/IOL；本实验结果不代表 Cisco 设备实测。

基线中，SW1 与 R1、R2 的 OSPF 邻居为 Full。PC2 的 VLAN10 策略使访问外网的第二跳从 R2 改为 R1，添加内网例外后访问 PC3 恢复直连。VLAN20 中，奇数 PC3 经 R1，偶数 PC4 经 R2；取消策略后两者均经 R2。源地址范围边界和奇偶边界已用真实路径跟踪验证。

RouterOS 使用地址列表与 mangle 标记、独立路由表实现分流；奇偶范围共使用 32 个地址列表项，未复现课件的两条 Cisco 非连续 wildcard ACL。用户报告 Packet Tracer 3650 的 `route-map` 和 `show ip policy` 不支持；未取得该测试的原始 CLI 日志。

R1 侧链路关闭后，奇数路由表切到 R2，但课件原始双默认回程条件下 PC3 端到端跟踪超时。补充将两个内网网段作为 OSPF passive 接口宣告后，PC3 在 R1 故障时经 R2 到达；反向故障时 PC4 经 R1 到达，恢复后两者回到各自主出口。该内网宣告是课件原配置之外的改动。两条出口链路的 PCAP 分别观察到奇数和偶数主机发往目标的 5 个 ICMP Echo 请求。

公开报告已移除学生个人信息，包含真实拓扑截图及根据原始 CLI 和 PCAP 输出整理的图；PCAP 图并非 Wireshark 图形界面截图。教师课件、设备镜像、原始 PCAP 和本地项目磁盘未公开。课件的 Cisco wildcard 语法和原条件下 R1 故障端到端恢复未通过。

- [逐项验收矩阵](docs/acceptance.csv)
- [实验结果与证据说明](docs/results.md)
- [图文实验报告（脱敏版）](report/Lab08_policy_routing_public.docx)
- [地址规则数学检查](scripts/check_acl.py)
