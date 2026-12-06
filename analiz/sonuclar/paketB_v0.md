# Paket B v0 doğrulaması (geometri dondurma) — Deniz Arslan, 2026-12-07

**Scriptler:** `analiz/paketB_v0.py` çerçeve + burkulma (`kos <H> <M> [dmax 1|0]`, kuvvet zarfı `kuvvet <H> <M>`), `analiz/paketB_v0_detay.py` (R-17, KL-01, X ucu). Sonuçlar `analiz/sonuclar/paketB_v0/*.json`.
**Kesitler (K-41):** `cad/parametreler.py` f24b7c3'ten okundu: dikme □70×2,5 / □63,4×2,5, X □50/44/38 × 2,5/2,5/3,0, bacak □50/44/38×2,5, kol □40/35×1,5, X/bacak kademe pimi Ø12, X uç pimi Ø10. `BC_T_K` parametresi yok, `BC_T` 2,5 kullanıldı.
**Kaçıklıklar (Emre CAD):** üst A e_y 42 / e_x 55 (D-3), üst B e_y 52 (D-1; 51 ile sonuç aynı), alt e_y 65, kol-2 e_x 55.
**Yöntem:** v13 tam LC kümesi, LC-K4 olası (S_b ≥ 3,0), t_cor. K-35 göreli eşik yalnız yatay kola uygulandı. **K-36: δ_max gerçek kademe adımıyla hesaplandı.**

## 1. Yeni bulgu: teleskop boşluğu δ_max modelde eksik sayılıyordu (güvensiz taraf)

`P.delta_max(t, adim=5)` her grupta dış ölçü adımını 5 mm alıyor. Gerçek adım: dikme 70 → 63,4 = 6,6 mm, X/bacak 50 → 44 → 38 = 6 mm. Tolerans dahil en büyük çap boşluğu (§13.8, ±0,25 dış ölçü, t −%10):

| Grup | Model (adım 5) | Gerçek | Nominal |
|---|---|---|---|
| Dikme □70×2,5 ↔ □63,4 | 1,0 | **2,6** | 1,6 |
| X / bacak □50×2,5 ↔ □44 ↔ □38 | 1,0 | **2,0** | 1,0 |

Hata a1.9'dan (12-04, adım 6) beri var. Rev C ve rev D'deki bütün X ve dikme S_b değerleri iyimser. K-36'da öngörülen "A2 ≈ −%0,5" (TAHMİN) yerine etki: **dikme −%4,6, X −%12**.

H1750 250 kg ayrıştırma (koşular `kos_1750_250_d0`, `_x_c1.0_diy1.0`, `_dik1.6_x_c1.0`, `_dik2.0_x_c1.5`):

| δ dikme / δ X | Dikme A2 α | X α | Sonuç |
|---|---|---|---|
| 1,0 / 1,0 (eski model) | 3,112 | 3,015 | GEÇER (revD ile birebir) |
| 1,6 / 1,0 | 3,057 | 3,015 | GEÇER |
| 2,0 / 1,5 | 3,021 | 2,816 | RED |
| 2,6 / 1,0 | 2,968 | 3,015 | RED (dikme) |
| **2,6 / 2,0 (gerçek)** | **2,968** | **2,645** | **RED** |

H1625 750 kg, δ X 1,0: X α 3,388, dikme 3,206, GEÇER. **Eşik değerler (doğrusal ara değer, TAHMİN):** H1750 için δ_X ≤ 1,0 ve δ_dikme ≤ 2,1; H1625 için δ_X ≤ 1,9.

## 2. Üye tablosu (gerçek δ_max, olası S_b ≥ 3,0 / eğilme S ≥ 2,0 / kaza oranı ≥ 1)

