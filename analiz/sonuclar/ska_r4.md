# SK-a İÇ R4 — sürgü diş, pencere köprüsü FEA, R4 çerçeve (Deniz Arslan, 2026-12-12)

Scriptler: `analiz/ska_r4.py` (`el`, `surgu_r4`, `cerceve`), `analiz/ska_fea_kopru.py` (CalculiX). Ham sonuç: `analiz/sonuclar/ska_r4.json`,
`analiz/sonuclar/fea/ska_kopru_*.json`. Geometri: Emre R4 (12-12, `cad/konsept_senkron/_ks.py`). Kararlar: K-83…K-87 (Kerem, 12-12).
Malzeme TAHMİN / DOĞRULANMADI: C45 +QT 430/650 (EN 10083-2, muhafazakâr alt değer), S355 355/490, Al EN AW-6082-T6 f_o 250 / f_u 290
(EN 1999-1-1 Tablo 3.2b, bellekten → Elif).

## 1. Yükler (sürgü başına) ve emniyet eşikleri
| Durum | F kN | Sınıf | Gerekli S |
|---|---|---|---|
| K3a: köşede 2 sürgü (φ_K 3,65 × eks 1,70) | 5,70 | olası | 2,0 |
| kaçırma-1: çiftin bir sürgüsü oturmamış (K-84: OLASI) | 11,42 | olası | 2,0 |
| kaçırma-2: bir köşe oturmamış, öbür köşe 2 sürgü | 9,06 | kaza | 1,0 |
| çift arıza: 18,1 kN tek sürgüde | 18,11 | kaza | 1,0 |

## 2. Sürgü (R4: 22×16 C45 QT, bilezik S355 t4, yük iç cidar s 9,5 → bilezik kenarı merkezi s 2 → a 7,5)
Kiriş dengesi: R2 (kuyruk, kılavuz üst eti) = F·a/d_t; R1 (bilezik pencere alt kenarı) = F + R2 (−x: d_t 9 → R1 = 1,83F; +x: d_t 30).
| Kontrol (−x uç bandı yüzü, belirleyici) | K3a | kaçırma-1 | çift arıza | Hüküm |
|---|---|---|---|---|
| Sürgü eğilme (f_y/σ) | 9,44 | 4,72 | 2,97 | GEÇER |
| Sürgü kesme (f_u/√3/1,25) | 8,73 | 4,37 | 2,75 | GEÇER |
| Bilezik pencere alt kenarı ezilme (R1 / 22×4, 1,5·f_y) | 4,48 | 2,24 | 1,41 | GEÇER |
| Al iç boru pencere üst kenarı ezilme (F / 22×4, 1,5·f_o) | 5,79 | 2,90 | 1,82 | GEÇER |
| Kılavuz üst eti t12, açıklık 22,5, yayılı (M = R2·L/8) | 7,65 | 3,83 | 2,41 | GEÇER |
| +x yüzü bilezik ezilme (d_t 30) | 6,58 | 3,29 | 2,07 | GEÇER |
| Bilezik flanşı → dış boru alnı (864 mm², köşe 11,4 / 18,1 kN) | 28,4 | — | 17,9 | GEÇER |
Yük altında açılmaz: sürtünme μ 0,15·(F + R1 + R2) ≥ 3,1 kN ≫ 50 N. Boşluk şartı: kılavuz düşey boşluğu c_g ≤ 1,5 (R4 0,5 ✓), yoksa kuyruk
tepkisi bilezik pencere üst kenarına düşer (kol 1,5 → R2 ≈ 4,3F, RED). İlk (R3/K-83 öncesi) tur: t3 bilezik kaçırma-1 1,97 ve U üst plakası t3 0,24 RED →
K-84 (t4, h 11,5, üst et ≥ 12) ile giderildi. K-80 "kılavuz ≥ 33" gerekmiyor (−x yatak 11 + kuyruk kolu yeterli).

