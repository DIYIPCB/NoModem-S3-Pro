# Rev D file checks

| Check | File result |
|---|---|
| KiCad 10.0.5 schematic | 0 ERC errors and 0 warnings |
| Refilled board with schematic parity | 0 DRC violations, 0 unconnected pads, 0 footprint errors |
| KiCad CAM job compared to requested values | D, ENIG, 35 / 15.2 / 15.2 / 35 µm, dielectric 210.4 / 1065 / 210.4 µm |
| Layout | 48 × 44 mm, 78 footprints, 58 connected nets, minimum routed width 0.17 mm |
| BOM and placement | 30 BOM lines, 58 fitted parts including two through-hole headers, 56 top SMT positions |
| DNP | R22, R23, R24 and C15 excluded from placement and purchasing. Their local footprints omit F.Paste. |
| CAM | Four copper layers, two masks, two legends, top paste, outline, job, separate PTH and NPTH |
| EMC geometry screen | 20 warnings, 25 informational items, no laboratory testing |

The KiCad reports enumerate excluded check categories. File checks do not establish electrical, thermal, RF, USB or assembly performance. Record physical measurements in the [worksheet](../BRINGUP.csv).