| H / kg | S_b min (üye) | Dikme A2 α | X α | Bacak α | Kol α (eğilme) | Kaza | λ | Pim X Ø12 | Pim dikme Ø16 | Pim bacak | Sonuç |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1000 / 750 | 4,81 (dikme) | 4,81 | 5,04 | 6,59 | 2,81 | 2,38 | 36,0 | 1,44 | 1,56 | 1,71 | GEÇER |
| 1125 / 750 | 4,53 (dikme) | 4,53 | 4,57 | 6,09 | 2,81 | 2,30 | 26,3 | 1,38 | 1,56 | 1,66 | GEÇER |
| 1250 / 750 | 4,13 (X) | 4,28 | 4,13 | 5,60 | 2,81 | 2,21 | 19,5 | 1,33 | 1,52 | 1,61 | GEÇER |
| 1375 / 750 | 3,72 (X) | 4,04 | 3,72 | 5,16 | 2,81 | 2,13 | 14,8 | 1,28 | 1,48 | 1,56 | GEÇER |
| 1500 / 750 | 3,32 (X) | 3,61 | 3,32 | 4,67 | 2,80 | 2,05 | 11,4 | 1,23 | 1,44 | 1,51 | GEÇER |
| 1625 / 750 | **2,96 (X)** | 3,21 | **2,96** | 4,23 | 2,80 | 1,98 | 9,0 | 1,18 | 1,41 | 1,47 | **RED** |
| 1750 / 250 | **2,65 (X)** | **2,97** | **2,65** | 4,11 | 2,79 | 1,86 | 7,2 | 1,11 | 1,49 | 1,47 | **RED** |
| 1750 / 750 | **2,64 (X)** | **2,87** | **2,64** | 3,84 | 2,79 | 1,86 | 7,2 | 1,11 | 1,34 | 1,43 | **RED** |

Pim oranları hedefe bölünmüştür (≥ 1 geçer; P1–P7 hedef 2,0, P8–P10 servis hedefi 1,0). Belirleyici yük durumu her H'de LC-K4 sürtme 3,7 kN (yatay kuvvet, üst yükten bağımsız). **Bu yüzden H1625 ve H1750'de yük düşürmek X'i kurtarmaz:** H1750'de X α 250 kg'da 2,645, 750 kg'da 2,642.

## 3. Detaylar (`paketB_v0_detay.py`; kuvvet zarfı bütün H, olası + kaza)

