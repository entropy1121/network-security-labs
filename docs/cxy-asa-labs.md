# CXY Lab09–11 · 共用 GNS3 环境

本页记录原厂环境。复用 Lab08 环境的等效工程、命令和用例见 [CHR 工程建设检查点](cxy-chr-phase1.md)。

三项工程采用教师指定的 Cisco ASAv 9.17.1 和 IOL Router 15.7，分别保存。09 与 11 复用地址、连线结构和端口规则，各自使用独立项目 UUID。10 的 outside 地址虽然与 09 和 11 重合，项目之间没有网络连线。

## 已验证及阻塞

- 隔离的 GNS3 Server 在 WSL 回环地址启动，`GET /v2/version` 返回 `2.2.61`。QEMU、KVM、uBridge 与 VPCS 已找到。只启动了临时 Server，退出时关闭该进程。
- 已核查 GNS3 使用的 QEMU、IOU、IOL 镜像目录和现有 appliance 定义。QEMU 中有 CHR、CE12800 和空白磁盘；未找到指定 Cisco 镜像。现有 appliance 列表无指定版本条目，常用本地 IOL 授权位置未见授权文件。本轮没有进入 ASAv/IOL Console。
- 三份工作副本分别提交给本机 GNS3 `/v2/projects/load`，均返回 HTTP 409，提示工程引用的 ASAv 镜像文件缺失。此处的镜像文件名为显式占位标记。依赖随工程加载的设备没有被启动。

## 拿到合法镜像后的复现

1. 在本机的 QEMU 和 IOU 镜像目录导入合法的 ASAv 9.17.1 和 IOL L3 15.7，按所获授权配置 IOL。已有 appliance 定义用作编译参数参考。ASAv 默认 VNC Console，IOL 使用 Telnet Console，建议先从两台设备的 `show version` 确认版本和网卡。不要把设备镜像、授权文件、密钥或完整含密配置放入仓库。
2. 在仓库根目录生成镜像已绑定的工程副本：

   ```text
   python scripts/cxy_asa_project.py --asav-image <本机ASAv文件名> --iol-image <本机IOL文件名> --output <独立工作目录>
   ```

   参数是文件名，GNS3 通过本机镜像目录解析。工程默认 `auto_start=false`。GNS3 2.2.61 的 ASAv 第 0 个适配器为管理口，第 1 个适配器为 Gi0/0，第 2 个为 Gi0/1；IOL 首组适配器从 E0/0 开始。根据图和实际接口再检查一次。
3. 关闭同项目 ID 的其他副本。依次打开 09 → 10 → 11，每次只操作一个项目。应用该项目 `configs` 中指定阶段的配置。在实验 `README` 指定的基线点停下，将输出和抓包另存后再应用下一阶段。
4. Lab11 只有 FTP 导出阶段需要桥接到指定的本机隔离网卡。连接 Cloud 前确认它指向课程专用虚拟网段。导出服务器使用临时凭据，不将设备、明文 FTP 或 Telnet 接到物理局域网。

## 验收和证据

运行 `python scripts/cxy_asa_verify.py` 可复核三份计划的配置、地址、端口和验收矩阵。这是离线一致性检查。设备通过或失败的判断以各阶段设备命令、独立报文和策略计数为准。原始 PCAP、敏感设备备份与可识别的截图放在仓库外，公开记录只提交可分发的删敏摘要。
