#!/usr/bin/env python3
"""根据仓库内的实验目录维护根 README 中的实验索引。

在标记区维护课程作业索引及资料入口；使用 Python 标准库。
GitHub Actions 可以在 push 后调用此脚本，不依赖外部 API。
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- LAB_INDEX_START -->"
END = "<!-- LAB_INDEX_END -->"
LAB_DIRECTORY = re.compile(r"lab(\d{2,})-[a-z0-9-]+")

LABS = {
    "lab01-acl-filtering": [
        "ACL 访问控制与包过滤",
        "report/Lab2_ACL_Report.docx",
        "configs/",
        "docs/verification.md",
        "三项过滤规则已验证；HTTP/FTP 使用端口探测"
    ],
    "lab02-mac-security": [
        "MAC 地址学习与端口安全",
        "report/297高小雅_课堂实验二重制版.docx",
        "configs/",
        "results/observations.csv",
        "MAC 学习、源地址过滤及防护对照"
    ],
    "lab03-mac-flooding": [
        "MAC 泛洪与二层端口防御",
        "docs/Lab03_MAC_Flooding_Report.docx",
        "configs/",
        "docs/observations.txt",
        "多源学习与防护通过；未验证 CAM 耗尽"
    ],
    "lab04-multi-exit-vrrp": [
        "多出口网关冗余与 VRRP",
        "docs/verification.md",
        "scripts/",
        "docs/verification.md",
        "Linux VRRP 切换与恢复；未测精确收敛时间"
    ],
    "lab05-ipv6-nd": [
        "IPv6 邻居发现协议（NDP）",
        "docs/report-public.md",
        "gns3/scripts/",
        "docs/verification-2026-11-08.md",
        "NDP、Trunk、DAD 等；部分原厂转发及安全测试未通过或未确认"
    ],
    "lab06-ipv6-slaac": [
        "IPv6 无状态地址自动配置（SLAAC）",
        "docs/final-handoff-2026-11-22.md",
        "scripts/",
        "docs/verification.md",
        "SLAAC、RS/RA 已验证；Windows 接收与优先级存在差异"
    ],
    "lab07-ipsec-vpn": [
        "基于路由器的 IPsec VPN",
        "report/Lab07_IPsec_VPN_report_public.pdf",
        "configs/",
        "docs/acceptance_matrix.csv",
        "Packet Tracer 隧道与 SA 已验证；部分测试缺失"
    ],
    "lab08-policy-based-routing": [
        "策略路由（PBR）",
        "report/Lab08_policy_routing_public.docx",
        "configs/",
        "docs/final-acceptance.md",
        "分流与故障切换复测；保留原回程失败记录"
    ],
    "lab09-asa-routing": [
        "ASA 防火墙的路由配置",
        "report/297高小雅_课堂实验09报告.docx",
        "configs/chr/",
        "docs/final-acceptance.csv",
        "CHR 等效验证 7/7；原厂未实测"
    ],
    "lab10-asa-nat-acl": [
        "ASA 防火墙的 NAT 和 ACL 配置",
        "report/297高小雅_课堂实验10报告.docx",
        "configs/chr/",
        "docs/final-acceptance.csv",
        "CHR 等效验证 8/8；TCP/UDP 端口复用未独立验证"
    ],
    "lab11-asa-basic-configuration": [
        "ASA 防火墙的基本配置",
        "report/297高小雅_课堂实验11报告.docx",
        "configs/chr/",
        "docs/final-acceptance.csv",
        "CHR 等效验证 7/7；原厂未实测"
    ],
    "lab12-asa-ipsec-vpn": [
        "基于 ASA 防火墙的 IPsec VPN",
        "report/297高小雅_课堂实验12报告.docx",
        "configs/chr/",
        "evidence/results.md",
        "CHR VPN 与 ESP 已验证；浏览器登录、互联网及 DNS 未验证"
    ]
}


def make_index() -> str:
    labs = []
    for path in ROOT.iterdir():
        match = LAB_DIRECTORY.fullmatch(path.name)
        if path.is_dir() and match:
            labs.append((int(match.group(1)), path))
    labs.sort()
    rows = [
        "| 实验 | 主题 | 报告 / 小结 | 实验材料 | 验证进度 |",
        "|---|---|---|---|---|",
    ]
    for number, lab in labs:
        prefix = lab.name
        readme = lab / "README.md"
        entry = f"{prefix}/README.md" if readme.is_file() else prefix
        if prefix not in LABS:
            rows.append(f"| {number:02d} | [{prefix}]({entry}) | — | — | 待整理 |")
            continue
        title, report, config, evidence, status = LABS[prefix]
        kind = "Word" if report.endswith(".docx") else "PDF" if report.endswith(".pdf") else "在线记录"
        report_link = f"[{kind}]({prefix}/{report})" if (lab / report).is_file() else "—"
        config_link = f"[代码/配置]({prefix}/{config})" if (lab / config).exists() else "—"
        evidence_link = f"[记录]({prefix}/{evidence})" if (lab / evidence).is_file() else "—"
        rows.append(f"| {number:02d} | [{title}]({entry}) | {report_link} | {config_link} · {evidence_link} | {status} |")
    return "\n".join(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="更新课程实验 README 索引")
    parser.add_argument(
        "--check", action="store_true",
        help="仅检查 README 索引是否需要更新，不写入文件",
    )
    args = parser.parse_args()

    raw = README.read_text(encoding="utf-8")
    if raw.count(START) != 1 or raw.count(END) != 1:
        raise SystemExit("README.md 必须恰好包含一组自动索引标记")
    left = raw.index(START) + len(START)
    right = raw.index(END, left)
    updated = raw[:left] + "\n" + make_index() + "\n" + raw[right:]

    if updated == raw:
        print("实验目录索引已经是最新")
        return 0
    if args.check:
        print("实验目录索引需要更新：运行 python3 scripts/update_readme.py")
        return 1

    README.write_text(updated, encoding="utf-8")
    print(f"已更新实验目录：{README}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
