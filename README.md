# NoModem-S3 Pro — by DIYIPCB

[中文](README_CN.md) · [Project & downloads](https://www.diyipcb.com/projects/nomodem-s3-pro/) · [Assembled sample](https://www.diyipcb.com/product/nomodem-s3-pro-rev-b/) · [Schematic](hardware/Rev-B/Schematic.pdf) · [BOM](hardware/Rev-B/BOM.csv)

**Rev B · Engineering preview · No physical tests yet.** This 48 × 44 mm, four-layer ESP32-S3 board places a push-pull Nano-SIM socket and two USB-C ports on one carrier. The board exposes signals for measuring a physical card interface. No ISO 7816 driver, tested cellular connection or preconfigured modem is provided.

![Angled KiCad rendering of Rev B](preview.png)

## What you can inspect

| Block | Connections |
| --- | --- |
| ESP32-S3-WROOM-1U-N16R8 | External antenna connector on the module. No dedicated LTE RF front end. |
| J1 native USB / J2 UART | GPIO19/20 on the left and CH343P on UART0 (43/44) on the right. Manual BOOT and reset. |
| J3 Nano-SIM | GCT SIM8055 with card detect. TXS4555, selectable 1.8 / 2.95 V. EN 9, SEL 10, I/O 11, RST 12, CLK 13, CD 14. |
| Probing | TP1–5 expose host control signals. TP6–9 expose VSIM, GND, 3V2 and VIN. Two 10-pin headers use 3.2 V logic. |

## Open the design

1. Open [the KiCad 10 project](hardware/Rev-B/NoModem-S3-Pro.kicad_pro) with the local libraries beside it. Install standard KiCad libraries for external models.
2. Download the project and open hardware/Rev-B/Assembly.html locally. Print [the outline](hardware/Rev-B/Footprint-1to1.pdf) at 100% to check socket clearance.
3. Review [sourcing changes](hardware/Rev-B/SOURCING.md), [placements](hardware/Rev-B/Placement.csv) and [CAM files](hardware/Rev-B/fabrication). Check polarity, board stack-up and assembly orientation before fabrication.
4. Read the [bring-up checklist](TESTING.md). ERC and DRC reports are in [checks](hardware/Rev-B/checks). GPIO2 return coverage and the SIM clock return via still require review.

## Software and limits

This is an independent DIYIPCB hardware project inspired by [NoModem](https://github.com/jonathanmuller/NoModem). The [upstream physical SIM discussion](https://github.com/jonathanmuller/NoModem/issues/16) provides context. A SoftSIM build does not drive this socket automatically. Keep the board powered off when changing cards. Use only authorized test cards and isolated lab setups. No public-network operation is claimed.

[Contributing](CONTRIBUTING.md) · [License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
