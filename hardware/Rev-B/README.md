# NoModem-S3 Pro — by DIYIPCB · Rev B

> 实物验证待完成，图片为渲染。首批生产前请阅读[候选料号变更](SOURCING.md)。

**紧凑版 B**　上边缘直插手拔的 Nano-SIM，带常开卡检测。选用 GCT SIM8055-6-1-14-00-A 无定位柱款。CAD 库里的 J3 已按厂家顶视图转 180°，焊盘 1 位于左上，C5 接地，CD 在其左侧。SIM 卡从上边缘插入，预留手指拔卡空间。不是按压弹出式。使用 [GCT 图纸](https://gct.co/files/drawings/sim8055.pdf) 第 1 页对照实物检查方向、插入深度、开窗及外壳限位。卡座开口相对板边内缩约 0.8 mm，首件前先打印 1:1 样板试装。

上侧两只 M2.5 安装孔，孔径 2.7 mm。相对左上角中心坐标为 (3.15, 3.15) 和 (44.85, 3.15) mm。插拔 USB 时要支撑下侧板边。左侧主控模块的射频接口在其左上部，留出天线线缆弯曲空间。

## 工程内容

- 用 KiCad 10 打开 NoModem-S3-Pro.kicad_pro。解压后保持目录结构，以便加载本地符号、封装和模型。通用封装采用 KiCad 10 标准库。
- Schematic.pdf 是单页 A2 原理图。Assembly.html 是离线交互定位图，支持按位号和网络查找。图中左上角为原点，右为正 X，下为正 Y。
- BOM.csv 含 29 行、共 56 件装配物料。电阻和排针按规格选型。料号是候选值，尚未核对全套采购库存、替代料、贴装机封装方向或生命周期。
- Placement.csv 由 KiCad 导出 54 个顶层 SMT 坐标，不含 J4/J5 通孔排针。使用绝对坐标、单位 mm、Y 向上，板左上角 (110, -62)。Gerber 和钻孔使用同一原点。贴片前用板厂预览核对所有首脚、LED 极性、二极管阴极和 J3 方向。J1/J2 外壳有通孔焊脚。
- fabrication 内有 4 层铜、双面阻焊和丝印、顶面钢网、板边、独立 PTH / NPTH 钻孔及作业文件。只使用同一版次的全套文件。
- Board.png 为 KiCad 渲染。ESP32 模组、卡座及两种 QFN 用简化 3D 外形，不能用于外壳干涉签核。实物以相应厂商图纸为准。

## 板厂沟通参数

48 × 44 mm，R2 圆角，四层 FR-4，目标厚度 1.6 mm。建议外层 1 oz，内层 0.5 oz，沉金，过孔盖油。依次为 F.Cu 信号与铺地、In1.Cu 地、In2.Cu 3V2、B.Cu 信号与铺地。最小设计间距 0.15 mm，最窄走线 0.16 mm，常规过孔 0.50 / 0.25 mm。ESP32 标准封装带 0.20 mm 接地散热孔，向板厂确认孔径能力和焊膏防漏工艺。未锁定叠层介质。USB 全速主干线宽约 0.18 mm，原生 USB 平行段边到边间距约 0.22 mm，出焊盘处有变化。按具体叠层复核 90 Ω 差分阻抗及回流，未做阻抗实测。

## 引脚和电源

| 功能 | ESP32-S3 引脚或电路 |
|---|---|
| J1 左 USB-C | GPIO19 D−、GPIO20 D+，串联 22 Ω |
| J2 右 USB-C | CH343P 接 UART0，GPIO43 TX、44 RX。手动下载，按住 BOOT，点按 RST 后松开 BOOT |
| J3 Nano-SIM | TXS4555，GPIO9 EN、10 SEL、11 双向 IO、12 RST、13 CLK、14 CD，卡到位时 CD 拉低 |
| SW1 / SW2 / SW3 | EN 复位、GPIO0 下载、GPIO21 用户键，按下接地 |
| LED1 / LED2 / LED3 | 电源、VSIM、GPIO38。1.8 V 模式下 LED2 可能不亮，判断以 TP6 为准 |
| TP1 至 TP5 | 正面左到右为卡接口 EN、SEL、IO、RST、CLK，均在主控侧 |
| TP6 至 TP9 | 正面左到右为 VSIM、GND、3V2、VIN。VIN 为肖特基二极管后的电源 |
| J4 / J5 | 两组 1×10、2.54 mm 排针，逻辑电平 3.2 V，禁止从排针反灌电源 |

两个 USB-C 是 5 V 受电端，各有独立 CC 电阻与 ESD 保护，经肖特基二极管汇合。无 USB PD、自动下载电路、电池充电或 microSD。USB 设备枚举及供电预算未通过认证。TLV62569 的分压为 130 kΩ / 30 kΩ，目标 3.20 V。TXS4555 的逻辑电源用 3V2，卡侧稳压输入用 VIN。EN、SEL 均有下拉，默认关闭卡电源。

## 首件检查

1. 不装卡、不接外设。断电检查相邻引脚短路和电源对地阻值。先以单个 USB-C 口限流 5 V 供电。依次测 TP9 和 TP8，检查 3V2 在启动和无线接收时的电压、纹波与温升。再单独验证另一个 USB 口以及空闲端 VBUS 反向漏电。
2. 验证 USB 枚举、串口、复位和下载键。可先用 [NoModem 的纯接收扫描程序](https://github.com/jonathanmuller/NoModem/tree/main/apps/cell_scan) 做板级自检。射频口在模组上，载板无独立 LTE 射频前端。
3. 确认上电后 EN 低、VSIM 关闭，断电装入授权测试卡。检查 CD、卡电源和复位时序。SEL 低选 1.8 V，高选 2.95 V，仅在 EN 低、卡电源关闭时切换，按测试卡支持的电压操作。不要带电插拔。
4. 工程仅提供实体卡硬件。需要开发 ISO 7816 智能卡驱动并适配上游 SIM 接口。原版 SoftSIM 固件不会自动识别 J3。接入实验限有授权的屏蔽或有线测试环境。本包没有射频发射固件，也未经公网、运营商或法规验证。

## 检查范围

KiCad 10.0.5 ERC、补铜 DRC 和原理图一致性检查通过。另核对 53 个使用中的网络、BOM 位号和贴片坐标、Gerber 轮廓及钻孔分组。详见 checks 目录。自动 EMC 筛查有两项高优先级提示。GPIO2 是排针扩展信号，工具估计参考平面覆盖率约为 64%。其主要走线在 B.Cu，邻近 In2 电源面。首轮仅用作低速 GPIO。CARD_CLK 在板内 (30.6, 20.5) mm 处换层，最近地过孔中心距约 1.29 mm，超过工具 1 mm 的筛查阈值。上卡前检查时钟波形、串扰和回流路径。

EMC 清单是几何启发式提示，尚未做上电、示波器、射频、热、SPICE、EMC 实测或整机认证。项目为独立实验设计，未经 NoModem 上游作者验证。标准库来源为 [KiCad](https://gitlab.com/kicad/libraries/kicad-footprints)，库内容按 [KiCad 库许可](https://www.kicad.org/libraries/license/) 使用。

## 主要依据

[ESP32-S3-WROOM-1U](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) · [TXS4555](https://www.ti.com/lit/ds/symlink/txs4555.pdf) · [TLV62569](https://www.ti.com/lit/ds/symlink/tlv62569.pdf) · [CH343P](https://wiki.wirenboard.com/wiki/images/2/24/CH343.pdf) · [USB4105](https://gct.co/files/drawings/usb4105.pdf) · [NoModem 实体卡讨论](https://github.com/jonathanmuller/NoModem/issues/16)
