# NoModem-S3 Pro

**Rev C** · Designed by **[DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/)** with **OpenAI Codex** · [Chinese](README_CN.md)

An open-source ESP32-S3 hardware platform for software-defined LTE research, featuring a physical Nano-SIM interface.

**[Rev C design files](hardware/Rev-C)** · [Schematic](hardware/Rev-C/Schematic.pdf) · [BOM](hardware/Rev-C/BOM.csv) · [Fabrication files](hardware/Rev-C/fabrication)

<a href="preview.png"><img align="right" width="42%" src="preview.png" alt="KiCad rendering of Rev C with the Nano-SIM socket at the top, three recovery pads and two USB-C ports"></a>

- **ESP32-S3-WROOM-1U** with 16 MB flash and 8 MB PSRAM
- **Physical Nano-SIM interface** with a push-pull socket and card detection
- **Software-defined radio** research inspired by [NoModem](https://github.com/jonathanmuller/NoModem)
- **Two USB-C ports** for native USB and automatic flashing over UART0
- **Open-source KiCad hardware** with schematics, BOM and Gerbers
- **48 × 44 mm** four-layer PCB with 12 test pads

*Rev C KiCad render. Physical testing is pending.*

<br clear="both">

## What changed in Rev C?

With the connectors facing you, use the right **UART** port for flashing and serial logs. The CH343P drives EN and GPIO0 through two transistors. With a compatible driver and the default esptool reset sequence, you can flash without holding a button. The left **USB** port connects directly to the ESP32-S3.

Rev C replaces the BOOT and RESET buttons with three **RECOVERY** pads. The only pushbutton is USER on GPIO21. The new front silkscreen labels both ports, and the back groups the GPIO assignments by function. The automatic reset sequence still needs a bench test.

To enter the ROM downloader manually, hold **IO0** to **GND**, briefly connect **EN** to **GND**, release EN, then release IO0. Use the three recovery pads together. TP1 controls the SIM interface.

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

**Verified so far** — The [ERC](hardware/Rev-C/checks/ERC.txt) and [DRC](hardware/Rev-C/checks/DRC.txt) reports cover the design files. No physical SIM driver is included. Card communication, LTE scanning and network connectivity on Rev C remain unverified. See the [test log](TESTING.md) for the evidence behind each milestone.

## AI-assisted hardware design

DIYIPCB set the requirements for Rev C and used OpenAI Codex to develop the schematic, select components, place footprints and route the four-layer PCB. Codex also helped run KiCad checks, prepare the manufacturing files and write the documentation.

One design choice you can review today is the Nano-SIM socket placement. Print the [board outline](hardware/Rev-C/Footprint-1to1.pdf) at actual size and check the space needed to insert and remove a card. An annotated drawing showing a clearance problem would help us revise the layout before the next build.

DIYIPCB is responsible for engineering decisions, manufacturing and physical validation. The [test log](TESTING.md) distinguishes completed design checks from pending bench measurements.

## Start with the Rev C design

[KiCad 10 project](hardware/Rev-C/NoModem-S3-Pro.kicad_pro) · [Schematic PDF](hardware/Rev-C/Schematic.pdf) · [BOM](hardware/Rev-C/BOM.csv) · [Placement CSV](hardware/Rev-C/Placement.csv) · [Gerbers and drills](hardware/Rev-C/fabrication)

Use files from one revision for each build. Download the [complete repository](https://github.com/DIYIPCB/NoModem-S3-Pro/archive/refs/heads/main.zip) and keep the local libraries beside the KiCad project. Install the standard KiCad libraries for external models. Open `hardware/Rev-C/Assembly.html` locally to find components and nets. Review the [sourcing notes](hardware/Rev-C/SOURCING.md), component orientation and stack-up before fabrication.

<p align="center">
  <a href="hardware/Rev-C/Board.png"><img width="46%" src="hardware/Rev-C/Board.png" alt="Rev C front CAD view with connectors and test points"></a>
  <a href="hardware/Rev-C/Rear.png"><img width="46%" src="hardware/Rev-C/Rear.png" alt="Rev C back CAD view with DIYIPCB logo and printed pin map"></a>
</p>

*Front and back CAD renders. Open either image for the full-size view.*

| Block | Connections |
| --- | --- |
| ESP32-S3-WROOM-1U-N16R8 | External antenna connector on the module. No dedicated LTE RF front end. |
| J1 and J2 | Native USB on GPIO19/20. CH343P bridges UART0 on GPIO43/44. DTR and RTS control automatic boot and reset. |
| J3 Nano-SIM | GCT SIM8055 and TXS4555, selectable 1.8 V or 2.95 V. EN 9, SEL 10, I/O 11, RST 12, CLK 13, CD 14. |
| Test points and headers | TP1–5 expose host control signals. TP6–9 expose VSIM, GND, 3V2 and VIN. TP10–12 expose EN, GND and GPIO0 for recovery. Two 10-pin headers use 3.2 V logic. |

## How this relates to NoModem

[The original NoModem project](https://github.com/jonathanmuller/NoModem) includes a receive-only cell scanner and uses a SoftSIM profile for its lab data experiments. DIYIPCB designed Rev C independently to make a physical card interface accessible for measurement. The [upstream SIM discussion](https://github.com/jonathanmuller/NoModem/issues/16) explains the software gap. The existing SoftSIM build cannot operate J3 on its own.

Power off before changing cards. Use only authorized test cards. Keep transmitting experiments in authorized, isolated labs.

## Help validate Rev C

A useful report can be as short as three lines. What did you test? What did you expect? What happened instead? Failed tests are welcome.

- **Mechanical fit** — Check the clearance around J1 and J2 with both USB cables plugged in. Include the plug dimensions in your report.
- **Layout review** — Inspect the GPIO1 and GPIO2 return paths and the SIM clock routing in the [EMC screening report](hardware/Rev-C/checks/EMC-screen.csv).
- **Bench testing** — Follow the [bring-up checklist](TESTING.md). Share the board revision, instruments and measurements in an [issue](https://github.com/DIYIPCB/NoModem-S3-Pro/issues). Remove card identifiers, credentials and location data.

## Credits & acknowledgments

| Role | Credit |
| --- | --- |
| Original [NoModem](https://github.com/jonathanmuller/NoModem) project | [Jonathan Muller](https://github.com/jonathanmuller) and [upstream contributors](https://github.com/jonathanmuller/NoModem/graphs/contributors) |
| Rev C hardware design and manufacturing | [DIYIPCB](https://www.diyipcb.com/projects/nomodem-s3-pro/) |
| AI assistance with PCB design and documentation | OpenAI Codex |
| Physical validation | Pending. DIYIPCB welcomes independent reviewers and bench testers. |

DIYIPCB runs this hardware project independently.

[Contributing](CONTRIBUTING.md) · [Hardware license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Project article](https://esp32s.com/blog/nomodem-esp32-s3-lte-diyipcb-nano-sim/)
