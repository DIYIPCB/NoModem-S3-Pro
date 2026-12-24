# NoModem-S3 Pro

**Rev D · Engineering review** · Designed by **[DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/)** with **OpenAI Codex** · [Chinese](README_CN.md)

An open-source ESP32-S3 hardware platform for software-defined LTE research, featuring a physical Nano-SIM interface.

**[Rev D design files](hardware/Rev-D)** · [Schematic](hardware/Rev-D/Schematic.pdf) · [BOM](hardware/Rev-D/BOM.csv) · [Fabrication files](hardware/Rev-D/fabrication)

<a href="hardware/Rev-D/Perspective.png"><img align="right" width="42%" src="hardware/Rev-D/Perspective.png" alt="KiCad rendering of Rev D with the Nano-SIM socket at the top, three recovery pads and two USB-C ports"></a>

- **ESP32-S3-WROOM-1U** with 16 MB flash and 8 MB PSRAM
- **Physical Nano-SIM interface** with a push-pull socket and card detection
- **Software-defined radio** research inspired by [NoModem](https://github.com/jonathanmuller/NoModem)
- **Two USB-C ports** for native USB and automatic flashing over UART0
- **Open-source KiCad hardware** with schematics, BOM and Gerbers
- **48 × 44 mm** four-layer PCB with 14 test pads

*Rev D KiCad render. Physical testing is pending.*

<br clear="both">

> **Rev D is open for review.** [Changes and open questions](hardware/Rev-D/REVIEW.md) · [Stack-up](hardware/Rev-D/FAB.md) · [First-board worksheet](hardware/Rev-D/BRINGUP.csv) · [Previous Rev C](hardware/Rev-C)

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

**Verified so far** — The [ERC](hardware/Rev-D/checks/ERC.txt) and [DRC](hardware/Rev-D/checks/DRC.txt) reports cover the design files. No physical SIM driver is included. Card communication, LTE scanning and network connectivity on Rev D remain unverified. See the [Rev D worksheet](hardware/Rev-D/BRINGUP.csv) and the [project test log](TESTING.md) for the evidence behind each milestone.

## What changed in Rev D?

R5 is now 1.8 mm from the ESP32-S3 UART0 transmitter. V1 and V2 expose each USB input before the diodes. The PCB has four unpopulated positions for discharge and damping experiments. The input transient, reverse feed and reset behavior still need measurements. See [the review notes](hardware/Rev-D/REVIEW.md) before ordering any samples.

## Flashing and recovery

With the connectors facing you, use the right **UART** port for flashing and serial logs. The CH343P drives EN and GPIO0 through two transistors. With a compatible driver and the default esptool reset sequence, you can flash without holding a button. The left **USB** port connects directly to the ESP32-S3.

**Manual recovery** — With the component side facing up and both USB ports at the bottom, the recovery pads read **TP10 EN · TP11 GND · TP12 BOOT** from left to right. Hold TP12 (GPIO0) to TP11, briefly connect TP10 (MCU_EN) to TP11 and release TP10. Release TP12 once the ROM downloader starts. TP1 enables the SIM interface.

**[Probe guide and pin map](hardware/Rev-D/PROBING.md)** · [Rear legend at actual size](hardware/Rev-D/Rear-1to1.pdf)

The rear legend lists the test pads in **front-view order**. TP1–TP5 carry MCU-side 3.20 V logic. For card power use TP6. Disconnect **both** USB cables and any other power before changing cards. Do not feed power into the headers, 3V2 or VIN. GPIO38 on J5 also drives LED3 through R19.

## AI-assisted hardware design

DIYIPCB set the requirements for Rev D and used OpenAI Codex to develop the schematic, select components, place footprints and route the four-layer PCB. Codex also helped run KiCad checks, prepare the manufacturing files and write the documentation.

One design choice you can review today is the Nano-SIM socket placement. Print the [board outline](hardware/Rev-D/Footprint-1to1.pdf) at actual size and check the space needed to insert and remove a card. An annotated drawing showing a clearance problem would help us revise the layout before the next build.

DIYIPCB is responsible for engineering decisions, manufacturing and physical validation. The [test log](TESTING.md) distinguishes completed design checks from pending bench measurements.

## Start with the Rev D design

[KiCad 10 project](hardware/Rev-D/NoModem-S3-Pro.kicad_pro) · [Schematic PDF](hardware/Rev-D/Schematic.pdf) · [BOM](hardware/Rev-D/BOM.csv) · [Placement CSV](hardware/Rev-D/Placement.csv) · [Gerbers and drills](hardware/Rev-D/fabrication)

Use files from one revision for each build. Download the repository at the commit under review and keep the local libraries beside the KiCad project. Install the standard KiCad libraries for external models. Open `hardware/Rev-D/Assembly.html` locally to find components and nets. Review the [sourcing notes](hardware/Rev-D/SOURCING.md), component orientation and stack-up before fabrication.

<p align="center">
  <a href="hardware/Rev-D/Board.png"><img width="46%" src="hardware/Rev-D/Board.png" alt="Rev D front CAD view with connectors and test points"></a>
  <a href="hardware/Rev-D/Rear.png"><img width="46%" src="hardware/Rev-D/Rear.png" alt="Rev D back CAD view with DIYIPCB logo and printed pin map"></a>
</p>

*Front and back CAD renders. Open either image for the full-size view.*

| Block | Connections |
| --- | --- |
| ESP32-S3-WROOM-1U-N16R8 | External antenna connector on the module. No dedicated LTE RF front end. |
| J1 and J2 | Native USB on GPIO19/20. CH343P bridges UART0 on GPIO43/44. DTR and RTS control automatic boot and reset. |
| J3 Nano-SIM | GCT SIM8055 and TXS4555, selectable 1.8 V or 2.95 V. SIM_EN 9, SEL 10, DATA 11, RST 12, CLK 13, CD 14. |
| Test points and headers | TP1–5 expose SIM_EN, SEL, DATA, RST and CLK. TP6–9 expose VSIM, GND, 3V2 and VIN. TP10–12 expose EN, GND and GPIO0 for recovery. TP13 and TP14 expose VBUS1 and VBUS2. Two 10-pin headers use 3.2 V logic. |

## How this relates to NoModem

[The original NoModem project](https://github.com/jonathanmuller/NoModem) includes a receive-only cell scanner and uses a SoftSIM profile for its lab data experiments. DIYIPCB designed Rev D independently to make a physical card interface accessible for measurement. The [upstream SIM discussion](https://github.com/jonathanmuller/NoModem/issues/16) explains the software gap. The existing SoftSIM build cannot operate J3 on its own.

Power off before changing cards. Use only authorized test cards. Keep transmitting experiments in authorized, isolated labs.

## Help validate Rev D

A useful report can be as short as three lines. What did you test? What did you expect? What happened instead? Failed tests are welcome.

- **Mechanical fit** — Check the clearance around J1 and J2 with both USB cables plugged in. Include the plug dimensions in your report.
- **Layout review** — Inspect J2 D+, the GPIO return paths and the SIM clock routing in the [EMC screening report](hardware/Rev-D/checks/EMC-screen.csv).
- **Bench testing** — Use the [Rev D measurement sheet](hardware/Rev-D/BRINGUP.csv). Share the board revision, instruments and measurements in an [issue](https://github.com/DIYIPCB/NoModem-S3-Pro/issues). Remove card identifiers, credentials and location data.

## Credits & Acknowledgments

| Role | Credit |
| --- | --- |
| Original [NoModem](https://github.com/jonathanmuller/NoModem) project | [Jonathan Muller](https://github.com/jonathanmuller) and [upstream contributors](https://github.com/jonathanmuller/NoModem/graphs/contributors) |
| Rev D hardware design | [DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/) |
| AI assistance with PCB design and documentation | OpenAI Codex |
| Rev C design feedback and test proposals | [Denys (@disclaimer8)](https://github.com/disclaimer8) |
| Rev D pin map, rear silkscreen and SIM probing review | [Hank (@HankGrimm)](https://github.com/HankGrimm) |
| Physical validation | Pending. DIYIPCB welcomes independent reviewers and bench testers. |

DIYIPCB runs this hardware project independently.

[Contributing](CONTRIBUTING.md) · [Hardware license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Project article](https://esp32s.com/blog/nomodem-esp32-s3-lte-diyipcb-nano-sim/)
