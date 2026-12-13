# 陈显毅（CXY）课堂实验归属与验收 · 2026-12-14

当前 Lab09–11 的 CHR 实测、正式报告与恢复路径见 [运行与证据索引](cxy-chr-phase2.md)。教师原件及脱敏交付位于 [CXY 课堂实验 Drive 目录](https://drive.google.com/drive/folders/1ZO3WwKYey8n7UHRa03OvCiu2Qm9-OenK)。

## Lab07 三处核对

教师《课堂实验7——基于路由器的IPsec VPN》第 11.1 节、原 Git 提交 `c026bae` 和本地 R01–R20 矩阵指向同一项 IPsec 实验。核对了公开目录和原 WSL 检出中未提交的布线、配置、说明与脚本。课堂指导、原 Word、原 PDF 和保存 PKT 的 Drive SHA-256 分别与本地源文件一致，四件均处于 CXY 课堂实验文件夹。公开与本机 Lab07 截图共核对 11 张，与王老师 VLAN 阶段四复测截图无哈希重合。

在被核查的 Git、Drive 与本地范围内，未发现经内容或校验值证实为王老师且误归在 CXY Lab07 的文件。实际删除 0 件。留存 CXY 实验包、公开脱敏版本和证据，以及王老师独立目录中的原报告和实验工程。Lab07 保持部分验收，早期基线和正式运行记录分别保留。

## 课程实验索引

| Git 编号 | 项目及编号出处 | 验收状态 |
| --- | --- | --- |
| Lab01 | ACL。编号来自 Git 归档，老师另有题为《课堂实验1 通过STelnet登录设备》的独立原件 | 有规则丢弃计数和非目标 ICMP 对照。未验证真实 HTTP/FTP 应用。STelnet 不沿用 ACL 的验收结论。 |
| Lab02 | MAC 地址学习与端口安全。编号见原 Git 和报告，主题对应第 5 章 | CHR 学习及过滤已有实测。CE12800 的原生行为未全部验证。 |
| Lab03 | MAC Flooding。编号见原 Git 和报告，主题对应第 5 章 | 软件桥的受控学习与防护有实测。实体机 CAM 耗尽与原生违规处理未验证。 |
| Lab04 | VRRP。编号见原 Git 和报告，主题对应第 6 章 | 故障稳定后冗余切换及恢复通过。中断时长未测。 |
| Lab05 | IPv6 NDP。教师《课堂实验5》 | NDP 与链路行为有 GNS3/VPCS 和 Linux 证据。CE12800 端到端转发未通过。 |
| Lab06 | IPv6 SLAAC。教师《课堂实验6》 | 地址自动配置和 RS/RA 有实测。CHR 高优先级选路与 Windows VMnet8 仍有差异。 |
| Lab07 | IPsec VPN。教师《课堂实验7》，第 11 章 | 指定源 VPN 通信及 SA 有证据。独立抓包、外侧 ACL 负向对照和部分终端检查缺失。 |
| Lab08 | PBR。教师《课堂实验8》，第 16 章 | 25 项通过、1 项失败。原回程失败记录保留，补充 OSPF 回程后的切换通过。 |
| Lab09 | ASA 路由。教师《课堂实验9》，第 14 章 | GNS3 + CHR 等效功能 7/7 PASS；ASA 原厂 7 项 BLOCKED。RIP 默认度量 CHR 实测 1，教师 ASA 要求 5。 [矩阵](../lab09-asa-routing/docs/final-acceptance.csv) |
| Lab10 | ASA NAT/ACL。教师《课堂实验10》，第 15 章 | GNS3 + CHR 等效功能 8/8 PASS；ASA 原厂 8 项 BLOCKED。 [矩阵](../lab10-asa-nat-acl/docs/final-acceptance.csv) |
| Lab11 | ASA 基本配置。教师《课堂实验11》，第 13 章 | GNS3 + CHR 等效功能 7/7 PASS；ASA 原厂 7 项 BLOCKED。 [矩阵](../lab11-asa-basic-configuration/docs/final-acceptance.csv) |

Lab09–11 的 RouterOS CHR 等效功能实测共 22/22 PASS，正式报告及逐项矩阵已归档至上述 Drive 目录。原厂 ASAv 9.17.1 与 IOL 15.7 的镜像及授权仍缺，原厂行为尚未验收，不以 CHR 结果代替。复测原厂路线需合法可用镜像及授权；本轮不重跑实验。 [环境与验收入口](cxy-asa-labs.md) · [Cisco 参考镜像授权范围](https://developer.cisco.com/docs/modeling-labs/vm-images-for-cml-labs/)
