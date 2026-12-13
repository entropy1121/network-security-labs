# CXY Lab09–11 · CHR 工程建设检查点

阶段一已保存三个独立 GNS3 工程、分阶段配置及验收用例。三个项目共享原 Lab08 的 RouterOS CHR 7.23.8 基础镜像、QEMU、GNS3 2.2.61、VPCS 和 Python 标准库。Lab11 的 FTP 端点也使用 CHR，无需新增服务软件。第二阶段观测见[运行与证据索引](cxy-chr-phase2.md)。原厂 ASAv、IOL 的验收矩阵见[原厂路线](cxy-asa-labs.md)。

| 教师原件 | 独立工程 | 第二阶段入口 |
| --- | --- | --- |
| 课堂实验9，第14章 ASA 防火墙的路由配置 | [Lab09 CHR](../lab09-asa-routing/project/CXY-Lab09-CHR-Routing.gns3) · 4 节点 / 3 链路 | [配置顺序与用例](../lab09-asa-routing/docs/chr-acceptance.md) |
| 课堂实验10，第15章 ASA 防火墙的 NAT 和 ACL 配置 | [Lab10 CHR](../lab10-asa-nat-acl/project/CXY-Lab10-CHR-NAT-ACL.gns3) · 11 节点 / 10 链路 | [配置顺序与用例](../lab10-asa-nat-acl/docs/chr-acceptance.md) |
| 课堂实验11，第13章 ASA 防火墙的基本配置 | [Lab11 CHR](../lab11-asa-basic-configuration/project/CXY-Lab11-CHR-Basic-Configuration.gns3) · 5 节点 / 4 链路 | [配置顺序与用例](../lab11-asa-basic-configuration/docs/chr-acceptance.md) |

## 与 Lab08 共用的资源

- [Lab08 复现记录](../lab08-policy-based-routing/docs/reproduction.md) 所用的已验证本地工程在 D:\Downloads\Lab08_PBR_Codex\Lab08_PBR_Codex\final-delivery\GNS3-project-verified-20261206。复用其 QEMU e1000、IDE、linked clone、Telnet Console 参数和按端点映射的建设方法。每台 CHR 的运行盘独立，三项工程 UUID 各不相同。
- 本地资源中的 chr_cli.py、vpcs_commands.py 原样收录至 scripts/lab08-console，脚本通过本机回环访问 Console。配置下发需要节点已启动及 CHR Console 已登录。首次启动遇到登录提示时，先完成正常本机初始化，再运行命令。此时不要运行 Lab08 自带的全量建网或初始化脚本，里面的项目名、端口和分阶段配置属于旧实验。
- 原始地址、设备位置和端口见各项目的 project/topology.json。除 Lab11 FTP 独立直连外，沿用原件连线。防火墙 Gi0/1、Gi0/2、Gi0/3 映射 CHR ether1、ether2、ether3；Lab11 FTP Gi0/6 映射 ether6。边缘 E0/0、E0/1 分别映射 ether1、ether2，Lo0/Lo1 由无成员桥承载。三项目无 Cloud 或外部 NAT 节点。

## 开始第二阶段时

1. 在现有 GNS3 Server 的课程隔离环境中打开对应 .gns3，避免同 UUID 的副本同时打开。先确认项目名称含 CHR，再启动该项目。逐台核对初始地址、默认策略和服务。配置面向空白的独立 CHR 运行盘，应从空白快照开始，每个阶段只下发一次。
2. 从 GNS3 API GET /v2/projects/<project-id>/nodes 保存节点清单。使用项目文件里的 project_id，从 Server 所在 WSL 运行以下命令。命令需要本机控制台端口，不使用硬编码的 Lab08 端口。每执行一次都检查 Prompt、指令返回及实际配置，再进入下一阶段。

   ~~~text
   python -B scripts/cxy_chr_stage.py 09 FW 01-base nodes09.json ../evidence09/09-01-FW.txt
   python -B scripts/cxy_chr_stage.py 09 FW 01-base nodes09.json ../evidence09/09-01-FW.txt --execute
   ~~~

   第一条仅预览并保持离线。第二条实际下发，需在第二阶段使用。VPCS 传入阶段名 base；其它操作、协议收敛观测、PCAP 和交互式登录按各实验用例执行。保存原始日志、抓包和脱敏展示材料时分目录。临时 SSH/Telnet/FTP 凭据仅在本机交互中输入。
3. 执行阶段后导出运行配置，并用对应的只读命令证明配置生效。应用 NAT/状态规则前后用新流，必要时清空该项目 FW 的实验连接跟踪。任何失败保留原始证据。未采到足够证据的项目保持未验收。

离线复核使用 python -B scripts/cxy_chr_project.py --check 和 python -B scripts/cxy_asa_verify.py。CHR 项目构建脚本无网络调用。RouterOS 参数依据以前的实测配置和厂商文档准备，仍需在第二阶段确认本版设备行为。 [RIP 配置](https://help.mikrotik.com/docs/spaces/ROS/pages/30474256/Moving%20from%20ROSv6%20to%20v7%20with%20examples) · [OSPF 实例](https://manual.mikrotik.com/docs/cli-reference/routing/ospf/instance/) · [FTP Fetch](https://help.mikrotik.com/docs/spaces/ROS/pages/8978514/Fetch)
