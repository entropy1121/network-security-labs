# Lab 09 · ASA 防火墙的路由配置

[课程实验总览](../README.md) · [实验报告（Word）](report/297高小雅_课堂实验09报告.docx) · [代码与配置](configs/chr/) · [验证记录](docs/final-acceptance.csv)

**纸质提交建议文件名：**297高小雅_课堂实验09【首交】.docx

本实验使用 GNS3 2.2.61、RouterOS CHR 7.23.8、QEMU/KVM 进行等效实验，未在 Cisco ASA/IOL 原厂设备上验证。

## 实验结果与验证范围

| 验证项目 | 实际结果 |
|---|---|
| 基础链路 | 三条直连各 3/3 |
| 默认及静态路由 | 两目的各 3/3 |
| RIPv2 | FW 学得 3.3.3.0/24，标记 Ar，下一跳 172.16.10.3；RIP 默认通告度量实测为 **1** |
| OSPF | 邻居 Full，学得 R2 环回网段；环回实测前缀为 /24 |
| RIP → OSPF | R2 学得 OSPF E2；补充回程前 0/3，之后 3/3 |
| 默认路由发布 | R3 经 RIP 学到默认路由；通告度量实测为 1 |
| 配置保存 | 四台设备导出配置 |

**与教师 ASA 示例的差异：** 教师示例 RIP 度量为 5，OSPF 环回前缀为 /32；CHR 当前实测分别为 1 和 /24。原厂 ASA/IOL 未实测，这两项差异必须保留，不能将 CHR 输出写成 ASA 原生验收。

**分析：** 路由传播与端到端双向通信是不同的验证目标。回程路由缺失时，正向路由存在也不能保证 ping 成功。OSPF E2 以外部度量为主。

## 实验资料

- [CHR 分阶段配置](configs/chr/)
- [实际 CHR 工程文件](project/CXY-Lab09-CHR-Routing.gns3)
- [拓扑数据](project/topology.json)
- [最终验收矩阵](docs/final-acceptance.csv)
- [等效实测记录](evidence/chr-phase2-results.csv)
- [实验记录图](evidence/report-figures/)
- [公开证据索引与原始文件范围](evidence/README.md)
- [CHR 验收说明](docs/chr-acceptance.md)

实验记录图取自保存的实测输出，非实时控制台截图。
