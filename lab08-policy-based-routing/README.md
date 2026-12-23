# Lab 08 · 策略路由（PBR）

[课程实验总览](../README.md) · [实验报告（Word）](report/Lab08_policy_routing_public.docx) · [代码与配置](configs/) · [验证记录](docs/final-acceptance.md)

在 GNS3 2.2.61、RouterOS CHR 7.23.8 与 VPCS 中完成 14 节点、15 链路隔离实验。通过地址列表、路由标记和独立路由表，实现指定源地址出口选择、奇偶分流、内网直连、策略撤销对照及双出口故障切换。

2026-12-06 补充验收：核准 R5 完整路由表、PC6 到 7.0.0.1/7.0.0.2 的跟踪、PC1 基线路径、PC3 内网直连及无备用下一跳的故障对照；六台 PC 的 30 个有向主机对全部通过，每对 3/3 响应。工程保存后重新启动，PC3/PC4 的主出口路径通过复测。

原课件回程条件下备份测试未恢复的结果保留为 R16 FAIL；补充 OSPF 内网宣告后的双向故障切换与恢复通过。实验以 RouterOS 对应转发功能为验收依据，未声称 Cisco 原生语法实测。非连续 wildcard 的数学原理及等价地址集合见规则分析。

- [正式图文报告（脱敏版）](report/Lab08_policy_routing_public.docx)
- [逐项验收矩阵](docs/acceptance.csv)
- [课件页码映射](docs/course-verification-matrix.md)
- [规则分析](docs/notes.md)
- [复现与证据说明](docs/reproduction.md)
- [全网互通结果](evidence/retest-20261206/allpairs-results.json)
- [新增图像证据及文字源](evidence/final-acceptance-figures/)
- [ACL 数学检查](scripts/check_acl.py)

图1为实际GNS3截图，其余图根据真实CLI及PCAP制作。公开版移除个人信息，不包含教师原始课件、系统镜像、虚拟磁盘或私人路径；完整工程、原始CLI和PCAP保存在本地交付。
