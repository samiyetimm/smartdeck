# Paket B CAD özeti: v0 dondurma adayı (TASLAK)
E. Kaya, 2026-12-07. Kararlar: K-34, K-36, K-37, K-39, K-40, K-42. Kod: `cad/parametreler.py` (PAKET "B"; `SD_PAKET=D` ile rev D üretilir).
**STEP YOK.** build123d-mcp CONNECTION_CLOSED olduğu için numpy katı ağ + ASCII STL (`stl/`) kullanıldı.

## Geometri
| Kalem | Rev D | Paket B |
|---|---|---|
| SD-DK-01 dış dikme | □70×2,0 | **□70×2,5** R5 (iç 65) |
| SD-DK-02 iç dikme | □64,5×2,5 | **□63,4×2,5 ±0,25** R5 |
| SD-DK-03-1 kovan | □70×2,0 L42 | **□70×2,5 L42** (SD-DK-01 stoğu; K-37 şartlı, R-17) |
| SD-XC-01 / -02 / -03 | □50/44/38×2,5, L728/700/677 | □50×2,5 **L731** / □44×2,5 L700 / **□38×3,0** L677 (bacak □38×2,5 kalır) |
| X üst ucu | □38 R19 + burç, pim e_y 57 | **dil t8×b28**, uç R14, Ø10,5. Pimden 85'te boru ucu, uç plakası t8. Dil boruya 30 girer |
| B tepe, kol-1 (D-1) | (35, 708) | **(35, 714, H−30)**: e_x 0, e_y 51. Çatal SD-DK-03-8B 2 × t4, iç 9, 30×46, kovan yüzü + kapak |
| A tepe, kol-2 (D-3) | (90, 92) | **(90, 77, H−30)**: e_x 55, e_y 42. Çatal SD-DK-03-8A 2 × t4, iç 9, y 61–91, kol kulağı #2 + kapak. Kol uç pimi için çentik |
| Alt pimler | A (35, 100, 50) / B (90, 700, 50), e_y 65 | değişmedi |
| Katlı B ekseni | y 210 | **y 224** (aşağıdaki not) |
| Katlı X b2 | eşit bindirme (124) | **30** (orta kademe aşağıda) |
| Yük etiketi | — | `M_ETIKET`: H1000–H1625 750 kg, H1750 250 kg (K-42, geçici) |

**Kol boyları eşit değil.** A e_y 42, B e_y 51 olduğu için kol-1 Δy 614, kol-2 Δy 623. Pim–pim boyu (kol-1 / kol-2):
- H1000: 1106,1 / 1111,1
- H1750: 1779,3 / 1782,4
- katlı: 922,9 / 923,6

Bu yüzden SD-XC-01 ve SD-XC-03'ün delik konumları kol başına farklı: iki varyant, parça çeşidi +2. B'yi 42'ye çekmek geometrik olarak mümkün değil: B'de pim, dikme yüzü 35 + çatal 16 = en az 51. Deniz'in sonucu: A'yı 51 yaparsak A2 α 2,854, RED. Kararı Kerem verecek: varyant etiketi ya da poka-yoke.

**Katlı B y 224 (+14).** A e_y 42 ile kol-2 □50 üst ucu (pimden 220 mm) A dikmesi köşesine yaklaşıyor. R5–R5 boşluğu y 210'da −0,4 mm (girişim), y 224'te +2,4 mm.

## Kütle (modelden, ağ hacmi × 7,85e-6)
| Grup | kg |
|---|---|
| Dikme A + B (dış + L kılıf + manşon) | 7,17 + 7,19 |
| İç borular | 2 × 4,57 |
| Dikme pimleri | 0,70 |
| Başlıklar A + B | 1,85 + 1,86 |
| X kol-1 + kol-2 | 2 × 7,13 |
| Bacaklar | 2 × 6,21 |
| Yatay kol | 2,40 |
| Pençe (TAHMİN) | 2,44 |
| **Ünite** | **59,42** |
| **Set (2 ünite)** | **118,8** |

Rev D'ye göre +2,17 kg. Kerem'in TAHMİN'i 59,8 idi (fark −0,4).

## Katlı zarf (tek ünite, `cakisma_urun.json`)
- Pençe dahil: 232 × 275 × 1117 = **71,3 L**, en uzun **1117 mm**
- Pençe hariç: 232 × 275 × 1063 = 67,8 L
- Rev D: 67,6 L. Artış +3,7 L, nedeni katlı B y 224.

## Çakışma (4 poz)
| Poz | Kontrol | Sonuç |
|---|---|---|
| Açık H1750 | X × dikme/başlık/palet; kol, bacak × tüm gruplar | **0** |
| Açık en alçak H1000 | aynı | **0** |
| Katlı | tek ünite, tüm grup çiftleri (pençe hariç) | **0** |
| Kurulum anı | üst palet +300 mm iniyor ve +0,5 mm oturuyor (H1000, H1750) × bütün parçalar | **0** |

Dosyalar: `cakisma_X.json`, `cakisma_urun.json`. Örnekleme 1500–2500 nokta. Kritik boşluklar analitik olarak hesaplandı:
- Katlı kol-2 □50 ↔ A köşesi: 2,4
- Katlı kol-2 □44 ↔ A köşesi: 4,6
- Katlı kol-1 pim 2 ↔ B yüzü: ≈ 2
- Dil ↔ kol kulağı #2: 2
- □38 ↔ kol kulağı: 3

Üst uç pimi (L23) başı +x yönünde. Katlıda pim 1 başı +n yönünde (−n'de A manşonuna çarpıyordu).

## Teleskop / tolerans zinciri
- **Dikme:** iç 65 ↔ □63,4. Çap boşluğu nom 1,6 / **min 0,52** / maks ≈ 2,6 (K-36; ±0,25, t ±%10, Z275).
- **Kovan:** iç 65 ↔ 63,4 (aynı). Tapa □55 ↔ iç boru içi 58,4: 1,7/taraf.
- **X:** □44×2,5 iç 39 ↔ □38: nom 1,0 (değişmedi). □38×3,0 içi 32 ↔ dil b28: 2/taraf.
- **Bindirme H1750:** kol-1 151,9 / kol-2 150,3 ≥ 150.

## Renderler (TASLAK, v0 dondurma adayı)
- `SD-URUN_paketB_H1750_TASLAK.png`: ürün, EUR palet, RAL kademeleri, etiketler, 500 mm ölçek
- `SD-URUN_paketB_katli_TASLAK.png`
- `SD-X_paketB_detay_ust_A.png` (D-3), `SD-X_paketB_detay_ust_B.png` (D-1)

## Açık
1. İki X varyantı (A 42 / B 51): Kerem KARAR.
2. R-17: kovan t2,5 ve A çatalının yük yolu (kulak #2 + kapak), Deniz hesaplıyor.
3. Dikiş a 1,5 / a 2: TAHMİN.
4. Katlı zarf +3,7 L.
5. Paket B parça resimleri (DK-01/02 rev E, DK-03A/B, XC-01/03 A/B varyantları, SD-DK-03-8A/B) yok. **Çizim değil, taslak.**
