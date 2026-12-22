# NoModem-S3 Pro

**Rev B** · Designed by **[DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/)** with **OpenAI Codex** · [Chinese](README_CN.md)

An open-source ESP32-S3 hardware platform for software-defined LTE research, featuring a physical Nano-SIM interface.

**[Apply for a free Rev B board →](https://www.diyipcb.com/open-hardware-program/#draft)** · [Check your application](https://www.diyipcb.com/open-hardware-program/#status) · [Buy an assembled board for US$19.99](https://www.diyipcb.com/product/nomodem-s3-pro-rev-b/)

<a href="preview.png"><img align="right" width="42%" src="preview.png" alt="KiCad rendering of Rev B with the Nano-SIM socket at the top, nine test pads and two USB-C ports"></a>

- **ESP32-S3-WROOM-1U** with 16 MB flash and 8 MB PSRAM
- **Physical Nano-SIM interface** with a push-pull socket and card detection
- **Software-defined radio** research inspired by [NoModem](https://github.com/jonathanmuller/NoModem)
- **Dual USB Type-C** for native USB and UART
- **Open-source KiCad hardware** with schematics, BOM and Gerbers
- **48 × 44 mm** four-layer PCB with nine test points

*Rev B KiCad render. Physical testing is pending.*

<br clear="both">

## Can AI design a working PCB?

We used OpenAI Codex to design Rev B. The design files passed KiCad’s electrical and design rule checks. Now we need measurements from assembled boards. Does each USB port work as intended? Can you reach the Nano-SIM socket once the board is mounted?

The [DIYIPCB Open Hardware Program](https://www.diyipcb.com/open-hardware-program/) is offering **50 free boards**. We’ve set aside **40 for public applicants** and **10 for upstream contributors**. Apply by **5 January 2027 at 02:19 UTC** and confirm your email. Describe one test, your method and what you would share. No purchase or public review is required.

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

## AI-assisted hardware design

DIYIPCB set the requirements for Rev B and used OpenAI Codex to develop the schematic, select components, place footprints and route the four-layer PCB. Codex also helped run KiCad checks, prepare the manufacturing files and write the documentation.

One design choice you can review today is the Nano-SIM socket placement. Print the [board outline](hardware/Rev-B/Footprint-1to1.pdf) at actual size and check the space needed to insert and remove a card. An annotated drawing showing a clearance problem would help us revise the layout before the next build.

DIYIPCB is responsible for engineering decisions, manufacturing and physical validation. The [test log](TESTING.md) distinguishes completed design checks from pending bench measurements.

## Start with the design

[KiCad 10 project](hardware/Rev-B/NoModem-S3-Pro.kicad_pro) · [Schematic PDF](hardware/Rev-B/Schematic.pdf) · [BOM](hardware/Rev-B/BOM.csv) · [Placement CSV](hardware/Rev-B/Placement.csv) · [Gerbers and drills](hardware/Rev-B/fabrication)

Download the [complete repository](https://github.com/DIYIPCB/NoModem-S3-Pro/archive/refs/heads/main.zip) and keep the local libraries beside the KiCad project. Install the standard KiCad libraries for external models. Open `hardware/Rev-B/Assembly.html` locally to find components and nets. Review the [sourcing notes](hardware/Rev-B/SOURCING.md), component orientation and stack-up before fabrication.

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

A useful report can be as short as three lines. What did you test? What did you expect? What happened instead? Failed tests are welcome, and program participants can send their findings privately.

- **Mechanical fit** — Check the clearance around J1 and J2 with both USB cables plugged in. Include the plug dimensions in your report.
- **Layout review** — Inspect the GPIO2 return path and the ground via near CARD_CLK in the [EMC screening report](hardware/Rev-B/checks/EMC-screen.csv).
- **Bench testing** — Follow the [bring-up checklist](TESTING.md). Share the board revision, instruments and measurements in an [issue](https://github.com/DIYIPCB/NoModem-S3-Pro/issues). Remove card identifiers, credentials and location data.

## Credits & acknowledgments

| Role | Credit |
| --- | --- |
| Original [NoModem](https://github.com/jonathanmuller/NoModem) project | [Jonathan Muller](https://github.com/jonathanmuller) and [upstream contributors](https://github.com/jonathanmuller/NoModem/graphs/contributors) |
| Rev B hardware design and manufacturing | [DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/) |
| AI assistance with PCB design and documentation | OpenAI Codex |
| Physical validation | Pending. DIYIPCB welcomes independent reviewers and bench testers. |

DIYIPCB runs this hardware project and the free board program independently.

[Contributing](CONTRIBUTING.md) · [Hardware license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Project article](https://esp32s.com/blog/nomodem-esp32-s3-lte-diyipcb-nano-sim/) · [Assembled engineering sample](https://www.diyipcb.com/product/nomodem-s3-pro-rev-b/)
