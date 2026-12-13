# CXY 课堂实验 10 · ASA NAT 与 ACL · 实验报告初稿

## 实验目的

验证动态 PAT、DMZ 静态 NAT、内部主机 Identity NAT 和分接口入站 ACL，使用正向、负向和前后对照证据。

## 拓扑与实施步骤

按图 15-1 复核 ASAv、三台 IOL、两台交换机及五个 VPCS。先测基础连通、启用 ICMP 检查、复核映射表，再配置 outside / DMZ / inside 三个入站 ACL。各阶段分别留存转换表、ACL 命中、回程路由和两侧报文。

教师原件定位见 [验收矩阵](../docs/acceptance.csv)，详细操作见 [实验说明](../README.md)。

## 实验观察

隔离的 GNS3 Server 返回 2.2.61。原生工程导入返回 HTTP 409，提示 ASAv 镜像缺失。检查发现原环境未安装指定 ASAv/IOL 镜像，常用位置未找到 IOL 授权文件。设备未启动。原始平台证据与设备采集计划见 [本实验证据说明](../evidence/platform.md)。

## 技术解释与验收边界

第 2 页 Identity NAT 地址存在排印问题，图 15-1 与第 45 页均指向 PC2 的 192.168.1.110。保持源地址不变与可回包是两个结论，R3 缺回程路由时须保留负向结果。静态映射存在仍需入口 ACL 允许。

准备和 GNS3 服务检查 2 项通过；设备启动、ICMP检查、PAT、静态 NAT、Identity NAT、两组区域 ACL 对照与保存共 8 项阻塞。未采集转换条目、命中计数或 PCAP。
