# Rev C / 实物验证记录

Only design checks have run. Record the build revision, instrument settings, supply limit and firmware revision with every measurement. 以下实测项均未完成。先空板检查，断电插拔卡。

For the first assembled board, use the [Rev C dual USB, power and reset worksheet / 双 USB 与供电验证](hardware/Rev-C/USB-TESTS.md). Record the order of cable insertion and removal.

| Check / 项目 | Status | Evidence or next measurement |
|---|---|---|
| ERC / DRC + schematic parity | Pass | [ERC](hardware/Rev-C/checks/ERC.txt) · [DRC](hardware/Rev-C/checks/DRC.txt) |
| Mechanical / 卡座与插拔 | Pending | Card orientation, travel, access and USB shell clearance |
| Power / 电源 | Pending | Check for shorts, use current-limited 5 V with no card, log VIN and 3V2 |
| USB / 串口 | Pending | Check J1 alone. On J2, test cold start, repeated automatic flashing and reboot. Scope TP10 and TP12. Test manual recovery with TP11 as ground. Check USER on GPIO21. |
| Card supply / 卡电源 | Pending | Verify SIM_EN low and VSIM off at reset. Change SEL only while disabled. Confirm voltage before using an authorized test card. |
| Card software / 驱动 | Pending | Requires a separate implementation. Do not publish card identifiers. |
| Signal integrity / 信号 | Pending | Scope CARD_CLK at its return transition. Review GPIO1 and GPIO2 before high-speed use. |
| RF / 射频 | Pending | Receive-only evaluation in a controlled lab. No over-the-air transmission. |

Report unexpected behavior with power removed if the board overheats. Never post IMSI, ICCID, SIM keys, personal information or network captures.
