# 网络安全课程实验仓库

本仓库整理网络安全课程中使用 **GNS3、MikroTik RouterOS（CHR）、VPCS、WSL2 Ubuntu 和 Linux Network Namespace** 完成的实验，包括网络拓扑、配置脚本、验证记录、协议分析以及排障过程。每个实验单独归档，便于查看、复现和提交课程材料。

## 实验目录

下表由 GitHub Actions 根据实际实验文件夹自动维护；新增实验或更新子目录后，会在提交到 `main` 时检查并更新目录。

<!-- LAB_INDEX_START -->
| 实验 | 主题 | 最近提交 | 详细说明 |
|---|---|---|---|
| Lab 01 | ACL 访问控制与包过滤 | 2026-10-19 | [查看实验](lab01-acl-filtering/README.md) |
| Lab 02 | MAC 地址学习与端口安全 | 2026-10-19 | [查看实验](lab02-mac-security/README.md) |
| Lab 03 | MAC 泛洪与二层端口防御 | 2026-11-22 | [查看实验](lab03-mac-flooding/README.md) |
| Lab 04 | 多出口网关冗余与 VRRP 故障切换 | 2026-11-22 | [查看实验](lab04-multi-exit-vrrp/README.md) |
| Lab 05 | IPv6 邻居发现协议（NDP） | 2026-11-22 | [查看实验](lab05-ipv6-nd/README.md) |
| Lab 06 | IPv6 无状态地址自动配置（SLAAC） | 2026-11-22 | [查看实验](lab06-ipv6-slaac/README.md) |
| Lab 07 | 基于路由器的 IPsec VPN | 2026-11-30 | [查看实验](lab07-ipsec-vpn/README.md) |
| Lab 08 | Lab 08：策略路由 | 2026-12-06 | [查看实验](lab08-policy-based-routing/README.md) |
| Lab 09 | ASA 路由配置 | 2026-12-13 | [查看实验](lab09-asa-routing/README.md) |
| Lab 10 | ASA NAT 与 ACL | 2026-12-13 | [查看实验](lab10-asa-nat-acl/README.md) |
| Lab 11 | ASA 基本配置 | 2026-12-13 | [查看实验](lab11-asa-basic-configuration/README.md) |

## 最新实验：Lab 11 — ASA 基本配置

查看 [Lab 11 实验记录](lab11-asa-basic-configuration/README.md)。
<!-- LAB_INDEX_END -->

### CXY Lab09–11 验收进度

Lab09–11 在 GNS3 2.2.61 与 RouterOS CHR 7.23.8 上完成等效功能实测：Lab09 7/7、Lab10 8/8、Lab11 7/7，共 22 项 PASS。ASA 原厂对应的 22 项设备验收仍为 BLOCKED；离线配置准备另见[原厂记录](docs/cxy-asa-labs.md)。Lab09 的 CHR RIP 默认度量实测为 1，教师原件的 ASA 度量为 5。见[逐项实测证据](docs/cxy-chr-phase2.md)与[总任务索引](docs/cxy-lab-status.md)。

报告、完整验收矩阵及脱敏证据保存在 [CXY 课堂实验 Drive 目录](https://drive.google.com/drive/folders/1ZO3WwKYey8n7UHRa03OvCiu2Qm9-OenK)。

[CXY Lab01–11 编号、归属与验收状态](docs/cxy-lab-status.md)

## 仓库组织方式

实验目录通常使用以下结构，具体以各实验的 README 为准：

| 目录 | 内容 |
|---|---|
| `configs/` | 设备配置、接口与地址规划 |
| `scripts/` | GNS3 自动化、网络验证和隔离实验程序 |
| `docs/` | 实验步骤、数据分析、排障和阶段记录 |
| `evidence/`、`results/` | 已公开且适合共享的输出摘要、测试数据或截图 |
| `report/` | 如有公开版本，保存实验报告 |

大体积系统镜像、凭据、虚拟磁盘以及仅用于本地核验的抓包不随仓库发布。仓库中的技术结论按各实验实际平台和验证结果描述，不将 Linux 对照实验直接当作华为设备实测。

## 克隆、更新与同步

在 WSL / Linux 终端执行：

```bash
git clone https://github.com/entropy1121/network-security-labs.git
cd network-security-labs
git pull --ff-only origin main
```

本仓库提供 [安全同步脚本](scripts/sync-repo.sh) 与 [同步使用说明](docs/github-sync.md)：只同步已明确暂存、提交的文件，不会自动把本地抓包、个人文件或未知新文件上传到公开仓库。

**自动更新机制：** 提交到 `main` 后，[GitHub Actions](.github/workflows/update-readme.yml) 会运行 [目录生成脚本](scripts/update_readme.py)。实验表格和「最新实验」由同一份目录清单生成，「最新实验」取已纳入仓库的最大实验编号。

## 使用范围

网络干扰、伪造 RA 和 MAC 测试仅限授权的隔离实验拓扑，不应在校园网、公共网络或日常使用的宿主网络中直接执行。
