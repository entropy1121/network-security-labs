# 链路与端口映射

共 14 节点、15 链路。RouterOS ether1–ether4 分别对应 QEMU adapter 0–3。

| 课件逻辑链路 | 实际端口 |
|---|---|
| SW1 G0/0 — R1 E0/0 | gxySW1 ether1 — gxyR1 ether1 |
| SW1 G0/1 — R2 E0/0 | gxySW1 ether2 — gxyR2 ether1 |
| SW1 G0/2 — Switch2 E0 | gxySW1 ether3 — Switch2 E0 |
| SW1 G0/3 — Switch1 E0 | gxySW1 ether4 — Switch1 E0 |
| Switch1 E1 — PC1 | Switch1 E1 — PC1 E0 |
| Switch1 E2 — PC2 | Switch1 E2 — PC2 E0 |
| Switch2 E4 — PC3 | Switch2 E4 — PC3 E0 |
| Switch2 E5 — PC4 | Switch2 E5 — PC4 E0 |
| R1 E0/1 — R3 E0/0 | gxyR1 ether2 — gxyR3 ether1 |
| R2 E0/1 — R4 E0/0 | gxyR2 ether2 — gxyR4 ether1 |
| R3 E0/1 — R5 E0/0 | gxyR3 ether2 — gxyR5 ether1 |
| R4 E0/1 — R5 E0/1 | gxyR4 ether2 — gxyR5 ether2 |
| R3 E1/0 — R4 E1/0 | gxyR3 ether3 — gxyR4 ether3 |
| R5 E1/0 — PC5 | gxyR5 ether4 — PC5 E0 |
| R5 E0/2 — PC6 | gxyR5 ether3 — PC6 E0 |

Switch1 E0/E1/E2 承载 VLAN10，Switch2 E0/E4/E5 承载 VLAN20。工程未连接 NAT 或 Cloud。
