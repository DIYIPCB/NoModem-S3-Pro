# NoModem-S3 Pro

**Rev D 工程评审版** · 借助 OpenAI Codex，由 **[DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/zh.html)** 设计 · [English](README.md)

一款面向软件定义 LTE 研究的 ESP32-S3 开源硬件平台，提供实体 Nano-SIM 接口。

<a href="hardware/Rev-D/Perspective.png"><img align="right" width="42%" src="hardware/Rev-D/Perspective.png" alt="Rev D 斜视渲染图，顶部是 Nano-SIM 卡座，中间有三枚应急焊盘，下方是两个 USB-C 接口"></a>

- **ESP32-S3-WROOM-1U**，16 MB Flash 和 8 MB PSRAM
- **实体 Nano-SIM 接口**，直插手拔，带卡检测
- **软件定义无线电研究**，灵感来自 [NoModem](https://github.com/jonathanmuller/NoModem)
- **双 USB Type-C**，分别连接原生 USB 和 UART 自动烧录
- **开源 KiCad 工程**，含原理图、BOM 和 Gerber
- **48 × 44 mm** 四层 PCB，设有 14 个测试焊盘

*图为 Rev D 的 KiCad 渲染图，实物尚未测试。*

<br clear="both">

> **Rev D 正在评审，实物尚未验证。** [改动与待验证事项](hardware/Rev-D/REVIEW.md) · [板厂参数](hardware/Rev-D/FAB.md) · [首件测试表](hardware/Rev-D/BRINGUP.csv) · [上一版 Rev C](hardware/Rev-C)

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

**目前已验证到哪一步？** 设计文件已通过 [ERC](hardware/Rev-D/checks/ERC.txt) 和 [DRC](hardware/Rev-D/checks/DRC.txt)。目前没有随板提供实体 SIM 驱动。Rev D 的读卡、小区扫描和联网功能均未实测，详见[验证记录](TESTING.md)。

## Rev D 更新内容

R5 移至主控 UART0 发送端附近，电阻前走线缩短至 1.8 mm。新增 TP13 和 TP14，用于分别测量两个 USB 口的输入电压。R22、R23、R24 和 C15 预留给放电及阻尼实验，首批全部不装。感谢 [Denys](https://github.com/disclaimer8) 对 Rev C 的评审和测试建议。

## Rev D 使用方法

正面朝上，两个 USB-C 接口朝下。烧录和查看串口日志用右侧 **UART**，左侧 **USB** 直连 ESP32-S3。右侧 CH343P 通过 DTR、RTS 和两只三极管控制自动下载与重启。用支持这两条控制线的驱动和 esptool 默认复位方式，正常烧录无需按键。自动切换时序待实测。

**手动恢复**　正面朝上，USB 接口在下，应急焊盘从左至右依次为 **TP10 EN、TP11 GND、TP12 BOOT**。保持 TP12（GPIO0）接地，短接 TP10（MCU_EN）与 TP11 后松开 TP10，进入 ROM 下载模式后再松开 TP12。TP1 控制 SIM 接口使能。

**[测试点说明与操作注意事项](hardware/Rev-D/README.md)** · [背面丝印等比例打印图](hardware/Rev-D/Rear-1to1.pdf)

背面表格的测试点按正面观察顺序排列。TP1–TP5 属于主控侧 3.20 V 逻辑，测卡电源请用 TP6。换卡前须拔掉两根 USB 线并断开其他电源。禁止从排针、3V2 或 VIN 反向供电。排针 J5 上的 GPIO38 同时通过 R19 驱动 LED3。

[Rev D 设计文件](hardware/Rev-D) · [原理图](hardware/Rev-D/Schematic.pdf) · [物料清单](hardware/Rev-D/BOM.csv) · [生产文件](hardware/Rev-D/fabrication)

## 查看设计

[KiCad 10 工程](hardware/Rev-D/NoModem-S3-Pro.kicad_pro) · [原理图 PDF](hardware/Rev-D/Schematic.pdf) · [物料清单](hardware/Rev-D/BOM.csv) · [贴片坐标](hardware/Rev-D/Placement.csv) · [Gerber 与钻孔文件](hardware/Rev-D/fabrication)

下载评审提交对应的完整仓库，解压后保留工程与本地库的目录结构。外部模型需要 KiCad 标准库。在本地打开 `hardware/Rev-D/Assembly.html` 可定位元件和网络。制板前请阅读[工程说明](hardware/Rev-D/README.md)和[候选料号变更](hardware/Rev-D/SOURCING.md)，核对元件方向与叠层。

<p align="center">
  <a href="hardware/Rev-D/Board.png"><img width="46%" src="hardware/Rev-D/Board.png" alt="Rev D 正面 CAD 渲染图，显示接口及测试点位置"></a>
  <a href="hardware/Rev-D/Rear.png"><img width="46%" src="hardware/Rev-D/Rear.png" alt="Rev D 背面 CAD 渲染图，显示 DIYIPCB 标志和引脚表"></a>
</p>

*正反面 CAD 渲染图，点击可放大查看。*

| 模块 | 连接说明 |
| --- | --- |
| ESP32-S3-WROOM-1U-N16R8 | 模组带外接天线接口，板上无独立 LTE 射频前端。 |
| J1 和 J2 | 原生 USB 接 GPIO19/20，CH343P 桥接 UART0 的 GPIO43/44。DTR、RTS 控制自动下载和复位。 |
| J3 Nano-SIM | GCT SIM8055 卡座和 TXS4555 接口，卡侧可选 1.8 V 或 2.95 V。SIM_EN 9、SEL 10、DATA 11、RST 12、CLK 13、CD 14。 |
| 测试点和排针 | TP1–5 引出主控侧信号，TP6–9 分别为 VSIM、GND、3V2、VIN。TP10–12 为 MCU_EN、GND、GPIO0 三个应急焊盘。TP13 和 TP14 分别为 VBUS1 和 VBUS2。两组 10 针排针使用 3.2 V 逻辑电平。 |

## 与原版 NoModem 的关系

[原版 NoModem](https://github.com/jonathanmuller/NoModem) 提供纯接收的小区扫描程序，在实验室数据通信实验中使用 SoftSIM 配置文件。DIYIPCB 独立设计了 Rev D，方便开发者测量实体卡接口。现有 SoftSIM 程序不能直接驱动 J3 卡座，相关背景可查看[上游实体卡讨论](https://github.com/jonathanmuller/NoModem/issues/16)。

插拔卡前务必断电。仅使用授权测试卡，发射实验限于获得授权的隔离实验室。

## 参与 Rev D 验证

- **机械试装**　按 100% 比例打印 [1:1 试装图](hardware/Rev-D/Footprint-1to1.pdf)，检查板边能否留出手指拔卡的空间。
- **布局复核**　参考 [EMC 初筛结果](hardware/Rev-D/checks/EMC-screen.csv)，检查 J2 D+、GPIO 的回流路径和 SIM 时钟走线。
- **实物测试**　按 [Rev D 首件测试表](hardware/Rev-D/BRINGUP.csv)记录板号、仪器及测量结果，提交到 [Issues](https://github.com/DIYIPCB/NoModem-S3-Pro/issues)。公开前请删除卡号、密钥和位置数据。

## 贡献与致谢

| 贡献内容 | 贡献者 |
|---|---|
| 原版 NoModem 项目 | [Jonathan Muller](https://github.com/jonathanmuller) 和 [上游贡献者](https://github.com/jonathanmuller/NoModem/graphs/contributors) |
| Rev D 硬件设计 | [DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/) |
| PCB 设计与文档辅助 | OpenAI Codex |
| Rev C 设计评审及测试方案 | [Denys (@disclaimer8)](https://github.com/disclaimer8) |
| Rev D 引脚表、背面丝印及 SIM 测试点使用评审 | [Hank (@HankGrimm)](https://github.com/HankGrimm) |

[贡献指南](CONTRIBUTING.md) · [硬件许可](LICENSE) · [第三方声明](THIRD_PARTY_NOTICES.md) · [项目介绍博客（英文）](https://esp32s.com/blog/nomodem-esp32-s3-lte-diyipcb-nano-sim/)
