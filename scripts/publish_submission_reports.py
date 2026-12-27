#!/usr/bin/env python3
"""Apply the verified submission corrections to the two Word reports in-place.

The operation is intentionally narrow and idempotent. It changes only the
identified report paragraphs; all diagrams, screenshots, tables and other
paragraphs remain in the existing DOCX package.
"""
from pathlib import Path
from docx import Document

ROOT = Path(__file__).resolve().parents[1]

REPORTS = {
    "lab09": ROOT / "lab09-asa-routing/report/297高小雅_课堂实验09报告.docx",
    "lab10": ROOT / "lab10-asa-nat-acl/report/297高小雅_课堂实验10报告.docx",
}

EVIDENCE_TEXT = (
    "以下按教师操作顺序整理。验证图为2026年12月14日已保存的真实实测记录的只读窗口截图，"
    "保留命令和输出摘录；不是本轮实时 Console 截屏。"
    "GitHub 公开仓库提供脱敏分阶段配置、GNS3 工程、验收矩阵、实测结果摘要与报告图；"
    "未公开的完整原始终端记录及 PCAP 保存在本机实验档案中。"
)

LAB10_PURPOSE = (
    "配置 PAT（Port Address Translation，端口地址转换），实现内部区域主机访问外部仿真网络时共享外部地址；"
    "配置静态 NAT（Network Address Translation，网络地址转换），将 DMZ 主机 172.16.2.22 映射为 202.100.0.222；"
    "配置 Identity NAT，使 PC2（192.168.1.110）访问外部区域时保留原始源地址；"
    "配置 ACL，允许 DMZ 区域内的 ICMP 和 Telnet 报文流向内部区域；"
    "配置 ACL，实现内部区域的 Server0 只能访问本区域内的主机，不允许去往其他区域。"
)

def set_paragraph_text(paragraph, value):
    runs = paragraph.runs
    if runs:
        runs[0].text = value
        for run in runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(value)

def replace_one(doc, predicate, new_text, label):
    matches = [p for p in doc.paragraphs if predicate(p.text)]
    if not matches:
        if any(p.text == new_text for p in doc.paragraphs):
            return False
        raise RuntimeError(f"{label}: target paragraph not found")
    if len(matches) != 1:
        raise RuntimeError(f"{label}: expected one paragraph, found {len(matches)}")
    p = matches[0]
    if p.text == new_text:
        return False
    set_paragraph_text(p, new_text)
    return True

def update_lab09(path):
    doc = Document(path)
    before_shapes = len(doc.inline_shapes)
    changed = replace_one(
        doc,
        lambda s: "private/cxy-evidence" in s and "Console 截屏" in s,
        EVIDENCE_TEXT,
        "Lab09 evidence paragraph",
    )
    if any("private/cxy-evidence" in p.text for p in doc.paragraphs):
        raise RuntimeError("Lab09 still refers to a private path as if it were public")
    if len(doc.inline_shapes) != before_shapes:
        raise RuntimeError("Lab09 image count changed unexpectedly")
    if changed:
        doc.save(path)
    return changed

def update_lab10(path):
    doc = Document(path)
    before_shapes = len(doc.inline_shapes)
    changed_purpose = replace_one(
        doc,
        lambda s: "172.16.110" in s and "Identity" in s,
        LAB10_PURPOSE,
        "Lab10 purpose paragraph",
    )
    changed_evidence = replace_one(
        doc,
        lambda s: "private/cxy-evidence" in s and "Console 截屏" in s,
        EVIDENCE_TEXT,
        "Lab10 evidence paragraph",
    )
    if any("172.16.110" in p.text for p in doc.paragraphs):
        raise RuntimeError("Lab10 still contains the incorrect Identity NAT address")
    if any("private/cxy-evidence" in p.text for p in doc.paragraphs):
        raise RuntimeError("Lab10 still refers to a private path as if it were public")
    if len(doc.inline_shapes) != before_shapes:
        raise RuntimeError("Lab10 image count changed unexpectedly")
    changed = changed_purpose or changed_evidence
    if changed:
        doc.save(path)
    return changed

def main():
    for name, path in REPORTS.items():
        if not path.is_file():
            raise FileNotFoundError(path)
        changed = update_lab09(path) if name == "lab09" else update_lab10(path)
        print(f"{path.relative_to(ROOT)}: {'updated' if changed else 'already current'}")

if __name__ == "__main__":
    main()
