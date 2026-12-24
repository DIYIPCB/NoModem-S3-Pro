# Rev D fabrication request · pending manufacturer confirmation

Use the [DIYIPCB four-layer order option](https://www.diyipcb.com/product/pcb-pcba-order-online/) **DIYI-04L-1.6-7628**. The nominal finished thickness is 1.60 mm. ENIG is the proposed finish for these samples. The option identifies a target stack, not a signed fabrication order.

| Layer | Function or material | µm |
|---|---|---:|
| L1 | F.Cu, signals and ground fill | 35 |
| PP | 7628 RC49% | 210.4 |
| L2 | In1.Cu, GND | 15.2 |
| Core | FR-4 | 1065 |
| L3 | In2.Cu, 3V2 with a local GND area under the J2 D+ crossover | 15.2 |
| PP | 7628 RC49% | 210.4 |
| L4 | B.Cu, signals and ground fill | 35 |

The seven rows total **1.5858 mm** before masks and finish. The ordering page calls the inner foil 0.5 oz and gives 0.0152 mm explicitly. The numerical thickness is used in KiCad and the [Gerber job](fabrication/NoModem-S3-Pro-job.gbrjob). The 10 µm mask model, dielectric constant and loss tangent in KiCad are design defaults. Confirm finished copper, actual press thickness, material data, solder mask and thickness tolerance with CAM.

## Before fabrication

- Confirm 48 × 44 mm, R2 corners, ENIG, tented ordinary vias and separate PTH/NPTH files. Check the 0.20 mm module ground holes for solder wicking, and verify 0.25 mm via drills with 0.50 mm lands.
- Ask CAM to review the **90 Ω differential target** on both USB paths. Selected parallel runs use 0.28 mm traces with a 0.16 mm edge gap. Escapes, connector bridges and the J2 crossover have different geometry. The design has no verified impedance result. Return any proposed geometry or stack change for review before fabrication.
- Confirm the four no-paste positions R22, R23, R24 and C15. Check both USB shell anchors, the Nano-SIM orientation, cathode bands and the two 2.7 mm mounting holes on the assembly preview.
- Record the approved Git commit, Gerber archive checksum, fab quote and assembly lot together. Never mix Rev C and Rev D CAM files.

## Independent metadata comparison

The [PR #4 checker](https://github.com/DIYIPCB/NoModem-S3-Pro/pull/4) was run separately with explicit parameters. See [output](checks/Fab.txt). Use the checker from that PR with the following arguments from this directory.

```sh
python /path/to/check_fab.py fabrication/NoModem-S3-Pro-job.gbrjob --revision D --finish ENIG --copper 35 15.2 15.2 35 --dielectric 210.4 1065 210.4
```

The comparison checks job metadata only. Factory capability, PCB impedance and hardware behavior require separate checks.

## 给工程部的备注

四层 FR-4，DIYI-04L-1.6-7628，公称 1.6 mm，拟沉金。请书面确认压合后介厚、内外层成品铜厚、板厚公差、实际材料参数、过孔盖油和模组焊盘小孔防漏锡工艺。两路 USB 按 90 Ω 差分目标复核，阻抗服务及费用另行确认。如需调整走线、阻焊或叠层，请先返回工程稿核对。首件四处不装且不开钢网。此文件用于评审和询价。
