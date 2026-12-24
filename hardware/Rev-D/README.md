# NoModem-S3 Pro — by DIYIPCB · Rev D

> **工程评审版，尚未批准投产。** [English review notes](REVIEW.md) · [叠层和首件条件](FAB.md) · [测试记录表](BRINGUP.csv)

> 实物验证待完成，图片为渲染。首批生产前请阅读[候选料号变更](SOURCING.md)。

## 本版改动

R5 移到 U1 第 37 脚旁，电阻前走线从 45.21 mm 缩至 1.80 mm。保留两路 USB、自动下载、手动恢复焊盘及 3.20 V 分压。新增 V1 和 V2 两个二极管前测试点。J2 D+ 仍有两枚过孔，底层跨线下方在 L3 增加了局部地铜。

**R22、R23、R24、C15 一律不装。** 四个焊位没有钢网开口，未计入装配 BOM 和坐标。放电支路与串联 RC 支路均须在获得实测波形后再评估。不要凭空选阻值，也不要用零欧短接放电焊位。

## 首次使用

正面朝上，两个 Type-C 接口向下。接口外侧的大字标定位，内侧的小字说明用途。背面两侧排针按翻面后的实际位置标注，中间测试点表按正面顺序阅读。

| 接口或操作 | 使用方法 |
|---|---|
| 左侧 USB · NATIVE | 直连 ESP32-S3 的 USB 数据线。用于固件提供的 USB 通信或芯片原生调试，枚举方式随软件配置变化。 |
| 右侧 UART · AUTO FLASH | 推荐烧录口。用一根带数据功能的 USB 线连接电脑，选择 CH343P 对应的串口。使用支持 DTR/RTS 的驱动，保留 esptool 默认的烧录前复位和烧录后硬件复位。看日志时关闭串口硬件流控。 |
| USER | 唯一按键，GPIO21 上拉，按下接地。功能由固件定义，与下载流程无关。 |
| 仅重启 | 保持 TP12 松开，短接 TP10 与 TP11 后松开。 |
| 强制进入下载 | 保持 TP12 接 TP11，短接 TP10 与 TP11 后先松开 TP10，再等到进入 ROM 下载模式后松开 TP12。正常重启时保持 TP12 松开，短接 TP10 与 TP11 后松开。 |

## 如何读背面丝印

[正面渲染](Board.png) · [背面渲染](Rear.png) · [背面 1:1 打印图](Rear-1to1.pdf) · [English probe guide](PROBING.md)

看正面，USB 接口朝下。TP1–TP5、TP6–TP9、TP10–TP12 各行从左向右编号。背面的表格是对照表，探测前翻回正面。两侧排针的数字表示 GPIO 号。GPIO38 同时接 J5 第 9 脚和 LED3 的限流电阻 R19。

| 测量位置 | 用途与注意事项 |
|---|---|
| TP1–TP5 | 主控侧 SIM_EN、SEL、DATA、RST、CLK，额定逻辑电压为 3.20 V。TP3 DATA 对应 SIM_IO。TP1 只控制 SIM 接口。 |
| TP6、TP7 | VSIM 和 GND。1.8 V 模式下 LED2 可能不亮，直接测 TP6 对 TP7。 |
| TP8、TP9 | 3V2 是标称 3.20 V。VIN 在 D1/D2 汇合之后。 |
| TP10、TP11、TP12 | 正面 EN、GND、BOOT 分别对应主控 MCU_EN、地、GPIO0。 |
| TP13、TP14 | 正面 V1 对应 J1 VBUS，V2 对应 J2 VBUS，均在二极管之前。 |

**换卡前拔掉两个 USB 接口并断开所有其他电源。** 禁止通过排针、3V2、VIN 或测试点反向供电。CD 为低电平表示检测到卡。只有在 SIM_EN 为低且 VSIM 已关闭时才切换 SEL，低电平选择 1.8 V，高电平选择 2.95 V。根据测试卡规格选用电压。

## 自动下载电路

Rev D 去掉 SW1、SW2，保留 SW3。CH343P 的 12 脚 DTR# 和 13 脚 RTS# 通过 R20、R21 及两只 MMBT3904 交叉控制。R6 与 C12 为 EN 提供 10 kΩ 和 1 µF 的延时网络，R7 将 IO0 上拉。GPIO46 保持未连接。自动下载通过芯片 ROM 工作，无需给应用固件添加按键切换逻辑。

