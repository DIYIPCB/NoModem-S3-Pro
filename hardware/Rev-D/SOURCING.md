# Rev D · Assembly and sourcing

| References | Manufacturer | Ordering code | LCSC | Footprint | Qty |
|---|---|---|---|---|---|
| D1, D2 | GOODWORK | B5819W | [C2943878](https://www.lcsc.com/product-detail/Schottky-Diodes_GOODWORK-B5819W_C2943878.html) | SOD-123 | 2 |

Use this exact part for the review build, subject to purchasing confirmation. [LCSC datasheet link](https://www.lcsc.com/datasheet/C2943878.pdf) · [JLCPCB listing](https://jlcpcb.com/partdetail/Goodwork-B5819W/C2943878). The catalog specifies 40 V, 1 A, 580 mV at 1 A and a reverse leakage entry of 50 µA. The leakage entry alone cannot predict discharge at the actual reverse bias and temperature. Check the manufacturer data, drawing, reel label and marking before ordering. Record lot and any proposed substitution before assembly.

**Polarity** — pin 1, the banded cathode of each diode, goes to VIN. Pin 2 goes to VBUS1 for D1 and VBUS2 for D2. Confirm polarity on the assembly preview. Do not substitute a different B5819W by value alone. The unpowered port may also receive current through USB protection.

D1/D2 暂定 GOODWORK B5819W，立创编号 C2943878。已核对商城条目，尚未确认采购批次及原厂漏电曲线。需复核尺寸、极性、温升、实测压降及拔线后的残压。D1、D2 条纹端均接 VIN。不能把目录漏电值当作本板的实测漏电。

## Assembly exclusions

Leave R22, R23, R24 and C15 open. These four footprints have no paste apertures. TP1–14 and H1–2 require no parts. J4 and J5 are through-hole headers. Q1 and Q2 use [MMBT3904LT1G](https://www.onsemi.com/pdf/datasheet/mmbt3904lt1-d.pdf) with B/E/C on pins 1/2/3. R11 and R12 remain 130 kΩ and 30 kΩ, both 0.1%.

## Capacitor history carried forward from Rev C




These are proposed procurement changes only. Values, footprints, nets and copper are unchanged. Check vendor drawings, voltage derating, effective capacitance under DC bias, height and stock before placing a production order. Bench validation is pending.

下列原料号在 DigiKey 标为停产，已在原理图、PCB 属性和 BOM 中同步更新候选料号。容量、封装、走线与连接未变。投产前核对直流偏压下有效容量、器件高度、温度特性、供货和首件波形。

| References | Original | Candidate | Specification |
|---|---|---|---|
| C1 C4 C5 C6 C7 C11 C13 C14 | [GRM188R71C104KA01D](https://www.digikey.com/en/products/detail/murata-electronics/GRM188R71C104KA01D/587060) | [CC0603KRX7R7BB104](https://www.digikey.com/en/products/detail/yageo/CC0603KRX7R7BB104/302822) | 100 nF, 0603, 16 V X7R |
| C3 | [GRM188R61A225KE34D](https://www.digikey.com/en/products/detail/murata-electronics/GRM188R61A225KE34D/587056) | [CC0603KRX5R6BB225](https://www.digikey.com/en/products/detail/yageo/CC0603KRX5R6BB225/2833616) | 2.2 µF, 0603, 10 V X5R |
| C8 | [GRM21BR71A475KA73L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR71A475KA73L/2546948) | [GRM21BR71A475KE51L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR71A475KE51L/13693331) | 4.7 µF, 0805, 10 V X7R |
| C9 C10 | [GRM21BR61A106KE19L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61A106KE19L/586719) | [GRM21BR61C106KE15L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61C106KE15L/965900) | 10 µF, 0805, 16 V X5R |

J3 uses GCT SIM8055-6-1-14-00-A without locating pegs. Keep the exact socket and verify the insertion direction against the [GCT drawing](https://gct.co/files/drawings/sim8055.pdf). Review the two header locations and USB shell anchors separately from the 56 SMT placements.
