# Lab 12 · 基于 ASA 防火墙的 IPsec VPN

[课程实验总览](../README.md) · [实验报告（Word）](report/297高小雅_课堂实验12报告.docx) · [代码与配置](configs/chr/) · [验证记录](evidence/results.md)

## 实验环境与拓扑

GNS3 2.2.61、RouterOS CHR 7.23.8、QEMU/KVM、VPCS。FW1 与 FW2 承担双端 IPsec 网关角色，R1–R3 为路由节点。此为 CHR 等效实测，非 Cisco ASA 原厂验收。

```mermaid
flowchart LR
PC1 --- SW1
R3 --- SW1
SW1 --- FW1
FW1 --- R1
R1 --- FW2
FW2 --- R2
R2 --- SW2
SW2 --- PC2
```

拓扑示意图；[GNS3 实际拓扑截图](evidence/gns3-topology.png)。

| 设备 | 实际接口与 IP |
|---|---|
| FW1 | ether1 202.1.1.100/24；ether2 192.168.1.100/24 |
| FW2 | ether1 202.2.2.2/24；ether2 172.16.2.1/24 |
| R1 | ether1 202.1.1.1/24；ether3 202.2.2.1/24 |
| R2 | ether1 172.16.2.2/24；ether2 192.168.241.136/24 |
| R3 | ether1 192.168.1.1/24 |
| PC1 | 192.168.1.188/24 |
| PC2 | 192.168.241.188/24 |

## 实验配置与原理

两端使用 IKEv1 main mode、预共享密钥、AES-128、SHA-1、DH Group 14；ESP 使用 AES-128-CBC 与 HMAC-SHA1。双端镜像策略匹配 192.168.1.0/24 与 192.168.241.0/24。IKE 协商建立安全关联，ESP SA 按方向独立建立；外层地址为两端网关，内层为受保护网络。SHA-1 与 IKEv1 为本课堂兼容参数，不作为现代生产环境推荐方案。

## 实测结果

| 验证项 | 结果 | 状态 |
|---|---|---|
| 工程恢复 | 九个节点启动，已核实部分接口及策略恢复 | 部分配置核对 |
| 跨站点 ping | 两组各 5/5 | 通过 |
| IKE peer | 双端 established | 通过 |
| ESP SA | 双向计数各 5 → 15 | 通过 |
| R2 源地址对照 | 192.168.241.136：5/5；172.16.2.2：0/5 | 通过 |
| 防火墙 | 3/3 → 0/3 → 3/3，拒绝规则命中 3 包 | 通过 |
| ESP 抓包 | 公网链路协议号 50，观察到 SPI 和序号 | 通过 |
| HTTP | RouterOS fetch HTTP 200 | 部分完成 |
| 浏览器登录 | 未实测 | 未验证 |
| Cloud/NAT、互联网、DNS | 未实测 | 未验证 |

源地址超时亦可能与回程路由及过滤有关，不能仅凭 ping 判断唯一原因。HTTP 200 不能替代真实浏览器登录。完整验收尚未完成。

## 资料

- [关键配置摘录（脱敏）](configs/chr/config-excerpt.md)
- [实测证据摘录](evidence/results.md)
- [设备配置导出](configs/chr/)
- [GNS3 工程拓扑](project/CXY-Lab12-CHR-IPsec.gns3)

公开工程仅含拓扑，不含虚拟磁盘。原始 PCAP 和完整控制台记录保存在本地；密钥及内部课件不发布。
