# IPsec 报文分析

R1 内网入口的 Simulation PDU 显示源 192.168.3.1、目的 192.168.2.1、协议 0x01 和 ICMP Echo Request；R4 入口显示外层 200.100.14.1 → 200.100.24.2、协议 0x32（ESP），SPI 0x5C533690。反向 SW Trunk 出站帧为 200.100.24.2 → 200.100.14.1，802.1Q TCI 0x000a（VLAN 10），SPI 0xAAE6FBE8。

R1 出站 SPI 对应 R2 入站，R2 出站 SPI 对应 R1 入站：每条 SA 单向，接收端通过 SPI 识别其入站 SA。两端 CLI 中 QM_IDLE/ACTIVE、双向 SPI 与 4→14→19→24 的加解密计数共同支持隧道在仿真中工作；Ping 本身不能排除明文路径。各 PDU 截图中 ESP 与 ICMP 序号属于不同序列空间，不能据此拼成同一请求/应答。图像为模拟器 PDU 界面，非 PCAP。
