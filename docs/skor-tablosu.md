# Tasarım Varyantları Skor Tablosu

Ölçütler CLAUDE.md'deki öncelik sırasındadır. Ölçülmeyen değerler "TAHMİN" diye işaretlenir.
Emniyet katsayıları `analiz/varyant_analiz.py` çıktısıdır (numpy çerçeve çözücü, doğrulama: `analiz/sonuclar/dogrulama.csv`).
Tasarım yük durumları: LC1–LC7a, φ = 2,0 (sartname §5.4). LC2s (φ = 2,75) yalnız duyarlılık.
Katlanmış ölçüler tel kafes zarfından hesaplanır (`cad/geometri.py`). Gerçek katı modelde birkaç mm farklı olabilir.

| Varyant | Min. emniyet katsayısı (akma) | Burkulma emniyeti | Katlanmış hacim (L) | Katlanmış en uzun boy (mm) | Ünite ağırlığı (kg) | Kurulum adımı | Parça sayısı | Kaba maliyet (€, 1.000 adet) | Durum |
|---|---|---|---|---|---|---|---|---|---|
| V1 (2026-11-29, şartname v1 başlangıç kesitleri) | **0,87** (LC6H eksantrik + 0,8 g yanal, yatay kol 35'lik kademe, eğilme) | **2,12** (H = 1750, 0,8 g yanal: X çapraz; 0,8 g ileri: diyagonal kol, 2,13) | 23,6 | 990 | **19,3** (borular 16,9 + ek parçalar 2,5 TAHMİN) | ~14 (TAHMİN) | ~35 (TAHMİN: 15 boru + 12 pim + 8 diğer) | — | **RED**: SF_y < 2, SF_b < 3, 12 kg aşılıyor. Referans/baz varyant. |

## V1 ayrıntı (H = 1750 / H = 1000)
| Kontrol | H = 1750 | H = 1000 | Hedef | Kritik LC |
|---|---|---|---|---|
| SF akma (min) | 0,87 | 0,87 | ≥ 2,0 | LC6H, yatay kol orta açıklık (35×35×2 kademe, perfore net kesit) |
| SF akma, LC1 statik | 2,34 | 2,34 | ≥ 2,0 | Yatay kol |
| SF akma, LC2 (2,0 g) | 1,17 | 1,17 | ≥ 2,0 | Yatay kol |
| SF burkulma (min) | 2,12 | 6,16 | ≥ 3,0 | LC3y / LC6H: X çapraz basınçta; LC3x: diyagonal kol |
| Kademe pimi Ø10 (kesme/ezilme) | 1,67 | 2,16 | ≥ 2,0 | LC6H, yatay kolda ezilme (t = 2) |
| Uç pimi Ø12 | 3,45 | 4,40 | ≥ 2,0 | — |
| Ayak kalkma kuvveti (min Rz) | −8,5 kN | −5,6 kN | Rz ≥ 0 ya da ankraj | LC6H y yönü: **ayak alt palete ankrajlanmalı** |
| Ayak yatay kuvveti (max) | 2,9 kN | 2,9 kN | — | LC3x: ayak alt palete yatayda da kilitlenmeli |
| Tepe yatay ötelemesi | 3,7 mm | 1,8 mm | — | LC6H x |

Sonuç dosyaları: `analiz/sonuclar/V1_H1750.csv`, `analiz/sonuclar/V1_H1000.csv`. Görseller: `cad/cikti/V1/`.
