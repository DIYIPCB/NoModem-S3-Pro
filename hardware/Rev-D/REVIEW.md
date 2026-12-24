# NoModem-S3 Pro · Rev D engineering review

**Status** — CAD review candidate. No physical board measurements, assembly release or production approval. [Rev C baseline at 55d6d50](https://github.com/DIYIPCB/NoModem-S3-Pro/tree/55d6d50587bd3417f5142377cae6a2fd1d6d2627/hardware/Rev-C) · [Schematic](Schematic.pdf) · [Board](NoModem-S3-Pro.kicad_pcb) · [Stack-up](FAB.md) · [Sourcing](SOURCING.md)

![Rev D KiCad render](Perspective.png)

## Silkscreen follow-up

[Hank (@HankGrimm)](https://github.com/HankGrimm) reviewed the pin map and the original Rev D legend. The updated legend separates SIM_EN from MCU_EN, identifies TP1–TP14 and distinguishes connector power from VIN. Read the [probe guide](PROBING.md) and check the [rear print](Rear-1to1.pdf) at 100%. Physical readability and electrical tests remain pending.

## Review priorities

| Report | Rev D change | What remains open |
|---|---|---|
| [#1 · Backfeed](https://github.com/DIYIPCB/NoModem-S3-Pro/issues/1) | TP13/V1 and TP14/V2 probe raw USB power before D1/D2. The CH343P senses VBUS2 at U3.9, upstream of D2. R22/R23 are optional discharge positions. | The protection and diode topology still permits leakage paths. Measure both ports before choosing any discharge or isolation change. |
| [#2 · Power](https://github.com/DIYIPCB/NoModem-S3-Pro/issues/2) | R11/R12 stay at 130 kΩ / 30 kΩ, 0.1%, nominal 3.20 V. Paired vias at U1.2, U4.2 and C8.2. Optional R24 and C15 form a series RC branch from VIN to ground. | Measure insertion peak directly across C8, rail minimum at U1/U2, droop, handover and temperature. Keep the RC branch unpopulated until measured. |
| [#3 · UART and USB](https://github.com/DIYIPCB/NoModem-S3-Pro/issues/3) | U1.37 to R5.1 now measures 1.80 mm on F.Cu with zero vias, down from 45.21 mm and two vias. R4 and R5 stay at 470 Ω. U6.5 to C14.1 runs 4.24 mm on F.Cu. | J2 D+ still uses two vias and a 2.04 mm bottom segment. A local L3 GND area and return vias were added. Inspect the return path and both connector orientations. |
| [PR #4](https://github.com/DIYIPCB/NoModem-S3-Pro/pull/4) | The job identifies D, ENIG and the requested layer thicknesses. | Obtain written CAM confirmation. |
| [PR #5](https://github.com/DIYIPCB/NoModem-S3-Pro/pull/5) | [Rev D worksheet](BRINGUP.csv) includes a J1-only cold start and four J2 unplug states. | Run the tests on physical Rev D boards. |

The trace lengths are routed centerline lengths and exclude via barrels. D+ and D− measurements on a USB-C footprint include both orientation bridges. No timing or impedance claim follows from these lengths. Automatic download and TP10–12 manual recovery are retained. GPIO3 remains open. No optional BOOT/RESET switches or dedicated DTR/RTS pads were added.

## First-board procedure

1. Start without a SIM, peripherals or a host PC. Inspect polarity, resistance and shorts. Use a current-limited 5 V source and protected USB fixtures. Confirm safe power behavior before connecting hosts. Use a short ground spring at C8. Check the [TLV62569 limits](https://www.ti.com/lit/ds/symlink/tlv62569.pdf) before any further hot-plug trials. Stop and review a VIN peak outside the 5.5 V recommended input range. The 6 V absolute maximum is not an operating target.
2. Check each port alone and both connection orders. Compare an unpowered cold start with removal after both ports were connected. Record the inactive VBUS and its D+ together. Compare a high-impedance probe with a documented test load. Record time to 0.8 V as a comparison metric only. Never short VBUS to test discharge.
3. With J1 continuously powered, disconnect J2 after setting each **physical** DTR#/RTS# state. Probe TP14, R20.2, R21.2, TP10 and TP12 together. Record EN release, GPIO0 at reset release, ROM messages and any re-enumeration. H/L deliberately pulls EN low before removal. L/H selects GPIO0 low. Equal levels release both controls. A powered CH343P can retain state after the cable is removed.
4. Verify UART flashing, serial open/close, J1 enumeration, and manual recovery using TP12 to TP11, a momentary connection from TP10 to TP11, then release TP12 after ROM entry. Repeat with both cable orientations. Verify simultaneous fit of wide plugs. Remove both supplies before changing cards.
5. Record the build SHA, instruments, temperatures and captures. Redact card identifiers. Keep public results separate from shipping details.

## Checks

[ERC](checks/ERC.txt) and [DRC](checks/DRC.txt) include the configured KiCad checks. The [EMC screen](checks/EMC-screen.csv) lists 20 warnings and 25 informational findings. Review GPIO return paths, external SIM clocks and USB transitions before release. [Net list](checks/Nets.csv) · [Assembly locator](Assembly.html) · [Actual-size fit print](Footprint-1to1.pdf)

Thanks to [Denys](https://github.com/disclaimer8) for the Rev C file review and proposed measurements. Rev D awaits independent review.
