# R-15 yeniden koşusu + rev C doğrulaması — Deniz Arslan, 2026-12-05

**Yöntem:** çerçeve modeli (`analiz/cerceve.py` numpy 3D + burkulma; v13 tam LC kümesi, D70 + Ø16). FEA yok (Gmsh/CalculiX kurulu değil) → detaylar el hesabı, **FEA / test 6 bekliyor**.
Scriptler: `analiz/revC_R15.py <H> <gercek|eksen>` (env ile duyarlılık: `SMARTDECK_TK`, `_TD`, `_PK`, `_EY`), `analiz/revC_detay.py`. Ham sonuçlar: `analiz/sonuclar/revC_cerceve_H*.json`, `revC_detay.json`.
**Şartname v1.6 §17.1 uygulandı:**
1. Gerçek pim geometrisi rijit bağlarla: X pimleri y 92/708 (dikme ekseninden 57 mm içeride), z 50 / H−30; X kol-2 düzlemi rev C x 65–115 (eksenden 55 mm, iki uçta); bacak alt pimi x 92 z 150; kol pimleri x 92 ↔ 1108; bacak düğümü x 600. Kaçıklık momentleri dikmeye modelden kendiliğinden geliyor.
2. t_cor: boru t_tas = (t − 0,04)·90/95 → 2,0 → 1,857; 2,5 → 2,330; 1,5 → 1,383. Halka sacı (−0/+0,2) 2,96.
3. Halka yüzünde b0 = 76.
**TAHMİN / model kabulleri:** bacak üst pimi kol ekseninde alındı (gerçekte 40 mm aşağıda). Kol uçları modelde tam mafsallı olduğu için 40 mm kaçıklık burulma mekanizması yaratıyordu (1. koşu λ 0,01). Gerçekte çatal bunu tutuyor. Kol ve bacak düğümünün y'si dikme ekseninde. Dikme pimi P8'de iç boru t'si nominal (t_k etkisi pime yansımıyor, tutucu).

