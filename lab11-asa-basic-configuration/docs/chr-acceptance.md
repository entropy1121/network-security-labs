# Lab11 · 防火墙基础配置 CHR 验收用例

本页记录用例设计，[实际结果](../evidence/chr-phase2-results.csv)另存。原件第 13 章第 6–55 页。见[共享入口](../../docs/cxy-chr-phase1.md)。三域拓扑复用 Lab09 地址及连线，使用独立 UUID。FTP 对端 10.0.0.100/24 与 FW 的 ether6 10.0.0.1/24 隔离直连。

| 用例 | 阶段 | 操作与预期判据 | 第二阶段证据 |
| --- | --- | --- | --- |
| 11-01 设备与安全域 | 01-base FW、R1–R3 | /system resource print、/ip address print、/ip firewall filter print detail；FW 分别 ping 三台邻居。按 outside 0、inside 100、DMZ 50 逐对核对高到低新流与反向阻断。 | 工程截图、地址和规则 |
| 11-02 域名、时钟、日志 | 01-base FW | 查看 /system identity print、/ip dns static print、/system clock print、/system logging print。若时钟与本地时间不符，在 Console 校准。发起一次受限管理连接或反向 ICMP，留存带时间的内存日志。 | 域名记录、时钟、日志 |
| 11-03 Telnet | 03-telnet FW | 本机建立临时课程账号。从 R2 /system telnet 192.168.10.100 登录并核对身份；从 R3 请求同目标，检查限制和日志。 | 双端会话、拒绝计数，凭据不记录 |
| 11-04 SSH-only | 04-ssh-only FW | R2 /system ssh 192.168.10.100 user=<临时课程账号> 认证后确认身份；重测 R2 Telnet 和 R3 SSH 均拒绝。 | SSH 会话及两条拒绝对照 |
| 11-05 ICMP 状态检查 | 05-icmp-state FW | R2 先后 ping R1 202.100.0.1 与 R3 172.16.10.3；启用前后用新探测并抓双侧，区分请求与回包。R1 → R2 192.168.10.2 主动请求保持拒绝并核对日志。 | 双向抓包、规则及拒绝计数 |
| 11-06 保存和重启 | 05 后，FTP 前 | 四台 /export file=cxy11-设备名；通过 GNS3 重启，重取启动时间、接口及规则，复跑 SSH、Telnet 拒绝及三条 ICMP 对照。 | 重启前后输出、持久化证据 |
| 11-07 FTP 导出 | 07-ftp FW、FTP；再 07-cleanup FTP | 在 FTP Console 建立只限 FW 源地址的临时写入账号。FW ping 10.0.0.100 并导出 cxy11-fw.rsc，用 /tool fetch address=10.0.0.100 mode=ftp upload=yes src-path=cxy11-fw.rsc dst-path=cxy11-fw.rsc 和临时凭据上传。对端 /file print detail 核对字节数，两端取回副本比较 SHA-256。关闭 FTP、撤销临时账号。 | 收端回执、校验、服务关闭记录 |

三域方向使用显式规则，ICMP 回包使用连接跟踪。Cisco Security Level、nameif、域名命令、MPF、informational 日志缓冲级别、课件指定旧 SSH 算法、IIS/VMware DHCP 和 ASA running-config 导出属于原厂路线。等效 SSH 使用 RouterOS 强加密模式并记录实际协商结果。
