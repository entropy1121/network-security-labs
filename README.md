# 网络安全 · 课堂实验

2026 年秋季学期｜课程实验记录

本仓库汇总本学期 12 项网络安全课堂实验，包括实验报告、网络拓扑、设备配置、测试代码和验证记录。按实验编号查阅即可。

**正式报告与过程复核：** 实验3、9、10的正式 Word 报告和完整过程材料均保存在本仓库；实验9、10的首交修订版 Word 已同步至对应 report/ 目录。纸质报告用于正式评分，GitHub 用于展示实验过程、工程、配置与证据。入口见 [正式纸质报告与 GitHub 过程复核索引](docs/submission-guide.md)。

## 作业总览

12 项实验均已建立资料目录，其中 9 项提供 Word 或 PDF 报告，另外 3 项提供在线实验记录。下表的进度反映技术验证情况，不代表教学平台的提交或评分状态。

<!-- LAB_INDEX_START -->
| 实验 | 主题 | 报告 / 小结 | 实验材料 | 验证进度 |
|---|---|---|---|---|
| 01 | [ACL 访问控制与包过滤](lab01-acl-filtering/README.md) | [Word](lab01-acl-filtering/report/Lab2_ACL_Report.docx) | [代码/配置](lab01-acl-filtering/configs/) · [记录](lab01-acl-filtering/docs/verification.md) | 三项过滤规则已验证；HTTP/FTP 使用端口探测 |
| 02 | [MAC 地址学习与端口安全](lab02-mac-security/README.md) | [Word](lab02-mac-security/report/297高小雅_课堂实验二重制版.docx) | [代码/配置](lab02-mac-security/configs/) · [记录](lab02-mac-security/results/observations.csv) | MAC 学习、源地址过滤及防护对照 |
| 03 | [MAC 泛洪与二层端口防御](lab03-mac-flooding/README.md) | [Word](lab03-mac-flooding/docs/Lab03_MAC_Flooding_Report.docx) | [代码/配置](lab03-mac-flooding/configs/) · [记录](lab03-mac-flooding/docs/observations.txt) | 多源学习与防护通过；未验证 CAM 耗尽 |
| 04 | [多出口网关冗余与 VRRP](lab04-multi-exit-vrrp/README.md) | [在线记录](lab04-multi-exit-vrrp/docs/verification.md) | [代码/配置](lab04-multi-exit-vrrp/scripts/) · [记录](lab04-multi-exit-vrrp/docs/verification.md) | Linux VRRP 切换与恢复；未测精确收敛时间 |
| 05 | [IPv6 邻居发现协议（NDP）](lab05-ipv6-nd/README.md) | [在线记录](lab05-ipv6-nd/docs/report-public.md) | [代码/配置](lab05-ipv6-nd/gns3/scripts/) · [记录](lab05-ipv6-nd/docs/verification-2026-11-08.md) | NDP、Trunk、DAD 等；部分原厂转发及安全测试未通过或未确认 |
| 06 | [IPv6 无状态地址自动配置（SLAAC）](lab06-ipv6-slaac/README.md) | [在线记录](lab06-ipv6-slaac/docs/final-handoff-2026-11-22.md) | [代码/配置](lab06-ipv6-slaac/scripts/) · [记录](lab06-ipv6-slaac/docs/verification.md) | SLAAC、RS/RA 已验证；Windows 接收与优先级存在差异 |
| 07 | [基于路由器的 IPsec VPN](lab07-ipsec-vpn/README.md) | [PDF](lab07-ipsec-vpn/report/Lab07_IPsec_VPN_report_public.pdf) | [代码/配置](lab07-ipsec-vpn/configs/) · [记录](lab07-ipsec-vpn/docs/acceptance_matrix.csv) | Packet Tracer 隧道与 SA 已验证；部分测试缺失 |
| 08 | [策略路由（PBR）](lab08-policy-based-routing/README.md) | [Word](lab08-policy-based-routing/report/Lab08_policy_routing_public.docx) | [代码/配置](lab08-policy-based-routing/configs/) · [记录](lab08-policy-based-routing/docs/final-acceptance.md) | 分流与故障切换复测；保留原回程失败记录 |
| 09 | [ASA 防火墙的路由配置](lab09-asa-routing/README.md) | [Word](lab09-asa-routing/report/297高小雅_课堂实验09报告.docx) | [代码/配置](lab09-asa-routing/configs/chr/) · [记录](lab09-asa-routing/docs/final-acceptance.csv) | CHR 等效验证 7/7；原厂未实测 |
| 10 | [ASA 防火墙的 NAT 和 ACL 配置](lab10-asa-nat-acl/README.md) | [Word](lab10-asa-nat-acl/report/297高小雅_课堂实验10报告.docx) | [代码/配置](lab10-asa-nat-acl/configs/chr/) · [记录](lab10-asa-nat-acl/docs/final-acceptance.csv) | CHR 等效验证 8/8；TCP/UDP 端口复用未独立验证 |
| 11 | [ASA 防火墙的基本配置](lab11-asa-basic-configuration/README.md) | [Word](lab11-asa-basic-configuration/report/297高小雅_课堂实验11报告.docx) | [代码/配置](lab11-asa-basic-configuration/configs/chr/) · [记录](lab11-asa-basic-configuration/docs/final-acceptance.csv) | CHR 等效验证 7/7；原厂未实测 |
| 12 | [基于 ASA 防火墙的 IPsec VPN](lab12-asa-ipsec-vpn/README.md) | [Word](lab12-asa-ipsec-vpn/report/297高小雅_课堂实验12报告.docx) | [代码/配置](lab12-asa-ipsec-vpn/configs/chr/) · [记录](lab12-asa-ipsec-vpn/evidence/results.md) | CHR VPN 与 ESP 已验证；浏览器登录、互联网及 DNS 未验证 |
<!-- LAB_INDEX_END -->

## 课程内容

| 阶段 | 实验 | 学习内容 |
|---|---|---|
| 二层网络与访问控制 | 01–03 | ACL、MAC 地址表、端口安全、二层防护 |
| 网络冗余与 IPv6 | 04–06 | VRRP、邻居发现、SLAAC、路由器通告 |
| 路由与安全隧道 | 07–08 | IPsec、策略路由、出口选择 |
| 防火墙 | 09–12 | 静态与动态路由、NAT、ACL、管理访问、站点间 VPN |

## 实验环境与资料说明

主要使用 GNS3、RouterOS CHR、VPCS、WSL2 Ubuntu、Cisco Packet Tracer 和 Linux Network Namespace。部分实验因原厂虚拟设备限制采用等效平台；具体差异、未通过或未验证的项目见各实验记录。

各目录保留原有文件组织：`configs/` 为配置，`scripts/` 为脚本，`docs/` 为实验记录，`evidence/` 或 `results/` 为验证材料，`report/` 为报告，`project/` 或 `topology/` 为工程及拓扑。并非每个实验都包含全部目录。

设备镜像、私密凭据及教师内部课件不随仓库发布。网络干扰类测试仅用于授权的隔离实验网络。

[仓库同步说明](docs/github-sync.md)