| Detay | Kontrol | S (hedef 2,0) | Sonuç |
|---|---|---|---|
| **R-17** kovan □70×2,5, A tepe (D-3: pim kovan +x yüzünden 20 mm kaçık, kulak #2 t4 h47 + kapak) | Boyuna levha EN 1993-1-8 T7.11/7.13 | 1,78 (H1750), 1,92 (H1625) | **RED** |
| R-17 kovan □70×2,5, B tepe (D-1) | Kapaklı / kapaksız | 5,9 / 1,44 | şartlı |
| **R-17 yedek □72×3 L42 (K-37, uygulandı: Emre acfa896)** | A / B kapaksız | **2,41** / 2,05; bütün H ≥ 2,6 | **GEÇER** |
| Çatal dikişleri | B plaka–kovan a1,5×42 / X plaka–kulak a2×30 / plaka–kapak a2×30 | 4,6 / 4,8 / 13 | GEÇER |
| KL-01 kapalı manşon □44×2 L60 (K-38) | Alt yüz | 2,41 | GEÇER, ama geometride sığmadı (kol üstü +2,25 mm, üst palet çarpıyor) |
| KL-01 U t2 | Alt yüz, çekme tarafı basit mesnetli | 1,72 | RED |
| **KL-01 U t2,5 L60 (Emre modeline ve resmine işledi)** | Alt yüz / boyuna dikiş 2×L60 a1 / plaka dikişi a1,4 | **2,55** / 7,0 / 3,6 | **GEÇER** |
| KL düğüm pimi Ø10 (P6 eğilme) | Diller ±1…9, çatal 19,5 maks | etiket durumlarında min 2,07 (H1625/750); H1750/750'de 1,99 | GEÇER (pay %3) |
| X uç pimi Ø10, çatal t4 S235, dil t8 (K-39) | P6 / P1 / çatal P3 / çatal P8 / dil P8 | 2,11 / 2,93 / 2,26 / 1,07* / 1,62* | GEÇER (P5 < 1 → cıvata tipi, P3 geçerli) |

\* servis oranı (hedef 1,0); servis yükü yerine olası maksimum kullanıldı, muhafazakâr.
Model düğüm kuvvetleri: bileşke ≤ 6,85 kN, kol yönünde Rx ≤ 4,17 kN. İki bacak aynı anda 6,9 kN basınçta değil. Ayşe'nin bileşen testi (2 × 6,9 kN, ikisi birden basınçta) model zarfının üstünde: bu yükte düğüm pimi P6 S ≈ 1,16 olur. Test yükü bu bilgiyle yeniden tanımlanmalı.

## 4. Etiket tablosu (paket B, gerçek δ_max)

| H | 1000 | 1125 | 1250 | 1375 | 1500 | 1625 | 1750 |
|---|---|---|---|---|---|---|---|
| Model izinli | 750 | 750 | 750 | 750 | 750 | **0 (X 2,96)** | **0 (X 2,65)** |
| K-42 etiketi | 750 | 750 | 750 | 750 | 750 | 750 | 250 |
| Öneri | 750 | 750 | 750 | 750 | 750 | düzeltme sonrası 750 | düzeltme sonrası 250 |

H1125 ve H1250 doğrulandı: 750 kg GEÇER (S_b 4,53 / 4,13; kaza 2,30 / 2,21). §13.7 gereği ara değer etikete yazılmaz.

## 5. Hüküm: dondurmaya engel VAR (X ve dikme teleskop boşluğu)

R-17 ve KL-01 önceden tanımlı yedekle ya da geçen alternatifle kapandı. H1000–H1500 bütün üyelerde GEÇER. **H1625 (X) ve H1750 (X ve dikme A2) için önceden tanımlı bir yedek yok.** Seçenekler (karar Kerem / Sami):

| Seçenek | Etki (model) | Bedel / risk |
|---|---|---|
| A. Bindirme bölgesinde boşluk sınırlayıcı (kayar şim ya da burç, iki uçta) | δ_X ≤ 1,0 ve δ_dikme ≤ 2,0 → H1750 X 3,015 / dikme ≥ 3,02 GEÇER | Malzeme (Elif), aşınma ve galvaniz uyumu, parça +4/ünite (TAHMİN); test 5 ile doğrulanmalı |
| B. X bindirmesi 150 → 300 (θ = δ/L_ov yarıya iner, δ 1,0 ile eşdeğer) | H1750 X ≈ 3,015 (eşdeğerlikle, koşulmadı, TAHMİN). Dikme ayrıca çözülmeli | X kademeleri +150 mm, katlı boy ve kütle artar (Emre) |
| C. Dar tolerans (dış ölçü ±0,1, t −%5) | δ_X ≈ 1,45 → H1625 GEÇER, H1750 X ≈ 2,83 RED | İki özel şart, tedarik riski (Burak) |
| D. Etiket: H1625 ve H1750 izin yok (en yüksek H1500 / 750 kg) | Bugünkü geometri GEÇER | Ürün hedefi (1,75 m) karşılanmaz |

Önerim: **A** (H1750'yi geri getiren tek seçenek, geometriye dokunmuyor). A doğrulanana kadar v0 "H1000–H1500 dondu, H1625/H1750 şartlı" diye işaretlenmeli.

## 6. TAHMİN'ler ve açık konular
- R-17 ve KL-01 için T7.11 formülü, geçerlilik aralığı dışında kullanıldı (β > 0,2, iki levhalı çatal). U manşonda yan köşeler mesnet sayılmadı (muhafazakâr). Plaka/kapak S235, pim C45+N f_y 340 TAHMİN. FEA İP-9'da: X üst ucu A (D-3), KL-01 U manşon.
- δ_max her tolerans aynı anda en kötü değerinde (§13.8). Ölçülmüş tolerans dağılımı yok.
- Kol düğüm kaçıklığı (pim kol ekseninden 40 mm aşağıda, Rx × 40 ≈ 0,17 kN·m) çerçeve modelinde yok. Kol α 2,79 bu momentle birlikte kontrol edilmedi (açık).
- R-20 (sırtsız BK-05) ve R-21 (SD-PM-12 buton) bu gece de yapılmadı.
- Test önerisi (Ayşe): test 5 (X basınç ≥ 31,5 kN) **maksimum boşluklu numuneyle** (δ_X ≈ 2,0, şimsiz) ve A seçeneği seçilirse şimli numuneyle yapılmalı. Düğüm bileşen testi model zarfıyla tanımlanmalı: bileşke 6,85 kN, Rx 4,2 kN.
