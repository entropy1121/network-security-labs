# Lab09 · 公开证据索引

本目录区分公开可下载材料与本机原始证据档案，避免把验收表中的文件名误认为仓库内的下载路径。

## 当前公开材料

- [chr-phase2-results.csv](chr-phase2-results.csv)：CHR 等效实验的结果摘要及原始记录文件名。
- [chr-phase2-sha256.csv](chr-phase2-sha256.csv)：本机原始记录的文件大小与 SHA-256 清单；**该清单不包含对应文件字节**。
- [report-figures](report-figures/)：报告使用的实测记录图。
- [platform.md](platform.md)：GNS3 平台状态及 ASA/IOL 原厂镜像缺失说明。

## 原始记录的范围

chr-phase2-results.csv 中的 TXT、BIN、PCAP 文件名对应实验时保存的本机原始记录；这些原始文件未随当前公开仓库发布。SHA-256 清单用于核对本机归档文件的完整性，不代表教师可以从 GitHub 下载这些原始文件。

因此，公开仓库可以复核分阶段配置、GNS3 工程、验收矩阵、结果摘要和报告图；不能把未发布的 Console 文本或 PCAP 描述为公开附件。

## 平台边界

本实验通过 RouterOS CHR 完成等效验证。Cisco ASA/IOL 原厂设备未启动，原厂命令和行为未验收。CHR 的 PASS 不代表 ASA 原厂验收通过。