## 3. Al iç boru pencere köprüsü — el hesabı ve CalculiX
Pencere 24 × 11,5 (R1), adım 40, sıra B 20 kaydırmalı; tek sürgü kaçırma-1 yükü (11,42 kN) pencere üst yüzüne, boru üst ucu ankastre.
Ölçüt (K-86): yırtılma (EN 1993-1-8 3.10.2 biçimi; FEA'dan iki kesme düzlemi τ ortalaması) olası ≥ 2 / kaza ≥ 1, ek: olası durumda köprü
gövdesi elastik vM p99 ≥ f_o (S ≥ 1,0). Çift arıza doğrusal ölçek (× 1,586).
| Yerleşim | t | Ağ (h, eleman) | τ iç/dış MPa | S yırtılma kaç-1 / çift | Gövde p99 MPa | S p99 kaç-1 / çift | Tepe MPa | Hüküm |
|---|---|---|---|---|---|---|---|---|
| aynı yüz ±13 (şerit 2) | 4 | kaba 1,2 / 56 648 | 43,1 / 45,0 | 2,98 / 1,88 | 164,4 | 1,52 / 0,96 | 366 | GEÇER |
| aynı yüz ±13 | 4 | ince 0,95 / 89 528 | 43,6 / 45,2 | 2,96 / 1,87 | 159,2 | 1,57 / 0,99 | 363 | GEÇER (ağ farkı p99 −%3, τ +%1) |
| aynı yüz ±14 (şerit 4, K-86) | 4 | ince 0,95 | 44,4 / 45,5 | 2,94 / 1,85 | 131,1 | 1,91 / 1,20 | 234 | GEÇER |
| **aynı yüz ±15 (şerit 6, K-87, R4)** | **4** | ince 0,95 / 91 884 | 44,6 / 46,4 | **2,89 / 1,82** | 126,1 | **1,98 / 1,25** | 228 | **GEÇER** |
| aynı yüz ±13 | 3 | kaba 1,2 | 58,1 / 60,1 | 2,23 / 1,41 | 220,5 | 1,13 / 0,71 | 486 | yırtılma geçer, gövde akma riski |
| farklı yüzler (K-79 metni) | 3 | kaba 1,2 | 60,0 / 60,1 | 2,23 / 1,41 | 160,3 | 1,56 / 0,98 | 220 | GEÇER (yatak −y'de sığmıyor → K-85 RED) |
El hesabı (saf kesme, aynı yüzde iç düzlem 28,5 − 11,5 = 17 mm): t3 1,60 / 1,01, t4 2,13 / 1,35 → muhafazakâr; FEA iki düzlemin eşit çalıştığını
gösterdi. Tepe gerilmesi komşu B penceresinin üst köşe radyüsünde (x ≈ sütun arası, z 159); ara şerit büyüdükçe 363 → 228 MPa.
Temas modellenmedi (yük yüzüne düzgün çekiş); ağ yakınsadı. Fiziksel doğrulama: T-M1.

## 4. R4 çerçeve (cerceve.py 3D + özdeğer, §13; PyNite statik çapraz kontrol)
Emre R4: dikme eksenleri (37,5; 37,5), BX 1125 / BY 725; dış □75×3 z 0…948, iç □68×4; X lama 34×3 uçları dx −50 / −43,5, dy ±7,5, z 30 → H−15;
travers ve yatay kol ▭100×20×2,5 z H−10 (yatay kol ucu travers ucuna bitişik: uç ofseti dx 63,5 / dy 15,5, Emre düzeltmesi; ilk koşu dx 37,5 / dy 20,5 TAHMİN ile S_b 3,19); çapraz kol lama 34×3 (dx ±20, dy 42,5).
| Varyant | H1010 | H1250 | H1500 | H1750 S_b (kritik) | H1750 S_y | λ_min | Hüküm |
|---|---|---|---|---|---|---|---|
| iç □68×4, Lov 166, δ_max 2,1 | 3,28 | 3,27 | 3,25 | 3,22 (travers A, K4x) | 3,84 (dikme A1, F3) | 12,7 | GEÇER |
| iç □68×4, Lov 166, δ_max 1,8 (gerçek boşluk SK-1 max 0,9/taraf) | — | — | — | 3,22 | 3,85 | 13,5 | GEÇER |
| **iç □68×4, Lov 141, çapraz kol z 18 (K-87)** | 3,29 | 3,27 | 3,25 | **3,22 (travers A, K4x)** | 3,83 | 13,3 | **GEÇER** |
| iç □68×3 (kıyas) | — | — | 3,22 | 3,06 (dikme A2, K4y) | 3,05 | 13,3 | GEÇER (sınırda) |
H1750 ayrıntı (Lov 141): dikme K3a α 7,04, K4y ≥ 3,64 (LC'de X lama belirleyici), K1a 4,15–4,19, F3 3,82; X lama 34×3 K4y S 2,43 (T 9,8 kN; 34×2,5 2,05
idi); travers K4x 3,22 (ilk ofsetle 3,19). Tablodaki dikme/X lama ayrıntıları ilk ofset koşusundan (kol ofseti dikmeyi etkilemiyor: S_y 3,82 → 3,83). PyNite ↔ cerceve.py eksenel kuvvet farkı: K4y %0,25, K3a %0,02. Gerçek boşlukla δ_max etkisi ≈ 0 (kırık terimi L/200'ün
yanında küçük; Lov 141'de bile).

## 5. LC-K1c Al ince et çarpması (kaba, TAHMİN)
Çatal ucu dış □75×3 yüzüne 2,5 kN (LC-K1a). Akma çizgisi (EN 1993-1-8 Tablo 7.11 RHS başlık yüzü biçimi, Al'a uyarlama DOĞRULANMADI),
f_o 250, temas genişliği 10…40 mm: N_R = f_o·t²/(1 − β)·(2η + 4√(1 − β)) = 10,4…14,5 kN → S 4,1…5,8 (yerel göçme). Bindirme bölgesinde iç t4 ile
daha yüksek. Ezik (kalıcı) olabilir: teleskop kayması sıkışır → kullanım riski, test T-M3 öneri.

## 6. Açık riskler
1. Temaslı FEA yok (sürgü–pencere yükü düzgün çekiş); tepe gerilmeleri radyüs/temas kenarı — T-M1 ile doğrulanmalı.
2. Bilezik kalkma (yukarı itme, K1/forklift) perçin/cıvatası hesaplanmadı; aşağı yük flanştan geçiyor.
3. C45 QT galvaniz (temper kaybı, H gevrekliği) ve Al–çelik galvanik yalıtım → Elif.
4. 6082-T6 değerleri bellekten (f_o 250 / f_u 290) — %10 düşük çıkarsa kaçırma-1 köprü S 2,6, bilezik değişmez; travers S_b ≈ 2,9 (f_o'ya duyarlı) → yeniden koş.
5. Travers ▭100×20×2,5 artık H1750'de belirleyici (3,22, pay %7).
6. FEA'da iç □ dış radyüsü 6 alındı; Emre modelinde r_o = t = 4 (düz yüz ±30, pencere kenarı 27 → teğete 3 mm) — FEA biraz muhafazakâr, yeniden koşu gerekmez.