## 1. R-15: eksen modeli ile gerçek geometri (t_cor her ikisinde de var)
| Büyüklük | H1750 eksen | **H1750 gerçek** | H1500 gerçek | H1000 eksen | **H1000 gerçek** | Hedef | Hüküm (H1750) |
|---|---|---|---|---|---|---|---|
| X uç kuvveti (kN) | 9,75 | **10,38** (×1,064) | 9,10 | 6,54 | 6,70 (×1,025) | — | Kerem'in ×1,156 tahmini fazlaydı |
| **Dikme S_b (α, basınç)** | 3,22 (F3) | **2,24** (K4, A2) | 2,80 (K4) | 4,33 | 4,31 | ≥ 3,0 | **RED** |
| Dikme, K4 ve K1b kaza sayılırsa | 3,22 | **2,79** (F3) | 3,51 | — | — | ≥ 3,0 | **RED** |
| X α (basınç) | 3,36 | 3,16 (K4) | 3,99 | 6,24 | 6,09 | ≥ 3,0 | GEÇER (oran 1,05) |
| Bacak α (basınç) | 5,09 | 5,14 (K4) | 6,33 | 8,77 | 9,03 | ≥ 3,0 | GEÇER |
| Yatay kol α (eğilme)* | 2,16 | 2,78 (K1b) | 2,79 | 2,17 | 2,81 | ≥ 2,0 | GEÇER |
| λ_sis | 7,71 | 7,65 | 12,1 | 27,6 | 36,5 | ≥ 3,0 | GEÇER |
| Kaza en kötü | 2,00 | 1,89 (K3b) | 2,07 | 2,31 | 2,38 | ≥ 1,0 | GEÇER |
| Dikme pimi Ø16 P8 (servis) | 1,050 | **1,077** | 1,151 | 1,25 | 1,25 (P2) | ≥ 1,0 | GEÇER |
| X kademe pimi Ø10 P8 (servis) | 0,999 (P10) | **0,943** | 1,034 | 1,22 | 1,20 | ≥ 1,0 | **RED** |
| Kalkma Rz_min (kN) | −9,58 | **−9,20** (K4 boş) | −7,93 | −6,30 | −6,14 | — | pençe ≥ **18,4 kN** |
*Script yatay kolu "basınçlı" sayıp oranı 0,93 veriyor (N −50 N, mutlak eşik −1 N, 12-03'te bilinen hata). Fiziksel olarak eğilme üyesi: 2,78/2,0 = 1,39.

**Neden dikme düştü:** X kuvvetinin düşey bileşeni (H1750'de F cos20° ≈ 9,7 kN) 57 mm kolla dikmeye M ≈ 0,55 kN·m eğilme veriyor. LC-K4'te dikme N −11,1 kN, M 0,75 kN·m. Eksen modelinde bu moment yoktu. Belirleyici yer iç boru (□65×2, delikli) ile X üst pimi bölgesi.

## 2. Rev C doğrulaması: X kulak yüzü ve BK-05 (F = 10,38 kN, θ 33,8° zarf)
| Kontrol | Rev B t_cor (2,80, a = 10) | Rev B nominal (2,96, a = 10) | **Rev C alt sınır** (2,96, kaynak yok sayılır, a = 17) | Rev C kaynaklı (iki uç yayılımı, TAHMİN) | Hedef | Hüküm |
|---|---|---|---|---|---|---|
| X kulak yüzü (SD-BK-03 manşon) | **1,78** | 1,99 | **2,08** | 2,87 | ≥ 2,0 | Rev B RED → **rev C GEÇER** |
| BK-05 manşon +x yüzü | 1,79 | 2,00 | **2,10** | 2,89 | ≥ 2,0 | Rev C GEÇER |
| Bacak kulak yüzü | 2,67 | 2,99 | 3,13 | 4,31 | ≥ 2,0 | GEÇER |
Diğer rev C kontrolleri: kulak–manşon kaynağı a2 4,35; Tablo 3.9 a 1,69; plaka ezilmesi 4,11; halka–boru çevre kaynağı 7,87; BK-05 U kaynağı a2 **2,82**; dikme dış boru kaçıklık (yalnız) 6,5; sırtsız BK-05 dış plaka kökü (R-20, güçlü eksen) 3,16 → GEÇER.
Hüküm: rev C (halka z 3, t 3,0 −0/+0,2) X yüzü şartını, taban kaynağına güvenmeden de sağlıyor (2,08). Pay az. Sac −0 toleransı ZORUNLU: t 2,80'de 1,78 RED. Test 6 yine yapılmalı.

## 3. Kısa detaylar
| Kontrol | Sonuç | Hüküm / öneri |
|---|---|---|
| Bacak dili t8 × b25, e1 = e2 = 12,5 (F 6,90 kN) | ezilme 2,58, kesme çıkışı 3,44 geçiyor. Ama e1/d0 ve e2/d0 1,19 < 1,2 ve Tablo 3.9 a 0,77 | **RED** → **b 28, e1 16**: Tablo 3.9 a 1,14, ezilme 4,12 → GEÇER. Emre uyguladı (SD-KL-13-3) |
| X alt ucu kaçık burç 8 mm (R-18), H1750 | ΔM = 10,38·8 = 83 N·m; tutucu (tüm ΔM kritik kesitte): α 3,16 → 2,84 (oran 0,95); e/2 ile (TAHMİN): ≈ 2,99 (oran 1,00) | **Sınırda/RED.** Öneri: kaçıklık 0 (burç ortalı) ya da K4 kaza |
| X kademe pimi Ø12 (duyarlılık, H1750) | P8 servis → ≈ 1,13 (el: 0,943·12/10). Script P3 0,943, ama p1 = 25 perforasyon adımıyla hesaplıyor; perforasyon iptal (§17.2) → gerçek p1 ≥ 2,2·d0 ile P3 ≈ 1,9 (el) | Ø12 + H'ye özgü delik adımı ≥ 28 → GEÇER. X α 3,16 → 3,02 (delik büyüyor) |
| R-17 kovan yüzü, R-21 buton kilidi SD-PM-12 | yapılmadı (zaman) | açık |

## 4. Dikme düzeltme taraması (H1750, gerçek geometri, Ø12 X pimi)
| Varyant | S_b K4 olası | S_b K4/K1b kaza ise (F3) | Kütle farkı (ünite) | Not |
|---|---|---|---|---|
| Mevcut □70×2 / □65×2 | 2,24 RED | 2,79 RED | 0 | — |
| **İç boru □65×2,5** (dış □70×2 aynı, teleskop boşluğu aynı 0,5/taraf) | 2,73 RED | **3,01 GEÇER** | +≈ 1,9 kg (TAHMİN, 2 × 997 mm) | H1500'de K4 olası bile 3,40 GEÇER |
| Dış ve iç t 2,5 | 2,82 RED | 3,45 GEÇER | +≈ 3,5 kg | dış □70×2,5 iç ölçüsü 65 → boşluk 0, geçme olmaz (RED) |
| t 2,5 + X pimi y kaçıklığı 40 | **3,42 GEÇER** | 3,55 | — | 40 mm, halka (76/2 = 38) dışındaki kulakla geometrik olarak alınamıyor. Bilgi amaçlı: kaçıklığın etkisi büyük |

## 5. Hüküm
- **RED (H ≥ 1500, LC-K4 olası):** mevcut dikme R-15 gerçek geometrisiyle burkulma şartını sağlamıyor: H1750 2,24, H1500 2,80 (≥ 3,0). **750 kg etiketi H1500–H1750 için GEÇERSİZ** (GEÇİCİ etiket askıya alınmalı). H1000 GEÇER.
- **RED:** X kademe pimi Ø10 servis 0,943 → Ø12.
- **RED → düzeltildi:** bacak dili (b 28 / e1 16).
- **GEÇER:** rev C X yüzü 2,08, BK-05 2,10/2,82, bacak, kol, λ, kaza, dikme pimi P8 1,077, pençe ≥ 18,4 kN.

## 6. Öneriler (KARAR Kerem / Sami)
1. **Dikme iç borusu SD-DK-02 □65×2,5** (dış aynı kalıyor, ≈ +1,9 kg/ünite). Emre başlık iç tapasını kontrol etmeli: iç ölçü 61 → 60. Bununla H ≤ 1500 tamamen GEÇER. H1750'de ancak **Sami karar 1(b)** (K4/K1b kaza) ile geçer (3,01, pay yok). Karar (a) çıkarsa H1625–1750 için izinli yük düşürülmeli ya da dış boru büyütülmeli (□75/□70, yeni tarama).
2. **X/bacak kademe pimi Ø12** (delik Ø12,5, renk kodlu pim aynı kalır). Delik adımı ≥ 28 mm.
3. **X alt ucu burcu ortalı** (8 mm kaçıklık kaldırılır, R-18) ya da kaçıklık X'in iki ucunda simetrik verilir.
4. Halka sacı **t 3,0 −0/+0,2 resim notu zorunlu** (t 2,80 → 1,78 RED).
5. Pençe şartı 19,2 → **18,4 kN** (yine tutucu kalınabilir).

## 7. Açık riskler ve test önerileri
- Rev C X yüzü 2,08: payı az, yalnız el hesabı. **Test 6:** 1:1 manşonlu kulak, X yönünde (θ 34°) ≥ 2 × 10,4 = 20,8 kN çekme, akma/kalıcı şekil değiştirme ölçümü. BK-05 için de aynı.
- Dikme: R-15 momenti en büyük kesitte, iç borunun delikli bölgesinde. FEA (pim deliği + X üst pimi bölgesi) ve **test 5'e eğilmeli basınç** (N 11 kN + M 0,75 kN·m × 3) eklenmeli.
- LC-K4 (3,7 kN başlık sürtmesi) bütün yeni RED'lerin kaynağı → Sami karar 1 kritik.
- R-17 (kovan), R-21 (buton kilidi): bu gece yapılmadı.
- Script hatası: yatay kol basınç eşiği mutlak (−1 N) → göreli yapılmalı (sonraki gece).
