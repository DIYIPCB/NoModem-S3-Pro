# NoModem-S3 Pro

**Rev B** · 由 **[DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/zh.html)** 设计 · [English](README.md)

一款面向软件定义 LTE 研究的 ESP32-S3 开源硬件平台，提供实体 Nano-SIM 接口。

<a href="preview.png"><img align="right" width="42%" src="preview.png" alt="Rev B 斜视渲染图，顶部是 Nano-SIM 卡座，中间有九个测试点，下方是两个 USB-C 接口"></a>

- **ESP32-S3-WROOM-1U**，16 MB Flash 和 8 MB PSRAM
- **实体 Nano-SIM 接口**，直插手拔，带卡检测
- **软件定义无线电研究**，灵感来自 [NoModem](https://github.com/jonathanmuller/NoModem)
- **双 USB Type-C**，分别连接原生 USB 和 UART
- **开源 KiCad 工程**，含原理图、BOM 和 Gerber
- **48 × 44 mm** 四层 PCB，设有九个测试点

*图为 Rev B 的 KiCad 渲染图，实物尚未测试。*

<br clear="both">

## 开发进度

| 项目 | 状态 |
| --- | --- |
| 硬件设计 | ✅ 已完成 |
| PCB 布局与布线 | ✅ 已完成 |
| 原型板装配 | ⏳ 待进行 |
| 板级验证 | ⏳ 待进行 |
| 实体 SIM 驱动 | 🚧 已列入计划 |
| 本板 LTE 小区扫描 | 🧪 待验证 |
| 实体 SIM 卡 LTE 联网 | 🔬 研究阶段 |

**目前已验证到哪一步？** 设计文件已通过 [ERC](hardware/Rev-B/checks/ERC.txt) 和 [DRC](hardware/Rev-B/checks/DRC.txt)。目前没有随板提供实体 SIM 驱动。Rev B 的读卡、小区扫描和联网功能均未实测，详见[验证记录](TESTING.md)。

## 查看设计

[KiCad 10 工程](hardware/Rev-B/NoModem-S3-Pro.kicad_pro) · [原理图 PDF](hardware/Rev-B/Schematic.pdf) · [物料清单](hardware/Rev-B/BOM.csv) · [贴片坐标](hardware/Rev-B/Placement.csv) · [Gerber 与钻孔文件](hardware/Rev-B/fabrication)

[下载完整仓库](https://github.com/DIYIPCB/NoModem-S3-Pro-by-DIYIPCB/archive/refs/heads/main.zip)，解压后保留工程与本地库的目录结构。外部模型需要 KiCad 标准库。在本地打开 `hardware/Rev-B/Assembly.html` 可定位元件和网络。制板前请阅读[工程说明](hardware/Rev-B/README.md)和[候选料号变更](hardware/Rev-B/SOURCING.md)，核对元件方向与叠层。

<p align="center">
  <a href="hardware/Rev-B/Board.png"><img width="46%" src="hardware/Rev-B/Board.png" alt="Rev B 正面 CAD 渲染图，显示接口及测试点位置"></a>
  <a href="hardware/Rev-B/Rear.png"><img width="46%" src="hardware/Rev-B/Rear.png" alt="Rev B 背面 CAD 渲染图，显示 DIYIPCB 标志和引脚表"></a>
</p>

*正反面 CAD 渲染图，点击可放大查看。*

| 模块 | 连接说明 |
| --- | --- |
| ESP32-S3-WROOM-1U-N16R8 | 模组带外接天线接口，板上无独立 LTE 射频前端。 |
| J1 和 J2 | 原生 USB 接 GPIO19/20，CH343P 桥接 UART0 的 GPIO43/44。手动下载和复位。 |
| J3 Nano-SIM | GCT SIM8055 卡座和 TXS4555 接口，卡侧可选 1.8 V 或 2.95 V。EN 9、SEL 10、I/O 11、RST 12、CLK 13、CD 14。 |
| 测试点和排针 | TP1–5 引出主控侧信号，TP6–9 分别为 VSIM、GND、3V2、VIN。两组 10 针排针使用 3.2 V 逻辑电平。 |

## 与原版 NoModem 的关系

[原版 NoModem](https://github.com/jonathanmuller/NoModem) 提供纯接收的小区扫描程序，在实验室数据通信实验中使用 SoftSIM 配置文件。DIYIPCB 独立设计了 Rev B，方便开发者测量实体卡接口。现有 SoftSIM 程序不能直接驱动 J3 卡座，相关背景可查看[上游实体卡讨论](https://github.com/jonathanmuller/NoModem/issues/16)。

插拔卡前务必断电。仅使用授权测试卡，发射实验限于获得授权的隔离实验室。

## 参与 Rev B 验证

- **机械试装**　按 100% 比例打印 [1:1 试装图](hardware/Rev-B/Footprint-1to1.pdf)，检查板边能否留出手指拔卡的空间。
- **布局复核**　参考 [EMC 初筛结果](hardware/Rev-B/checks/EMC-screen.csv)，检查 GPIO2 回流路径和 CARD_CLK 换层处的接地过孔。
- **实物测试**　按[首件检查清单](TESTING.md)记录板号、仪器及测量结果，提交到 [Issues](https://github.com/DIYIPCB/NoModem-S3-Pro-by-DIYIPCB/issues)。公开前请删除卡号、密钥和位置数据。

[贡献指南](CONTRIBUTING.md) · [硬件许可](LICENSE) · [第三方声明](THIRD_PARTY_NOTICES.md) · [项目介绍博客（英文）](https://esp32s.com/blog/nomodem-esp32-s3-lte-diyipcb-nano-sim/) · [已焊接工程样板](https://www.diyipcb.com/product/nomodem-s3-pro-rev-b/)
