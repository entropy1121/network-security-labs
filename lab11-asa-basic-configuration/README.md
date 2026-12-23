# Lab 11 · ASA 防火墙的基本配置

[课程实验总览](../README.md) · [实验报告（Word）](report/297高小雅_课堂实验11报告.docx) · [代码与配置](configs/chr/) · [验证记录](docs/final-acceptance.csv)

本实验使用 GNS3 2.2.61、RouterOS CHR 7.23.8、QEMU/KVM 进行等效实验，未在 Cisco ASA/IOL 原厂设备上验证。

## 实验结果与验证范围

| 验证项目 | 实际结果 |
|---|---|
| 三安全域 | 三条直连各 3/3 |
| 时钟与日志 | Asia/Shanghai 时区，拒绝日志含时间 |
| Telnet | 授权来源登录，非授权来源拒绝 |
| SSH-only | R2 SSH 登录，R2 Telnet 与 R3 SSH 拒绝 |
| 状态检测 | R2 到 R1/R3 由 0/3 变为 3/3，反向主动访问 0/3 |
| 持久性 | 重启后复测管理与过滤策略 |
| FTP | 两端文件均 2713 字节，SHA-256 一致 |

**分析：** CHR 使用显式过滤与连接跟踪，不等于 ASA 原生 MPF。SSH 与 Telnet 的对照用于验证管理通道及来源限制。FTP 使用独立 CHR 对端，不是 IIS/VMnet8 原厂路径；文件摘要用于核对备份完整性。

## 实验资料

- [CHR 分阶段配置](configs/chr/)
- [实际 CHR 工程文件](project/CXY-Lab11-CHR-Basic-Configuration.gns3)
- [拓扑数据](project/topology.json)
- [最终验收矩阵](docs/final-acceptance.csv)
- [等效实测记录](evidence/chr-phase2-results.csv)
- [实验记录图](evidence/report-figures/)
- [CHR 验收说明](docs/chr-acceptance.md)

实验记录图取自保存的实测输出，非实时控制台截图。
