# Rev C · 采购说明

Rev C 取消 SW1 和 SW2，保留 SW3。新增 Q1、Q2 两只 [onsemi MMBT3904LT1G](https://www.onsemi.com/pdf/datasheet/mmbt3904lt1-d.pdf)，SOT-23 封装，1 脚为基极，2 脚为发射极，3 脚为集电极。替换时检查引脚顺序。新增 R20 和 R21 各 10 kΩ、0603、1%。TP10 至 TP12 为裸焊盘，无需采购。

## 电容选型记录


These are proposed procurement changes only. Values, footprints, nets and copper are unchanged. Check vendor drawings, voltage derating, effective capacitance under DC bias, height and stock before placing a production order. Bench validation is pending.

下列原料号在 DigiKey 标为停产，已在原理图、PCB 属性和 BOM 中同步更新候选料号。容量、封装、走线与连接未变。投产前核对直流偏压下有效容量、器件高度、温度特性、供货和首件波形。

| References | Original | Candidate | Specification |
|---|---|---|---|
| C1 C4 C5 C6 C7 C11 C13 C14 | [GRM188R71C104KA01D](https://www.digikey.com/en/products/detail/murata-electronics/GRM188R71C104KA01D/587060) | [CC0603KRX7R7BB104](https://www.digikey.com/en/products/detail/yageo/CC0603KRX7R7BB104/302822) | 100 nF, 0603, 16 V X7R |
| C3 | [GRM188R61A225KE34D](https://www.digikey.com/en/products/detail/murata-electronics/GRM188R61A225KE34D/587056) | [CC0603KRX5R6BB225](https://www.digikey.com/en/products/detail/yageo/CC0603KRX5R6BB225/2833616) | 2.2 µF, 0603, 10 V X5R |
| C8 | [GRM21BR71A475KA73L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR71A475KA73L/2546948) | [GRM21BR71A475KE51L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR71A475KE51L/13693331) | 4.7 µF, 0805, 10 V X7R |
| C9 C10 | [GRM21BR61A106KE19L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61A106KE19L/586719) | [GRM21BR61C106KE15L](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61C106KE15L/965900) | 10 µF, 0805, 16 V X5R |

J3 uses GCT SIM8055-6-1-14-00-A without locating pegs. Keep the exact socket and verify the insertion direction against the [GCT drawing](https://gct.co/files/drawings/sim8055.pdf). Review the two header locations and USB shell anchors separately from the 56 SMT placements.
