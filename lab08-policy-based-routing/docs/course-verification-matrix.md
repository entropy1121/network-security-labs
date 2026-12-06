# 课件逐项验收：Cisco 原生与 RouterOS 对照

状态说明：通过仅适用于对应平台及所列观察；数学结果不能替代设备转发。RouterOS 使用 bridge VLAN、mangle、地址列表和独立路由表，Cisco 的 `route-map`、SVI 和非连续 wildcard 语法仍须 Cisco 设备验证。

按用户调整后的目标，以 RouterOS 的实际功能复现为验收依据，Cisco 原生验证不再作为阻碍。独立工程副本已启动全部 14 个节点并复测 PC3、PC4 出口；未逐项重新运行全部故障场景。课件 77 页已按提取文本逐页索引，重点图示核对第 3、9 页；不能将此表说成每页图示均已逐项目视复核。

| 页码 | 配置与测试步骤 | Cisco 原生 | RouterOS 实际结果 | 证据 |
|---|---|---|---|---|
| 3、9、12 | 14 节点、15 链路和地址 | 未完成：未找到合适 Cisco GNS3 镜像 | 通过：实际创建并显示 14 节点、15 链路，平台不同 | [拓扑](../evidence/screenshots/01-gns3-topology-user.webp) |
| 14–37 | VLAN、接口、静态路由、OSPF 10 area 0 | 未完成 | 对照通过：SW1 VLAN 10/20、邻居 Full；过程号在 RouterOS 不以 Cisco 形式配置 | [配置日志](../evidence/chr-baseline/)、[重启核对](../evidence/chr-pbr/post-restart-gxySW1.txt) |
| 38–40 | SW1/R5 路由表 | 未完成 | 通过：静态和 OSPF 路由均记录 | [SW1](../evidence/chr-pbr/baseline-sw1-final.txt)、[R5](../evidence/chr-pbr/baseline-r5-final.txt) |
| 42–43 | PC6 跟踪 7.0.0.1 和 7.0.0.2 | 未完成 | 两条跟踪均到达，实际中间跳以日志为准 | [PC6](../evidence/chr-baseline/PC6-verify.txt) |
| 44–46 | PC1、PC2 到 PC5；PC2 到 PC3 | 未完成 | 两台到 PC5 第二跳 R2；PC2 到 PC3 直连 | [PC1](../evidence/chr-baseline/PC1-verify.txt)、[PC2](../evidence/chr-baseline/PC2-verify.txt) |
| 48–49 | 四条 ACL 匹配 176.16.60.0–176.16.100.255 | 未完成 | 四个 CIDR 地址列表项配置成功；数学穷举为 PASS | [设备](../evidence/chr-pbr/stage1-config.txt)、[数学](../evidence/acl-math.txt) |
| 50–54 | `route-map`、`set ip next-hop`、VLAN10 `ip policy`；PC2 跟踪 PC5 | 未完成；用户报告 PT 3650 的 route-map 不支持，无原始日志 | mangle 与路由表代替：PC2 第二跳由 R2 改为 R1 | [配置](../evidence/chr-pbr/stage1-config.txt)、[跟踪](../evidence/chr-pbr/stage1-pc2.txt) |
| 55–60 | 先跟踪内网绕行，再加 ACL 101 与 deny 例外 | 未完成 | 先经 R1 返回 SW1；目的地址排除后直连 | [绕行](../evidence/chr-pbr/stage1-pc2.txt)、[例外](../evidence/chr-pbr/stage2-pc2.txt) |
| 61–67 | ACL 2/3 的 wildcard 0.0.0.30、ACL 100、VLAN20 route-map | 未完成：两条非连续 wildcard ACL 未设备验证 | 32 个地址列表项加目标排除实现等价分流，不等于原语法；数学穷举 PASS | [设备](../evidence/chr-pbr/stage2-config.txt)、[数学](../evidence/acl-math.txt) |
| 69–71 | PC3 到 PC1；PC3/PC4 到 PC5 | 未完成 | PC3 到 PC1 直连；奇数 PC3 第二跳 R1、偶数 PC4 第二跳 R2 | [PC3](../evidence/chr-pbr/stage2-pc3.txt)、[PC4](../evidence/chr-pbr/stage2-pc4.txt) |
| 72 | 移除 VLAN20 策略、对照、恢复 | 未完成 | 暂停两条标记规则后两台 PC 均经 R2；恢复后分别经 R1/R2 | [停用](../evidence/chr-pbr/stage3-disable.txt)、[PC3](../evidence/chr-pbr/stage3-pc3.txt)、[PC4](../evidence/chr-pbr/stage3-pc4.txt)、[恢复](../evidence/chr-pbr/stage10-pc3-restored.txt) |
| 73–75 | 关闭 SW1 R1 侧、未配置备份时跟踪 | 未完成 | 观察完成：第二跳 R2，第 4 跳起超时；不伪称与课件现象完全相同 | [接口及路由](../evidence/chr-pbr/stage4-r1-down.txt)、[PC3](../evidence/chr-pbr/stage4-pc3.txt) |
| 76–77 | 有序 next-hop 后 PC3 恢复 | 未完成 | 原配置条件未通过：策略表切至 R2，PC3 第 4 跳起超时；不得用补充方案替代 | [路由](../evidence/chr-pbr/stage5-backup-config.txt)、[原条件](../evidence/chr-pbr/stage5-pc3.txt) |
| 补充 | 在 SW1 向 OSPF 宣告两个内网前缀，再测双向故障及恢复 | 未完成 | R1 故障 PC3 经 R2 到达；R2 故障 PC4 经 R1 到达，恢复后回主出口；该宣告不在课件原配置中 | [配置](../evidence/chr-pbr/stage8-ospf-return-fix-retry.txt)、[R5 回程](../evidence/chr-pbr/stage8-r5-fault-route.txt)、[PC3](../evidence/chr-pbr/stage8-pc3-ospf-fixed.txt)、[PC4](../evidence/chr-pbr/stage9-pc4-ospf-fixed-retest.txt)、[恢复](../evidence/chr-pbr/stage10-restore.txt) |
| 补充 | 源地址边界和抓包 | 未完成 | 边界地址路径如日志；R1/R2 链路各捕获 5 个对应主机 Echo 请求 | [边界](../evidence/chr-boundary/)、[抓包分析](../evidence/pcap/analysis.txt) |

初次边界测试的 PC2 低边界、PC3 .63 源地址未成功变化，不能作为通过证据；分别以 `PC2-lower-outside-retest.txt` 和 `PC3-lower-outside-retest.txt` 重新测试并恢复。R5 回程诊断与最初失败均保留，没有覆盖。

## 2026-12-06 最终补充验收

本次沿用已有真实记录，不重跑已覆盖项目。R5完整路由表、PC6两条跟踪、PC1基线、PC3内网直连、无备份故障对照均已核准并制作新增五项路径及路由图。六台PC的30方向互通新增实测通过，见图20及 `../evidence/retest-20261206/allpairs-results.json`。

本次实际复测还确认了双向故障切换、恢复和工程重启后的出口路径。原条件R16失败保留；原始CLI、派生图和复现说明分别归档。77页课件已逐页查看渲染图并核对关键配置；渲染存在部分字体警告，不声称每个字符均已核准。
