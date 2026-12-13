# Lab10 · NAT 和 ACL CHR 验收用例

本页记录用例设计，[实际结果](../evidence/chr-phase2-results.csv)另存。原件第 15 章第 6–67 页。见[共享入口](../../docs/cxy-chr-phase1.md)。FW 的 inside、DMZ、outside 分别经 R1、R2、R3 连接 192.168.1.0/24、172.16.2.0/24 和 123.123.123.0/24。端口和地址在 project/topology.json，五台 VPCS 复用 configs/*.vpc。PC2 采用地址表、截图和 Identity NAT 指令一致的 192.168.1.110。

| 用例 | 阶段 | 操作与预期判据 | 第二阶段证据 |
| --- | --- | --- | --- |
| 10-01 三域与路由 | 01-base 四台 CHR；五台 VPCS base | /ip address print、/ip route print detail；FW ping 三个直连网关；各 VPCS show ip 并 ping 本地网关。核对三域的接口与规则方向。 | 拓扑、网关、地址、路由表 |
| 10-02 状态回包 | 02-icmp-state FW | 先由 R1 /ping 172.16.100.2 src-address=192.168.100.1 count=3，再应用阶段并重复；验证已建立的 ICMP 回包通过，R2 反向主动发起仍拒绝。 | 双端 Console、FW 计数、双侧 PCAP |
| 10-03 PAT | 03-pat FW | PC1 和 Server0 分别向 Server2 ping，尽量重叠；抓 inside/outside，验证两源共享 202.100.0.100，用 ICMP identifier、序列、时间和 conntrack 对照。Server2 直接 ping 192.168.1.11 保留失败对照。 | 双侧 PCAP、/ip firewall nat print stats、/ip firewall connection print detail |
| 10-04 静态 NAT 与 outside ACL | 04-static-nat FW，再 04-outside-acl FW | Server1 → Server2/R3 检查源地址 202.100.0.222；Server2 → 202.100.0.222 在 ACL 前后对照，新流放行须命中外部入站规则，DMZ 链路目标为 172.16.2.22。FW 在 outside 声明映射地址回答 ARP。 | 两侧抓包、ARP、NAT 与过滤计数 |
| 10-05 Identity NAT | 05-identity FW | PC2 → 123.123.123.123 对比前后 R3 入口源地址 202.100.0.100、192.168.1.110。Identity 须先于 PAT 命中；R3 保持没有回程私网路由，留存超时与路由表。 | 两次抓包、规则计数及 R3 RIB |
| 10-06 DMZ 入站 ACL | 06-dmz-acl FW、R1；06-source-control 和 06-source-cleanup R2 | Server1 → PC2 前后 ping。R2 先用默认源 /system telnet 192.168.1.1，再应用指定本机首选源 172.16.2.1 的主机路由复测，最后清理。R1 监听同时允许两种源，以认证提示、抓包和 FW 日志判定实际行为。 | 正负向日志、计数、TCP 握手 |
| 10-07 Server0 源限制 | 07-inside-acl FW | Server0 → 192.168.100.1、172.16.2.1、123.123.123.123 在应用前后各测一次；同区域第一跳可达，跨域被拦截。PC1 再测两个跨域目标，证明非目标主机仍可通过。 | Console、拒绝规则计数及日志 |
| 10-08 保存 | 08-final R1 | 关闭实验 Telnet，核对 /ip service print；导出四台 CHR 配置和五台 VPCS show ip。 | 原始控制台、脱敏配置 |

对照须启动新流，或在当前隔离项目清除旧连接后再测。RouterOS 保存规则计数与连接跟踪。Cisco xlate、ACL 类型报错和默认 MPF 行为独立留给原厂验收。
