# NoModem-S3 Pro

**Rev B** · Designed by **[DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/)** · [简体中文](README_CN.md)

An open-source ESP32-S3 hardware platform for software-defined LTE research, featuring a physical Nano-SIM interface.

<a href="preview.png"><img align="right" width="42%" src="preview.png" alt="KiCad rendering of Rev B with the Nano-SIM socket at the top, nine test pads and two USB-C ports"></a>

- **ESP32-S3-WROOM-1U** with 16 MB flash and 8 MB PSRAM
- **Physical Nano-SIM interface** with a push-pull socket and card detection
- **Software-defined radio** research inspired by [NoModem](https://github.com/jonathanmuller/NoModem)
- **Dual USB Type-C** for native USB and UART
- **Open-source KiCad hardware** with schematics, BOM and Gerbers
- **48 × 44 mm** four-layer PCB with nine test points

*Rev B KiCad render. Physical testing is pending.*

<br clear="both">

## Development status

| Feature | Status |
| --- | --- |
| Hardware design | ✅ Completed |
| PCB layout | ✅ Completed |
| Prototype assembly | ⏳ Pending |
| Board validation | ⏳ Pending |
| Physical SIM driver | 🚧 Planned |
| LTE scanner on this board | 🧪 Pending validation |
| Physical SIM LTE connectivity | 🔬 Research stage |

**Verified so far** — The [ERC](hardware/Rev-B/checks/ERC.txt) and [DRC](hardware/Rev-B/checks/DRC.txt) reports cover the design files. No physical SIM driver is included. Card communication, LTE scanning and network connectivity on Rev B remain unverified. See the [test log](TESTING.md) for the evidence behind each milestone.

## Start with the design

[KiCad 10 project](hardware/Rev-B/NoModem-S3-Pro.kicad_pro) · [Schematic PDF](hardware/Rev-B/Schematic.pdf) · [BOM](hardware/Rev-B/BOM.csv) · [Placement CSV](hardware/Rev-B/Placement.csv) · [Gerbers and drills](hardware/Rev-B/fabrication)

Download the [complete repository](https://github.com/DIYIPCB/NoModem-S3-Pro-by-DIYIPCB/archive/refs/heads/main.zip) and keep the local libraries beside the KiCad project. Install the standard KiCad libraries for external models. Open `hardware/Rev-B/Assembly.html` locally to find components and nets. Review the [sourcing notes](hardware/Rev-B/SOURCING.md), component orientation and stack-up before fabrication.

<p align="center">
  <a href="hardware/Rev-B/Board.png"><img width="46%" src="hardware/Rev-B/Board.png" alt="Rev B front CAD view with connectors and test points"></a>
  <a href="hardware/Rev-B/Rear.png"><img width="46%" src="hardware/Rev-B/Rear.png" alt="Rev B back CAD view with DIYIPCB logo and printed pin map"></a>
</p>

*Front and back CAD renders. Open either image for the full-size view.*

| Block | Connections |
| --- | --- |
| ESP32-S3-WROOM-1U-N16R8 | External antenna connector on the module. No dedicated LTE RF front end. |
| J1 and J2 | Native USB on GPIO19/20. CH343P bridges UART0 on GPIO43/44. Manual BOOT and reset. |
| J3 Nano-SIM | GCT SIM8055 and TXS4555, selectable 1.8 V or 2.95 V. EN 9, SEL 10, I/O 11, RST 12, CLK 13, CD 14. |
| Test points and headers | TP1–5 expose host control signals. TP6–9 expose VSIM, GND, 3V2 and VIN. Two 10-pin headers use 3.2 V logic. |

## How this relates to NoModem

[The original NoModem project](https://github.com/jonathanmuller/NoModem) includes a receive-only cell scanner and uses a SoftSIM profile for its lab data experiments. DIYIPCB designed Rev B independently to make a physical card interface accessible for measurement. The [upstream SIM discussion](https://github.com/jonathanmuller/NoModem/issues/16) explains the software gap. The existing SoftSIM build cannot operate J3 on its own.

Power off before changing cards. Use only authorized test cards. Keep transmitting experiments in authorized, isolated labs.

## Help validate Rev B

- **Mechanical fit** — Print the [1:1 outline](hardware/Rev-B/Footprint-1to1.pdf) at 100% and check whether you can grip the card at the board edge.
- **Layout review** — Inspect the GPIO2 return path and the ground via near CARD_CLK in the [EMC screening report](hardware/Rev-B/checks/EMC-screen.csv).
- **Bench testing** — Follow the [bring-up checklist](TESTING.md). Share the board revision, instruments and measurements in an [issue](https://github.com/DIYIPCB/NoModem-S3-Pro-by-DIYIPCB/issues). Remove card identifiers, credentials and location data.

[Contributing](CONTRIBUTING.md) · [Hardware license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Project article](https://esp32s.com/blog/nomodem-esp32-s3-lte-diyipcb-nano-sim/) · [Assembled engineering sample](https://www.diyipcb.com/product/nomodem-s3-pro-rev-b/)
