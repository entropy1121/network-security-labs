# 实测记录摘录

来源：Lab12 修订 Word 报告中保存的设备输出与抓包解析。此页不是原始 PCAP 或实时终端截图。

- 双端 IKE peer：established；双向 ESP SA：mature。
- FW1 两方向 ESP SA 的 current-packets 从各 5 增至各 15。
- R2 两种源地址的测试结果：5/5 与 0/5。
- 临时 ICMP 拒绝规则：3 包、252 字节；移除后连通恢复。
- RouterOS fetch 返回 HTTP 200。

实际 ESP 报文解析摘录：

```text
202.1.1.100 > 202.2.2.2: ESP(spi=0x6fd14d53,seq=0x6), length 132
```

该外层报文使用 IPv4 协议号 50。原始抓包未随当前材料上传，内网 ICMP 与外层 ESP 的同次抓包对照未独立完成。
