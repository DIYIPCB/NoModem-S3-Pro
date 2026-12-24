# Rev D · Probe guide

[Front](Board.png) · [Rear](Rear.png) · [Actual-size rear print](Rear-1to1.pdf) · [Schematic](Schematic.pdf) · [中文](README.md)

**Unplug both USB cables and remove other power before changing the SIM.** Either port can power the board. Keep external power off the headers and test points, including 3V2 and VIN.

## Orient the board

Face the components toward you with both USB-C sockets at the bottom. J1 (native USB) is on your left. J2 (UART auto flash) is on your right. Read each test-pad row left to right in this orientation. The rear reference table uses this front-view order. The two outer header columns on the rear follow their physical positions as seen from the back.

| Front row | Left to right |
|---|---|
| SIM controls | TP1 SIM_EN · TP2 SEL · TP3 DATA · TP4 RST · TP5 CLK |
| Power | TP6 VSIM · TP7 GND · TP8 3V2 · TP9 VIN |
| Recovery | TP10 EN (MCU_EN) · TP11 GND · TP12 BOOT (GPIO0) |

The extra pads are V1 (TP13, J1 VBUS before D1) and V2 (TP14, J2 VBUS before D2). TP9 is VIN after the two diodes. TP8 is the nominal 3.20 V regulated rail. The number 38 beside the header refers to the same GPIO38 that drives LED3 through R19.

## Probe the SIM interface

- TP1–TP5 are on the ESP32-S3 side of the level translator and use 3.20 V logic. DATA is SIM_IO. The corresponding GPIOs are 9, 10, 11, 12 and 13. CD on GPIO14 is active low.
- Change SEL only when SIM_EN is low and VSIM is off. Low selects 1.8 V and high selects 2.95 V. Check the test card's supported voltage before enabling it.
- Use TP6 relative to TP7 to measure card power. LED2 may stay dark at 1.8 V.

## Enter the ROM downloader

Hold TP12 to TP11. Briefly connect TP10 to TP11, then release TP10 while keeping TP12 grounded. Release TP12 after the ROM downloader starts. To restart normally, leave TP12 free and pulse TP10 to TP11. TP1 controls SIM power enable and is independent of MCU reset.

Print the rear PDF at 100% and check that the outline measures 48 × 44 mm. For the final print check, inspect a physical board under ordinary bench lighting.

Thanks to [Hank (@HankGrimm)](https://github.com/HankGrimm) for reviewing the Rev D pin map and identifying ambiguities in the probing instructions.
