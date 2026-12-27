# 正式纸质报告与 GitHub 过程复核索引

本页用于让教师从纸质报告回到对应的实验过程、配置和验证证据。

**纸质报告是正式评分依据；GitHub 是完整实验档案。** 实验3、9、10的正式 Word 报告均已放在本仓库对应实验目录中；实验9、10已同步本轮修订后的首交 Word 版本。GitHub 同时保留拓扑、配置、脚本、验收矩阵、实测摘要、报告图和勘误记录。雨课堂上传并打印的 Word 文件应与仓库中的最终版本一致。不要用 README 或验收表替代正式报告。

报告中的平台差异、证据边界和文字勘误见 [报告勘误说明](report-errata.md)。

## 课堂实验 3：MAC 泛洪与二层端口防御

- GitHub Word 档案：[Lab03_MAC_Flooding_Report.docx](../lab03-mac-flooding/docs/Lab03_MAC_Flooding_Report.docx)
- 建议上传文件名：297高小雅_课堂实验3【首交】.docx
- 实验入口：[README](../lab03-mac-flooding/README.md)
- 完整过程：[实验报告与分析](../lab03-mac-flooding/docs/report.md)
- 原始记录摘录：[observations.txt](../lab03-mac-flooding/docs/observations.txt)
- 配置：[configs](../lab03-mac-flooding/configs/)
- 测试脚本：[attack.py](../lab03-mac-flooding/scripts/attack.py)
- 截图：[evidence/screenshots](../lab03-mac-flooding/evidence/screenshots/)

**关键结果与边界：** 攻击前后分别发送 256 个不同源 MAC 的广播帧；防御后 DROP 计数增加 768 次，未观察到第二批伪造 MAC 被学习；修正白名单后合法 Ping 为 3/3。768 是过滤规则命中增量，不等于 768 个独立攻击帧。本实验使用 MikroTik CHR 软件桥，不是 Cisco 原生 Port Security；没有验证实体交换机 CAM 表耗尽或 violation shutdown。

## 课堂实验 9：ASA 防火墙的路由配置

- GitHub Word 档案：[297高小雅_课堂实验09报告.docx](../lab09-asa-routing/report/297高小雅_课堂实验09报告.docx)
- 建议上传文件名：297高小雅_课堂实验09【首交】.docx
- 实验入口：[README](../lab09-asa-routing/README.md)
- 验收矩阵：[final-acceptance.csv](../lab09-asa-routing/docs/final-acceptance.csv)
- 等效实验记录：[chr-acceptance.md](../lab09-asa-routing/docs/chr-acceptance.md)
- 实测摘要：[chr-phase2-results.csv](../lab09-asa-routing/evidence/chr-phase2-results.csv)
- 分阶段配置：[configs/chr](../lab09-asa-routing/configs/chr/)
- GNS3 工程：[CXY-Lab09-CHR-Routing.gns3](../lab09-asa-routing/project/CXY-Lab09-CHR-Routing.gns3)
- 记录图：[report-figures](../lab09-asa-routing/evidence/report-figures/)
- 公开/本机证据边界：[evidence/README.md](../lab09-asa-routing/evidence/README.md)

**关键结果与边界：** CHR 等效平台的 7 项验收均有记录；ASA/IOL 原厂设备没有运行。CHR 实测 RIP 默认通告度量为 1，教师 ASA 示例为 5；OSPF 环回实测前缀为 /24，示例为 /32。以上差异应保留，不得把 CHR 输出表述为 ASA 原生验收。

## 课堂实验 10：ASA 防火墙的 NAT 和 ACL 配置

- GitHub Word 档案：[297高小雅_课堂实验10报告.docx](../lab10-asa-nat-acl/report/297高小雅_课堂实验10报告.docx)
- 建议上传文件名：297高小雅_课堂实验10【首交】.docx
- 实验入口：[README](../lab10-asa-nat-acl/README.md)
- 验收矩阵：[final-acceptance.csv](../lab10-asa-nat-acl/docs/final-acceptance.csv)
- 等效实验记录：[chr-acceptance.md](../lab10-asa-nat-acl/docs/chr-acceptance.md)
- 实测摘要：[chr-phase2-results.csv](../lab10-asa-nat-acl/evidence/chr-phase2-results.csv)
- 分阶段配置：[configs/chr](../lab10-asa-nat-acl/configs/chr/)
- GNS3 工程：[CXY-Lab10-CHR-NAT-ACL.gns3](../lab10-asa-nat-acl/project/CXY-Lab10-CHR-NAT-ACL.gns3)
- 记录图：[report-figures](../lab10-asa-nat-acl/evidence/report-figures/)
- 公开/本机证据边界：[evidence/README.md](../lab10-asa-nat-acl/evidence/README.md)

**关键结果与边界：** CHR 等效平台的 8 项验收均有记录；ASA/IOL 原厂设备没有运行。Identity NAT 对象为 PC2（192.168.1.110）。PAT 的共享地址证据来自 ICMP 测试，不能据此声称已独立验证 TCP/UDP 端口复用。外部目标是隔离仿真网络中的节点，不是真实互联网。

## 纸质报告使用说明

1. 打印正式 Word 报告，不要把 README、CSV 验收表或 GitHub 页面直接当作实验报告。
2. 按教师要求设置纸张、单双面和装订；打印前检查页码、拓扑图、终端截图和命令文字是否清晰。
3. 实验 9、10 必须保留“CHR 等效实验、ASA 原厂未实测”的说明。不能为追求形式完整而删除平台差异或未完成项。
4. 建议上传文件名中的【首交】表示该项本轮第一次提交；只有此前已经提交且本次用新文件替换旧文件时，才使用【重交】。
