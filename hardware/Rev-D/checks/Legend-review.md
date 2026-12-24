# Rev D silkscreen follow-up

Compared against [3b0dc9f](https://github.com/DIYIPCB/NoModem-S3-Pro/tree/3b0dc9ffb83aebeca1512060c1ecd827329c8ab7/hardware/Rev-D).

- The PCB changes are confined to silkscreen text and graphics. The outer rear GPIO labels use vector strokes with a barred I. The recovery label uses a slashed zero in GPIO0.
- The schematic, BOM, placement data and connection list match the reference files byte for byte. All PCB objects outside the two legends compare equal.
- After excluding creation timestamps, the four copper files, two masks, paste, board outline, PTH and NPTH drill files and job metadata match. The top and bottom legend artwork changed.
- [ERC](ERC.txt) and [refilled DRC with schematic parity](DRC.txt) report zero violations. The fab job was checked again for Rev D, ENIG and the proposed layer thicknesses.
- Both legends were checked against the ordinary 0.25 mm via drill locations and the module's 0.20 mm holes. The new board text avoids those nominal holes. Some front component outlines still cross tented vias. This check does not account for drill registration, ink spread or solder mask tolerances.
- The prior EMC geometry screen is retained since the copper and components are unchanged. Print [the back](../Rear-1to1.pdf) and [the front](../Footprint-1to1.pdf) at 100% and check a manufactured sample for readability.

The fabrication candidate remains under review. No hardware test result is implied by this artwork change.
