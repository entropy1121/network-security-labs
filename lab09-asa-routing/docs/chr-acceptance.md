# Lab09 · 路由 CHR 验收用例

本页记录用例设计，[实际结果](../evidence/chr-phase2-results.csv)另存。原件第 14 章第 6、13–38 页。逐阶段配置在 configs/chr；见[共享入口](../../docs/cxy-chr-phase1.md)。FW 外部、内部和 DMZ 分别连接 R1、R2、R3。链路使用 202.100.0.0/24、192.168.10.0/24、172.16.10.0/24；环回和端口见 project/topology.json。

| 用例 | 阶段 | 操作与预期判据 | 第二阶段证据 |
| --- | --- | --- | --- |
| 09-01 启动与链路 | 01-base 四台 | 四台输出 /system resource print、/interface ethernet print、/ip address print。FW 分别 ping 202.100.0.1、192.168.10.2、172.16.10.3，验证三条直连应答。 | 工程截图、四端 Console |
| 09-02 静态路由 | 02-static FW | 对照 /ip route print detail，默认经 202.100.0.1，33.33.33.33/32 经 172.16.10.3。从 FW ping 1.1.1.1 和 33.33.33.33，抓 outside 与 DMZ 确认出接口。 | 路由表、转发 PCAP |
| 09-03 RIPv2 | 03-rip FW、R3 | DMZ 抓 UDP/520 核对版本和 R3 环回前缀，FW /routing route print detail 查活跃 3.3.3.0/24 经 R3。区分 33.33.33.33/32 静态与 RIP 学到的 /24。 | RIP 更新、FW RIB |
| 09-04 OSPF | 04-ospf FW、R2 | 双方 /routing ospf neighbor print detail 观察 Full，FW /routing route print detail 核对 R2 环回及实际前缀长度。 | 邻居、RIB |
| 09-05 RIP 导入 OSPF | 05-redistribute FW；随后 05-return-control R3 | 修改前后在 R2 查询 3.3.3.0/24，预期经 FW 的 OSPF 外部 E2。先记无回程对照，再应用临时回程，由 R2 /ping 3.3.3.3 src-address=192.168.10.2 count=3 并抓双向。 | 前后 RIB、失败对照、双向报文 |
| 09-06 默认注入 RIP | 06-default FW；收敛后 06-return-cleanup R3 | 对照 R3 的 0.0.0.0/0，按原件详细步骤以 R3 为接收端。检查来源 RIP、下一跳 172.16.10.100、报文实际 metric，另记其他静态前缀。移除临时回程后重复 09-05 的 ping。 | R3 RIB、RIP PCAP、连通日志 |
| 09-07 保存 | 配置结束 | 四台分别 /export file=cxy09-设备名 并查看 /file print；复核 RIB 与配置。 | 脱敏配置及持久化记录 |

ASA 原厂路由输出和课件的 RIP metric 5 独立验收。CHR 启用条件式默认通告，记录实际 metric。若该版本未发布默认路由，保留 RIB 和 RIP 更新用于诊断。R3 手写默认路由无法通过 09-06。
