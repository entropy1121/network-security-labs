# CXY 课堂实验 10 · ASA NAT 与 ACL

## 教师任务与环境

依据陈显毅课堂实验 10 的第 15 章，核对图 15-1 和表 15-1，共 1 台 ASAv、3 台 IOL、2 台 Ethernet Switch、5 台 VPCS。课件内的外部网段全部保留在实验工程内部。图中的 FTP Cloud 虚线记录在拓扑描述中，表 15-1 未给 Gi0/4 地址，正文 NAT/ACL 验收不依赖宿主机连接。

## 当前验收状态

独立 CHR 工程的[实测结果](evidence/chr-phase2-results.csv)和[验收用例](docs/chr-acceptance.md)分别保存。

已准备 GNS3 原生工程、分阶段配置和验收清单。已有 GNS3 2.2.61 启动证据。指定的 ASAv 9.17.1 和 IOL 15.7 镜像及授权条件未在查验环境中找到，设备 Console、功能及持久性验收仍阻塞。课件示例与预期值不能替代设备实测。

- [教师要求与验收矩阵](docs/acceptance.csv)
- [报告初稿](report/draft.md)
- [公共环境和证据说明](../docs/cxy-asa-labs.md)

## 分阶段复现

1. 分配三条 ASA 链路、三条终端 LAN 和路由。三个 LAN 的网关由 R1/R2/R3 提供，VPCS 按各自 `.vpc` 文件设置。先完成基线，再应用第 02 阶段 MPF；确认 `global_policy` 的实际绑定。
2. 第 03 阶段分别从 PC1、Server0 到 Server2，边发包边记录 `show xlate`、`show nat detail` 和 outside 抓包。确认两个内部地址复用 outside 接口地址。
3. 第 04 阶段观察 DMZ Server1 静态映射；从外部访问映射地址先做负向对照。应用第 05 阶段 outside 入站 ACL 后重试，对照 real IP 对象、映射、ACL 命中和流量方向。
4. 第 06 阶段使用 PC2 `192.168.1.110`。概述地址有排印错误，按图 15-1 和第 45 页配置。先保持 R3 无回程路由，观察是否出现源地址不变而 Ping 失败；以 R3/链路证据判定 NAT，以路由表判定回程。
5. 第 07 阶段先留存 DMZ → inside 的拒绝，再绑定 DMZ 入方向 ACL。重试 Server1 → PC2 ICMP；R2 分别指定和不指定源接口连接 R1，核对前者来源属于 DMZ 主机子网，后者应留下拒绝证据。临时 Telnet 密码现场设置，终止后撤除 R1 的临时 VTY Telnet。
6. 第 08 阶段先测 Server0 到 DMZ、外部和本区域，应用扩展 ACL 后重复。第 63 页还展示标准 ACL 的中间写法；正式验收以同页后半的扩展 ACL 及第 65–67 页对照为准。记录 ACL 命中增量。实验结束后保存作业配置，清理临时调试。

## 证据归档

原始截图、Console 和 PCAP 在复测时按验收矩阵的文件名保存。当前 `evidence/` 中只记录证据位置和平台阻塞。设备未启动的阶段没有设备输出、拓扑运行截图或实测结论。
