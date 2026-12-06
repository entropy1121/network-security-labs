# Lab08复现与证据说明

工程：本地交付工程（虚拟磁盘不公开）。打开前关闭同ID的其他工程副本。使用已有合法CHR基础镜像；基础镜像不随交付发布。工程14节点15链路，无Cloud/NAT；各设备配置保存在虚拟磁盘中，文本导出见configs/routeros及evidence/retest-20261206/export-*.txt。

启动后等待OSPF邻居Full和路由稳定。PC3执行trace 202.100.199.18，经R1；PC4同目标经R2；PC3执行trace 176.16.50.10，经SW1直达。PC6执行trace 7.0.0.1及trace 7.0.0.2。VPCS末跳“*目标地址、ICMP type 3 code 3”表示UDP探测到达目标。

全网互通：每台PC分别对其他五台执行ping <IP> -c 3；地址见报告规划表。共30个方向90个请求。本次全数响应，原始日志为allpairs-PC1至PC6.txt/txt。

无备用下一跳的历史对照：stage4-r1-down.txt确认odd表仅一条默认路由且ether1禁用；stage4-pc3.txt记录目标未到达。不要把随后stage5添加备用路由后的输出混为本阶段。补充OSPF内网宣告后的双向故障与恢复以stage8–10和retest-20261206/settled为准。

来源：图1为实际GNS3截图，其余图依据真实CLI日志及PCAP数据制作。final-acceptance-figures为新增六图及其文字源；原图和原始日志均保留。PCAP目录保存原始捕获与tshark分析。

本次测试每条控制台命令约28秒超时，TCP连接10秒；GNS3 API GET为8秒、POST为35秒；全网测试进程150秒、最终重启验证90秒总超时。禁止将启动未收敛结果用作稳定路径验收。首轮解析未识别星号目标的误判保留在旧results.json；有效结果以settled、policy-check和archive-restart-results.json为准。

策略撤销有效复测：policy-check中明确禁用编号1、2并打印确认X标志；PC3/PC4均经R2，恢复后PC3经R1。settled中按in-interface查找未产生预期停用的操作不是有效撤销证据。