| DTR# 管脚电平 | RTS# 管脚电平 | 主控 EN | GPIO0 | 稳态作用 |
|---|---|---|---|---|
| 高 | 高 | 高 | 高 | 正常运行 |
| 高 | 低 | 低 | 高 | Q1 导通，保持复位 |
| 低 | 高 | 高 | 低 | Q2 导通。若 EN 此时从低回升，选择下载模式 |
| 低 | 低 | 高 | 高 | 释放两个控制脚 |

表中使用物理电平，串口软件的有效状态对应低电平。上表为设计预期，实际启动取决于复位时序、芯片配置和驱动。原理图第 09 区给出开关电路，第 02 区给出恢复焊盘。参见[乐鑫启动模式说明](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/boot-mode-selection.html#automatic-bootloader)和 [MMBT3904LT1G 引脚图](https://www.onsemi.com/pdf/datasheet/mmbt3904lt1-d.pdf)。

## 结构与卡座

**紧凑版 D**　上边缘直插手拔的 Nano-SIM，带常开卡检测。选用 GCT SIM8055-6-1-14-00-A 无定位柱款。CAD 库里的 J3 已按厂家顶视图转 180°，焊盘 1 位于左上，C5 接地，CD 在其左侧。SIM 卡从上边缘插入，预留手指拔卡空间。不是按压弹出式。使用 [GCT 图纸](https://gct.co/files/drawings/sim8055.pdf) 第 1 页对照实物检查方向、插入深度、开窗及外壳限位。卡座开口相对板边内缩约 0.8 mm，首件前先打印 1:1 样板试装。

上侧两只 M2.5 安装孔，孔径 2.7 mm。相对左上角中心坐标为 (3.15, 3.15) 和 (44.85, 3.15) mm。插拔 USB 时要支撑下侧板边。左侧主控模块的射频接口在其左上部，留出天线线缆弯曲空间。

## 工程内容

- 用 KiCad 10 打开 NoModem-S3-Pro.kicad_pro。解压后保持目录结构，以便加载本地符号、封装和模型。通用封装采用 KiCad 10 标准库。
- Schematic.pdf 是单页 A2 原理图。Assembly.html 是离线交互定位图，支持按位号和网络查找。图中左上角为原点，右为正 X，下为正 Y。
- BOM.csv 含 30 行、共 58 件装配物料。电阻和排针按规格选型。料号是候选值，尚未核对全套采购库存、替代料、贴装机封装方向或生命周期。
- Placement.csv 由 KiCad 导出 56 个顶层 SMT 坐标，不含 J4/J5 通孔排针。使用绝对坐标、单位 mm、Y 向上，板左上角 (110, -62)。Gerber 和钻孔使用同一原点。贴片前用板厂预览核对所有首脚、LED 极性、二极管阴极和 J3 方向。J1/J2 外壳有通孔焊脚。
- fabrication 内有 4 层铜、双面阻焊和丝印、顶面钢网、板边、独立 PTH / NPTH 钻孔及作业文件。只使用同一版次的全套文件。
- Board.png 为 KiCad 渲染。ESP32 模组、卡座及两种 QFN 用简化 3D 外形，不能用于外壳干涉签核。实物以相应厂商图纸为准。

## 板厂沟通参数

48 × 44 mm，R2 圆角，四层 FR-4，公称 1.6 mm。按 [DIYIPCB 四层选项](https://www.diyipcb.com/product/pcb-pcba-order-online/) 的 DIYI-04L-1.6-7628 建模，拟选沉金，过孔盖油。内层铜按表列 15.2 µm，不能直接套用 18 µm。工厂待确认项见 [FAB.md](FAB.md)。最小设计间距 0.15 mm，最窄实际走线 0.17 mm，常规过孔 0.50 / 0.25 mm。ESP32 模组封装另有 0.20 mm 接地孔。请确认钻孔及防漏锡工艺。

## 引脚和电源

| 功能 | ESP32-S3 引脚或电路 |
|---|---|
| J1 左 USB-C | GPIO19 D−、GPIO20 D+，串联 22 Ω |
| J2 右 USB-C | CH343P 接 UART0，GPIO43 TX、44 RX。DTR# 和 RTS# 自动控制烧录和重启 |
| J3 Nano-SIM | TXS4555，GPIO9 EN、10 SEL、11 双向 IO、12 RST、13 CLK、14 CD，卡到位时 CD 拉低 |
| SW3 | GPIO21 用户键，按下接地 |
| LED1 / LED2 / LED3 | 电源、VSIM、GPIO38。1.8 V 模式下 LED2 可能不亮，判断以 TP6 为准 |
| TP1 至 TP5 | 正面左到右为卡接口 EN、SEL、IO、RST、CLK，均在主控侧 |
| TP6 至 TP9 | 正面左到右为 VSIM、GND、3V2、VIN。VIN 为肖特基二极管后的电源 |
| TP10 至 TP12 | MCU_EN、地、GPIO0，用于手动恢复 |
| TP13 / TP14 | V1 为 J1 的 VBUS1，V2 为 J2 的 VBUS2，均位于肖特基二极管之前 |
| J4 / J5 | 两组 1×10、2.54 mm 排针，逻辑电平 3.2 V，禁止从排针反灌电源 |

两个 USB-C 是 5 V 受电端，各有独立 CC 电阻与 ESD 保护，经肖特基二极管汇合。无 USB PD、电池充电或 microSD。USB 设备枚举及供电预算未通过认证。TLV62569 的分压为 130 kΩ / 30 kΩ，目标 3.20 V。TXS4555 的逻辑电源用 3V2，卡侧稳压输入用 VIN。EN、SEL 均有下拉，默认关闭卡电源。

## 首件检查

1. 不装卡、不接外设。断电检查相邻引脚短路和电源对地阻值。先以单个 USB-C 口限流 5 V 供电。依次测 TP9 和 TP8，检查 3V2 在启动和无线接收时的电压、纹波与温升。再单独验证另一个 USB 口以及空闲端 VBUS 反向漏电。
2. 单独接 J2，检查串口枚举及 DTR# 和 RTS# 动作，观察 TP10、TP12 的复位与启动采样时序。连续烧录、自动重启并查看日志，再测试应急下载和 USER 按键。单独接 J1 复测原生 USB 和冷启动。可先用 [NoModem 的纯接收扫描程序](https://github.com/jonathanmuller/NoModem/tree/main/apps/cell_scan) 做板级自检。射频口在模组上，载板无独立 LTE 射频前端。
3. 确认上电后 SIM_EN 为低电平、VSIM 关闭，断电装入授权测试卡。检查 CD、卡电源和复位时序。SEL 低选 1.8 V，高选 2.95 V，仅在 SIM_EN 低、卡电源关闭时切换，按测试卡支持的电压操作。不要带电插拔。
4. 工程仅提供实体卡硬件。需要开发 ISO 7816 智能卡驱动并适配上游 SIM 接口。原版 SoftSIM 固件不会自动识别 J3。接入实验限有授权的屏蔽或有线测试环境。本包没有射频发射固件，也未经公网、运营商或法规验证。

## 检查范围

KiCad 10.0.5 ERC、补铜后 DRC、连通性和原理图一致性检查通过。核对 58 个使用中的网络、78 个封装、BOM 与坐标、板框和分离钻孔。EMC 几何筛查产生 20 条警告和 25 条提示，详见 [清单](checks/EMC-screen.csv)。重点复查 GPIO 回流、外层 SIM 时钟、USB 换层及开关电源。工具内置的频率假设不能作为本板测量值。

EMC 清单是几何启发式提示，尚未做上电、示波器、射频、热、SPICE、EMC 实测或整机认证。项目为独立实验设计，未经 NoModem 上游作者验证。标准库来源为 [KiCad](https://gitlab.com/kicad/libraries/kicad-footprints)，库内容按 [KiCad 库许可](https://www.kicad.org/libraries/license/) 使用。

## 主要依据

[ESP32-S3-WROOM-1U](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) · [TXS4555](https://www.ti.com/lit/ds/symlink/txs4555.pdf) · [TLV62569](https://www.ti.com/lit/ds/symlink/tlv62569.pdf) · [CH343P](https://wiki.wirenboard.com/wiki/images/2/24/CH343.pdf) · [USB4105](https://gct.co/files/drawings/usb4105.pdf) · [NoModem 实体卡讨论](https://github.com/jonathanmuller/NoModem/issues/16)
