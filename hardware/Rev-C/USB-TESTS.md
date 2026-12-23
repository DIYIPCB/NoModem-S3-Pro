# Rev C USB and power bring-up / 双 USB 与供电验证

**Pending / 待实测.** Use this worksheet for each assembled board. Record the board revision and commit, firmware, source and current limit, cables, host and driver, terminal version and instrument settings. Remove device identifiers and location data before sharing.

## First power and insertion / 首次上电

1. With both cables removed and no peripherals, check resistance to ground on each VBUS, VIN and 3V2. Confirm D1/D2 polarity. Their cathodes share VIN. Check U4 orientation.
2. Start from one current-limited 5 V input. Leave the recovery pads open. Check TP9 (VIN) and TP8 (3V2) relative to TP7. Stop for unexpected heating or sustained current limiting. A limit below startup demand can itself cause resets.
3. Scope connector VBUS, input current, VIN at C8 and 3V2 at U1.2 with short probe grounds. Capture insertion and cold boot separately on both ports. Record peak and duration, minimum 3V2 after startup and whether the source limited current. Check the source budget before and after enumeration.
4. U4 targets 3.20 V. [TLV62569 §§6–7](https://www.ti.com/lit/ds/symlink/tlv62569.pdf) lists 5.5 V as the recommended VIN ceiling and 6 V as absolute maximum. Investigate excursions above the operating range. The [module](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) requires 3.0–3.6 V during operation.

## Cable order / 插拔顺序

J1 is native USB. J2 is the CH343P bridge. Both share ground. Use compatible grounded supplies and a USB breakout that preserves CC and data. Check both plug orientations, C-to-C and A-to-C, and record the plug widths when testing both cables.

| Sequence | Capture | Result |
| --- | --- | --- |
| Cold J1 only | Native enumeration in the selected USB mode, idle VBUS2 at C14 | Pending |
| Cold J2 only | Bridge enumeration, idle VBUS1 at C13 during ROM and application startup | Pending |
| J1 first, then J2 | Both interfaces, current from each port, TP8 minimum | Pending |
| J2 first, then J1 | Same checks with connector order reversed | Pending |
| Remove J1 while J2 stays connected | C13, J1 D+, time to ≤0.8 V, UART continuity, J1 reattach | Pending |
| Remove J2 while J1 stays connected | C14, J2 D+, time to ≤0.8 V, EN, native continuity, J2 reattach | Pending |

Measure the idle connector first with a high-impedance probe and again with a documented resistive load. Record the fitted D1/D2 manufacturer and full part number, board temperature, probe impedance, load and voltage. If voltage persists, compare cold and warm behavior. Check for D1/D2 leakage and current through the upper steering diodes of U5/U6. A high voltage on an unloaded connector alone does not establish how much current it can source.

## Reset and recovery / 自动复位与手动恢复

Capture **U3.12 DTR#, U3.13 RTS#, TP10 EN and TP12 GPIO0** against TP11. Use a separate capture for 3V2 if needed. The [truth table](README.md) describes settled levels. When DTR# is high and RTS# low, Q1 pulls EN down. Releasing EN with GPIO0 and GPIO46 low selects joint download mode. R6/C12 give a nominal 10 ms time constant. Check EN low for at least 50 µs and strap hold for at least 3 ms after EN rises. See [module §4](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf).

### J1 power with J2 absent or removed / 仅 J1 供电与拔出 J2

U3 stays powered from 3V2 even with J2 unplugged. Capture VBUS2 at C14 along with the reset signals, repeating with the same trigger if needed. The pairs below give physical DTR#/RTS# levels in that order. Verify them on the pins before unplugging J2 with the port still open.

| Start condition | Check after startup or removal | Result |
| --- | --- | --- |
| Cold J1 only, J2 absent throughout | EN rises, GPIO0 is high at sampling and the application boots | Pending |
| Both ports, H/H, remove J2 | Check for any EN pulse or interruption on J1 | Pending |
| Both ports, L/L, remove J2 | Check whether the lines release together and whether EN pulses | Pending |
| Both ports, H/L, remove J2 | Q1 initially holds EN low. Check that EN recovers and record GPIO0 at EN rise and the boot mode | Pending |
| Both ports, L/H, remove J2 | Q2 initially holds GPIO0 low. Check that GPIO0 recovers and capture any EN pulse | Pending |

If EN or GPIO0 stays low, record whether VBUS2 has already fallen and which output is still active. Reconnect J2 and verify that the bridge enumerates and the host can control both lines again. Record trials and failures for each sequence.

### Programming and terminal / 烧录与串口

- After cold power-up, use host line controls to verify that U3.12 follows DTR requests. [WCH CH343DS1 §5.3](https://cdn-learn.adafruit.com/assets/assets/000/134/549/original/CH343DS1.PDF?1737477957=) describes a 3–8 kΩ pull-down at reset to select TNOW. Rev C has R20 (10 kΩ) feeding Q1's base. Capture startup levels before attributing a failure to TNOW.
- On a sample approved for programming, check the normal J2 automatic download sequence and return to flash boot. Record successful attempts and total cycles.
- With known UART logging firmware, open, close and reopen J2 at 115200 8N1 with flow control off. Send no data. Compare DTR and RTS both asserted with both deasserted, requested **before** open. In pySerial, True requests an active low output. [Drivers can briefly change the lines on open](https://pyserial.readthedocs.io/en/latest/pyserial_api.html). Check the scope during close as well.
- Record requested states, actual pin transitions, shortest EN pulse, fresh ROM banner, reset reason, USB removal and re-enumeration separately. Buffer flushing can hide a banner. A POWERON banner alone cannot distinguish EN reset from supply loss.
- For manual recovery, power up first. Hold TP12 to TP11, briefly short TP10 to TP11, release TP10 and keep TP12 grounded until ROM download mode is established. Release TP12. Pulse TP10 to ground again with TP12 free for normal boot. SW3 is USER on GPIO21.

| Terminal setting | Trials | Fresh ROM banners | USB disconnects | EN low time | Normal boot / downloader |
| --- | --- | --- | --- | --- | --- |
| DTR=True, RTS=True | — | — | — | — | — |
| DTR=False, RTS=False | — | — | — | — | — |

[Return to the board test log](../../TESTING.md)
