# Lab 10：ASA 防火墙的 NAT 和 ACL 配置

本实验使用 GNS3 2.2.61、RouterOS CHR 7.23.8、QEMU/KVM 等效实现课程要求。Cisco ASA/IOL 原厂命令与行为未实测。

## 实验结果与验证范围

| 验证项目 | 实际结果 |
|---|---|
| 基础网络 | 三条直连各 3/3，五台终端地址及网关核对 |
| ICMP 状态检查 | 0/3 → 3/3，反向主动访问仍拒绝 |
| 共享地址转换 | PC1 与 Server0 均通过 202.100.0.100 转换，ICMP 3/3 |
| 静态 NAT | 外部访问 202.100.0.222 从 0/3 变为 3/3 |
| Identity NAT | PC2 保留源地址 192.168.1.110，规则命中 3 次 |
| DMZ ACL | ICMP 放行；指定 DMZ 源后 Telnet 出现登录提示 |
| Server0 限制 | 同区 3/3，跨区 3/3 → 0/3，拒绝规则累计 6 次 |
| 保存 | 四台 CHR 导出，五台 VPCS 保存配置 |

**分析：** ICMP 证据支持多个内部地址共享一个外侧地址，不证明 TCP/UDP 端口复用。Identity NAT 与回程路由应独立判断。外部目标是仿真网络中的节点，不是真实互联网。

## 实验资料

- [CHR 分阶段配置](configs/chr/)
- [实际 CHR 工程文件](project/CXY-Lab10-CHR-NAT-ACL.gns3)
- [拓扑数据](project/topology.json)
- [最终验收矩阵](docs/final-acceptance.csv)
- [等效实测记录](evidence/chr-phase2-results.csv)
- [实验记录图](evidence/report-figures/)
- [CHR 验收说明](docs/chr-acceptance.md)

本页根据现有实测资料与最新 Word 修订稿整理。原始证据中的记录图为保存记录截图，不冒充实时控制台截图。本页不将历史报告称为最终版。

## Word 实验报告

- [297高小雅课堂实验报告](report/297高小雅_课堂实验10报告.docx)
