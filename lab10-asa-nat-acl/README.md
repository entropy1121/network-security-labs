# Lab 10 · ASA 防火墙的 NAT 和 ACL 配置

[课程实验总览](../README.md) · [实验报告（Word）](report/297高小雅_课堂实验10报告.docx) · [代码与配置](configs/chr/) · [验证记录](docs/final-acceptance.csv)

**纸质提交建议文件名：**297高小雅_课堂实验10【首交】.docx

本实验使用 GNS3 2.2.61、RouterOS CHR 7.23.8、QEMU/KVM 进行等效实验，未在 Cisco ASA/IOL 原厂设备上验证。

## 实验结果与验证范围

| 验证项目 | 实际结果 |
|---|---|
| 基础网络 | 三条直连各 3/3，五台终端地址及网关核对 |
| ICMP 状态检查 | 0/3 → 3/3，反向主动访问仍拒绝 |
| 共享地址转换（PAT） | PC1 与 Server0 均通过 202.100.0.100 转换，ICMP 3/3 |
| 静态 NAT | 外部仿真节点访问 202.100.0.222 从 0/3 变为 3/3 |
| Identity NAT | PC2（192.168.1.110）保留源地址，规则命中 3 次 |
| DMZ ACL | ICMP 放行；指定 DMZ 源后 Telnet 出现登录提示 |
| Server0 限制 | 同区 3/3，跨区 3/3 → 0/3，拒绝规则累计 6 次 |
| 保存 | 四台 CHR 导出，五台 VPCS 保存配置 |

**分析与边界：** PAT 的共享地址证据来自 ICMP 测试，不证明 TCP/UDP 端口复用。Identity NAT 与回程路由应独立判断。外部目标是隔离仿真网络中的节点，不是真实互联网。ASA 原厂 NAT、MPF 和 ACL 行为未验收。

## 实验资料

- [CHR 分阶段配置](configs/chr/)
- [实际 CHR 工程文件](project/CXY-Lab10-CHR-NAT-ACL.gns3)
- [拓扑数据](project/topology.json)
- [最终验收矩阵](docs/final-acceptance.csv)
- [等效实测记录](evidence/chr-phase2-results.csv)
- [实验记录图](evidence/report-figures/)
- [公开证据索引与原始文件范围](evidence/README.md)
- [CHR 验收说明](docs/chr-acceptance.md)

实验记录图取自保存的实测输出，非实时控制台截图。
