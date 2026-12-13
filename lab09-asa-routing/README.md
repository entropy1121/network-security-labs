# CXY 课堂实验 09 · ASA 路由配置

## 教师任务与环境

本任务依据陈显毅课堂实验 9 的第 14 章，图 14-1、表 14-1 与 §14.2.3。使用 Cisco ASAv 9.17.1 和三台 Cisco IOL Router 15.7。三条独立链路分别连接 R1、R2、R3，位于 outside、inside、DMZ。

## 当前验收状态

独立 CHR 工程的[实测结果](evidence/chr-phase2-results.csv)和[验收用例](docs/chr-acceptance.md)分别保存。

已准备 GNS3 原生工程、分阶段配置和验收清单。已有 GNS3 2.2.61 启动证据。指定的 ASAv 9.17.1 和 IOL 15.7 镜像及授权条件未在查验环境中找到，设备 Console、功能及持久性验收仍阻塞。课件示例与预期值不能替代设备实测。

- [教师要求与验收矩阵](docs/acceptance.csv)
- [报告初稿](report/draft.md)
- [公共环境和证据说明](../docs/cxy-asa-labs.md)

## 分阶段复现

1. 在 GNS3 导入本目录 `project/` 中的工程。先按 [共享启动说明](../docs/cxy-asa-labs.md) 绑定经授权镜像。核对 ASA 开机界面和 IOL Console 的 `show version`，确认接口标签与 CLI 一致。
2. 在四台设备逐个应用 `configs/` 中的基础接口配置。先由 ASA 验证三个直连邻居，再应用 `ASA-02-static.cfg`。核对默认路由和主机静态路由的下一跳。
3. 在 R3 和 ASA 两端应用第 03 阶段 RIPv2；在 R2 和 ASA 应用第 04 阶段 OSPF。各阶段先记录未重分发状态，分别观察 RIP 路由、OSPF 邻居和 R2 环回路由。
4. 应用第 05 阶段，把 RIP 学得的前缀导入 OSPF。用 R2 `show ip route 3.3.3.0` 与 ASA 路由表核对路由来源；验证跨域转发时同时检查回程，保留双侧抓包和失败记录。
5. 应用第 06 阶段并对比 R3 导入前后路由表。教师概述写 R2，拓扑、详细命令和第 38 页实际示例对应 R3，按 R3 验收，并记录这个差异。保留重分发结果，包括是否同时出现其他静态前缀。
6. 核对三台路由器和 ASA 的运行配置，逐台 `write memory`。注意 ASA 主机路由及路由协议的可用性分别判定，不能从单次 Ping 推算所有路由都已生效。

## 证据归档

原始截图、Console 和 PCAP 在复测时按验收矩阵的文件名保存。当前 `evidence/` 中只记录证据位置和平台阻塞。设备未启动的阶段没有设备输出、拓扑运行截图或实测结论。
