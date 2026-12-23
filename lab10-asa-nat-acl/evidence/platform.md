# 平台证据与设备采集状态

2026-12-13，在本机 WSL 以独立配置启动了回环地址上的 GNS3 Server。真实 `/v2/version` 返回 GNS3 2.2.61，QEMU、uBridge、VPCS 与 KVM 检查通过。Server 在探测后已关闭。

本实验的原生工程工作副本由 GNS3 Server 处理，首次测试发现缺少显式 QEMU 架构并已修正。随后导入返回 HTTP 409，服务端诊断为 `The image AUTHORIZED_ASAV_9.17.1.qcow2 is missing`。该文件名是占位符。本机 GNS3 镜像目录没有 ASAv 9.17.1 和 IOL 15.7，常用位置未见 IOL 授权文件。真实设备 Console 和功能测试未开始。

验收矩阵列出的 Console、运行拓扑截图、连通日志和 PCAP 均待实际组织采集，文件名只是对应关系。未用其他平台或教师示范输出填充设备证据。
