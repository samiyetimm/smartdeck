# Tasarım Varyantları Skor Tablosu

Ölçütler CLAUDE.md'deki öncelik sırasındadır. Ölçülmeyen değerler "TAHMİN" diye işaretlenir.
- Emniyet katsayıları `analiz/tam_analiz.py` çıktısıdır (numpy çerçeve çözücü, doğrulama 8/8: `analiz/sonuclar/dogrulama.csv`).
- Akma: perfore net kesit + teleskop boşluğu başlangıç kusuru (2. mertebe), tüm LC'ler, H = 1750 ve 1000. Burkulma: doğrusal sistem burkulması.
- Tasarım yükleri LC1–LC7a, φ = 2,0, ileri/yanal 0,8 g her iki yatay yönde (sartname §5.4).
- Katlanmış ölçü: tel kafes zarfı (`cad/geometri.py`). Kütle ve maliyet: `analiz/bom.py` (birim fiyatlar TAHMİN; ek parçalar TAHMİN).
- **Kalite denetimi 2026-11-29 (`docs/denetim-2026-11-29.md`): V2 RED, V3 RED** (dikme pim köprüsü 10,5 mm → yırtılma SF 1,2–1,34; teleskop kusuru n−1 eklem düzeltmesiyle X SF_y 1,89 / 1,32; etiket doğrusal ölçeklemesi muhafazakâr değil). Aşağıdaki SF değerleri **düzeltme öncesidir**; düzeltmeler yapılınca yeniden hesaplanacak. Tarama tablosundaki S550 sonuçları (18,7 / 18,3 kg) kesit sınıfı sınırı hatası nedeniyle **geçersiz**.

## GÜNCEL — senkron teleskop konseptleri (2026-12-11, şartname v1.13 §23; `docs/konsept-senkron.md`, `docs/inceleme-2026-12-11.md`)
Kapılar §23.7 K1…K7. Hepsi KONSEPT/TASLAK, ONAYSIZ, denetim bekliyor. Kütleler CAD (eksik kalemler hariç) + Deniz kapalı form/3D çerçeve (TAHMİN payları).

| Varyant | Min. emniyet katsayısı (akma) | Burkulma emniyeti | Katlanmış hacim (L) | Katlanmış en uzun boy (mm) | Ünite ağırlığı (kg) | Kurulum adımı | Parça sayısı | Kaba maliyet (€, 1.000 adet) | Durum |
|---|---|---|---|---|---|---|---|---|---|
| **SK-a A — senkron teleskop, üst traversli, Al □65×3/□58×3 dikme köşe içi (Emre f000b68 + Deniz K-78/düzeltme; Kerem 2026-12-11, KONSEPT/TASLAK)** | CAD aynen oran 0,56 **RED** → düzeltilmiş 1,06–1,12 (İ-57) | K-78 V2 (lama X 30×4) 1,06 (S_b ≥ 3,18), λ 9,4 | R3 **135** | R3 **1149** ✓ | CAD R3 **16,1** (eksikler hariç) → **≈ 18–19 (TAHMİN)**; Deniz V2 kapalı form 23,8–24,5 |  tek kişi: bir taraftan çek, her kademede tık (4 diş + 2 X kilidi, tek tetik + bowden) | 42 / 20 çeşit | — (Al kalıp; TAHMİN yok) | **ŞARTLI — ★ ana konsept (K-81)**; R3 sürgü diş K-80, 20 mm efektif kademe; zarf 15,5/10,0 ✓ 66 palet; **yük zarfı köşe kolonu 5,3 L (seçenek 2 bedeli, Sami)** |
| **SK-a B — aynı, dikme uçta dışarıda (x −68…0)** | CAD aynen 0,43 **RED** → düzeltilmiş 1,15 (□70×3, X □55×2,5) | K-78 V1 (□45 X + lama 25×3) 1,04, λ 8,1 | R3 **148** | R3 **1303 ✗** (3 kademe gerekir, İ-56) | CAD R3 **17,8** → ≈ 20–21 (+ 3 kademe/X çözümü, TAHMİN 22–25); Deniz V1 21,5 | SK-a A ile aynı | 42 / 20 | — | **Yalnız fizibilite** (K-81); zarf uç 73,8 → **60 palet/dorse**; yük kenara kadar ✓; X □55 bant sığmıyor |
| SK-b A — 3 katlı makas (alt/üst ray) + kızak pawl | Deniz: lama 50×6 statik S_b 0,37–0,97; kızak 24,5 kN (K3a 52–121) | **RED** | 121,2 | 1170 ✗ | CAD 19,7 | tek pedal + bowden | 50 / 20 | — | **ELENDİ** (İ-61, K-78) |
| SK-c A — kremayer–pinyon senkron mili | Yük milden: mil Ø16×2 S 0,31 RED; yük dişten → SK-a ile aynı | (SK-a) | 119,1 | 1150 ✓ | CAD 15,1 (+ eksik) | tek tetik + bowden | 50 / 23 | — | SK-a'nın **senkron alt seçeneği** (İ-62) |
| **SK-a İÇ (A) R3 — Emre CAD 2026-12-11 geç (▭100×20×2,5 travers/kol, kaçıklık 12,5/20, K-79 4 sürgü diş 20 mm), KONSEPT/TASLAK** | Deniz R3 koşusu bekliyor (beklenen 1,06–1,12) | — | **135,0** (145 × 813 × 1149) | **1149 ✓** | CAD **16,1** (Al 9,2) + eksik ≈ 2–3 (TAHMİN) | tek tetik + bowden; 20 mm kademe | 53 / 19 | — | KONSEPT; çakışma 0, zarf 15,5/10,0, yük zarfı köşe 5,15 L (seçenek 2 bedeli) |
| **SK-a DIŞ (B) R3 — aynı, dikme uçta dışarıda (y +4,5 içeri), KONSEPT/TASLAK** | Deniz R3 koşusu bekliyor; X □35 kaçık 62 → □55 gerekli, 70 mm banda sığmıyor (AÇIK) | — | **148,1** (139 × 821 × 1303) | **1303 ✗** (dikme zeminden: ≥ 1154; İ-56) | CAD **17,8** (Al 13,1) + eksik ≈ 2–3 | aynı | 53 / 19 | — | KONSEPT; çakışma 0, zarf 73,8/10,5 (60 palet), yük zarfı 0 |
| R0 — senkron teleskop L dikme dış zarf 16/11, çelik (Deniz 12-09/12-11) | — | L100×5 **1,83** (H1750), H1000 bile 2,30 | — | — | dikme çifti 32,4 | — | — | — | **RED** (çelişki, K-77) |

## GÜNCEL — şartname v1.3 yük durumları (2026-12-01, Deniz Arslan; `analiz/sonuclar/v13_ozet.md`)
Yöntem §13 aynen; LC'ler §14 (LC-F1/F2/F3, LC-K1a–K5; olası S_y ≥ 2 / S_b ≥ 3, kaza S ≥ 1). LC-K3a φ_K = 3,65 (δ_eş 5 mm, Kerem KARAR, TAHMİN; T-14.6 testi bekliyor). **Denetim bekliyor**, onaylı değil. Yalnız analiz sütunları Deniz'e aittir; kurulum ve katlanmış hacim bilgisi diğer rollerin kaynağıyla işlendi.

| Varyant | Min. emniyet katsayısı (akma) | Burkulma emniyeti | Katlanmış hacim (L) | Katlanmış en uzun boy (mm) | Ünite ağırlığı (kg) | Kurulum adımı | Parça sayısı | Kaba maliyet (€, 1.000 adet) | Durum |
|---|---|---|---|---|---|---|---|---|---|
| **AĞIRLIK PAKETİ 12-08 (Elif + Deniz, `docs/agirlik-karar-paketi.md`; Kerem özeti, onaysız, denetim bekliyor). Kurulum adımı = paket B'ye fark; "en ağır" = elle taşınan en ağır parça** | | | | | | | | | |
| AP-0 çelik paket B (ref) | S_b 4,81 / 3,32 / **2,65 RED** (H1000/1500/1750, X) | dikme H1750 2,97 | 71,3 | 1117 | **59,6** (en ağır 59,6) | 0 | ref | ≈ 240 €/set malz. (TAHMİN) | GEÇER ≤ H1500 |
| AP-1 Al bacak + kol | 3,65 / 3,32 / 2,65 RED; Al kol eğilme 2,29 | = 0 | ≈ 71–72 | 1117 | 51,7 (≈ 51,9 bacak t2,7, İ-23) | 0 | 0 | ≈ 265 + 2 kalıp | GEÇER ≤ H1500; şart: Al kol manşonu + kaçıklık koşusu (İ-24) |
| AP-2 Al X + bacak + kol | 3,65 / 3,61 / dikme 2,96 RED; **H1625 3,20 GEÇER** (X 3,94) | dikme | ≈ 76 | 1117 | ≈ 46 | 0 | X uç parçası +, A/B | ≈ 340 + 3 kalıp | Şartlı GEÇER ≤ H1625 (X pim yüzü ≥ 3,3, kaçıklık sabit) |
| AP-3 çelik 4 modül | = 0 | = 0 | 71,3 (modül başına küçük) | 1117 | 59,6 (**en ağır 15,2**) | **+6–7 pim, ≈ +60–70 s** | +tutamak, tutsak pim | ≈ 250 | GEÇER ≤ H1500; şart: X pimsiz yükleme poka-yoke (portal S ≤ 1,44) |
| AP-4a Al bacak + kol + modül (3 / 4 modül) | = 1 | = 1 | ≈ 72 | 1117 | 51,6 (en ağır 21,3 / **15,2** 4 modülle, İ-22) | +6–7 pim | = 3 | ≈ 275 + 2 kalıp | 1 + 3 şartları |
| AP-4b Al X + bacak + kol + modül | = 2 | = 2 | ≈ 76 | 1117 | ≈ 45–46 (en ağır ≈ 15,4) | +6–7 pim | = 2 + 3 | ≈ 350 + 3 kalıp | 2 + 3 şartları; H1625 açılır |
| AP-5 ince dış dikme DD-L8 (konsept, §21.5 ii) | kaba S_b 3,70 / 3,95 / **3,74** (LC-K1a) | — | ≈ 150 (TAHMİN) | 2054 (orta ekle ≈ 1060) | ≈ 61 (TAHMİN; en ağır L ≈ 21) | teleskop pimi yok; bilezik + 4 lama | yeni konsept | ≈ 245 | Kaba GEÇER (konsept, CAD/FEA yok); kenara kadar yük sığar; v0 sıfırlanır |
| **DD-L8 CAD v0 taslak (Emre 2026-12-09, build123d, K-58)** | Deniz çerçeve modeli (bu gece) | — | **98,1** (412 × 210 × 1136; 3 modül) | **1136** (üst dikme 1130 + kapak; DL-4 ek kuralı ≤ 1100'ü engelliyor) | **57,3** (CAD; modüller M1 21,0 / M2 21,0 / M3 15,0 ≤ 25 ✓) | bilezik 2 pim/köşe + 4 yarım lama/X + kavrama sürgüsü | 58/ünite (36 pim dahil), 13 çeşit (DD-01/02 A/B el) | — | TASLAK; zarf modelden uç 16,0 / yan 10,5 mm (11 × 1232 = 13 552 ≤ 13 620; 3 × 821 = 2463 ≤ 2480); çakışma 0, tek istisna kök radyüsü r10 palet köşesine 1,4 mm → K-59 kaynaklı keskin köşe L (`cad/cikti/DD-L8/ozet_DDL8.json`) |
| **DD-L8 CAD v0.1 taslak (Emre 2026-12-09 2. tur, build123d, K-59 kaynaklı keskin köşe L + K-60 hareketli X üst düğümü)** | Deniz çerçeve modeli | — | **105,1** (412 × 225 × 1136; 3 modül) | **1136** (üst dikme 1130 + kapak; DL-4 ek kuralı ≤ 1100'ü engelliyor) | **56,6** (CAD, H1750 X takımıyla; modüller M1 20,2 / M2 20,2 / M3 15,9 ≤ 25 ✓) | bilezik 2 pim/köşe + 4 yarım lama/X (H'ye özgü renk kodlu takım) + kavrama sürgüsü | 58/ünite (36 pim dahil) | — | TASLAK; zarf modelden uç 14,5 / yan 10,0 mm (pim başları gömme; 11 × 1229 = 13 519, 3 × 820 = 2460); çakışma 0, yük zarfı 7 H'de temiz, kurulum ve katlı temiz (`cad/cikti/DD-L8/ozet_DDL8.json`) |
| **DD-L8 v0.1 — Baş Mühendis birleştirmesi (Kerem 2026-12-09; CAD Emre v0.1 + analiz Deniz K-60 bilezik düzeni, ONAYSIZ, denetim bekliyor)** | S_vM (burulma dahil) **2,56**; lama 30×3 **2,83** (H1750 K4x); ankraj ≥ 22,2 kN gerekli (K-61) | dikme t8 **3,44 / 4,35 / 4,00 / 3,76** (H1000/1250/1500/1750; K1b/K1a) — **CAD v0.1 düğüm geometrisiyle değil** (İ-36); λ_sis ≥ 13,1 | 105,1 (98'e dönülebilir) | 1136 (hedef ≤ 1100 ✗) | 56,55 (en ağır elle taşınan 20,2 ≤ 25 ✓) | bilezik 2 pim/köşe + 4 yarım lama + plaka/X + UB + kavrama (TAHMİN ≈ 30 pim/set) | 58/ünite, ≈ 14 çeşit + H'ye göre lama takımı | — (TAHMİN yok; kaynaklı L + parça galvanizi, Burak) | **TASLAK**; zarf 14,5 / 10,0 ✓ (33 set / 66 palet); kenara kadar yük ✓; **İ-35 çatal açıklığı kapalı (KRİTİK)**, İ-36/37/38 açık; teleskopsuz (K-57 Sami) |
| **DD-L8 CAD v0.2 taslak (Emre 2026-12-10, build123d; K-62 takoz izi, K-63 rev 1, İ-37 b UB yatay kulak, K-64 4 kademe)** | Deniz CAD-K60 yeniden (bu gece) | — | **84,0** (412 × 179,5 × 1136; 3 modül, bilezikler demet boşluklarında) | **1136** (≤ 1150 hedefi ✓, ≤ 1100 ✗) | **52,9** (CAD, H1750 takımı, kavrama yok; M1 18,8 / M2 18,8 / M3 15,1 ≤ 25 ✓) | bilezik 2 pim/köşe + 4 yarım lama/X + UB yatay kulak pimi; kavrama/ankraj YOK (K-65 açık) | 56/ünite (36 pim dahil), ≈ 12 çeşit + 4 lama takımı | — | TASLAK; zarf uç 14,5 / yan 10,0 (16/11 ✓, K-65); çakışma 0 (H1000/1250/1500/1750, kurulum +300/+0,5, katlı); çatal açıklığı ihlali 0 (4 H); yük zarfı temiz; alt düğüm z −25, kaçıklık kısa 71,05 / uzun 70,05 (`cad/cikti/DD-L8/ozet_DDL8.json`) |
| **DD-L8 v0.2 — Baş Mühendis birleştirmesi (Kerem 2026-12-10; CAD Emre v0.2 + analiz Deniz v0.2 CAD-K60, ONAYSIZ, denetim bekliyor)** | S_vM ≥ **3,00**; lama gövde 2,96; kiriş ≥ 4,3; **UB kulak t4 RED (0,74) → t8 2,47; lama ucu t3 RED (1,12) → K-67**; **ankrajsız devrilme 0,47 RED** | dikme **3,42 / 4,03 / 3,72 / 3,50** (H1000/1250/1500/1750), λ_sis ≥ 5,2 — gerçek CAD geometrisiyle | **84,0** (K-67 ile ≈ 86, TAHMİN) | **1136** (≤ 1150 ✓) | **52,9** CAD (K-67 ile ≈ 55, TAHMİN; en ağır taşınan 18,8 ≤ 25 ✓) | bilezik 2 pim/köşe + 4 yarım lama/X + UB yatay kulak; ankraj YOK | 56/ünite, ≈ 12 çeşit + 4 lama takımı (K-64) | — | **ŞARTLI**: çerçeve GEÇER; detay RED'ler K-67 yolunda; **ankraj KRİTİK (Sami)**; orta ek + bilezik FEA açık; zarf 14,5 / 10,0 (33 set ✓), çatal açıklığı ✓, kenara kadar yük ✓ |
| **V2 paket B CAD (K-34…K-42) — 2026-12-07 (Emre, CAD ölçümü; v0 dondurma adayı)** | Deniz paket B: X α 3,015 · kaza 1,86 (Deniz revD_H1750) | 3,112 (A2, H1750 250 kg, A42/B51, iç □63,4 — Deniz 12-07) | **71,3** (tek ünite katlı CAD: 232 × 275 × 1117; pençe hariç 67,8) — katlı B y 210 → 224 (A e_y 42) | **1117** (pençe hariç 1063) | **59,6** (CAD 59,56; set 119,1; kovan □72×3 K-37 yedeği, KL-01 manşon U t2,5) | — | — | X varyantı +2 (kol-1/kol-2 delikleri) | Çakışma 0 (açık H1750, H1000, katlı, kurulum anı); `cad/cikti/V2/paketB/ozet_paketB.md`; STEP YOK; R-17 Deniz |
| **DÜZELTME (Kerem, 12-07, K-47) — paket B gerçek δ_max (Deniz paketB_v0)** | X α H1750 **2,65 RED**, H1625 2,96 RED; H1500 3,32 · kaza 1,86 | dikme A2 H1750 **2,97 RED** (üst satırdaki 3,112 sabit adım 5 ile, iyimser) | 71,3 | 1117 | 59,6 | — | — | X A/B varyantı +2 (K-44) | Etiket geçici: H1000–H1500 750 kg, H1625/H1750 kullanılmaz (K-43); sınırlayıcı SD-XC-05/DK-05 açık |
| **V2 rev D-B paketi (Deniz önerisi, 2026-12-06): rev D + dış dikme □70×2,5 / iç □63,5×2,5 + X iç kademe □38×3,0 + D-1/D-3 üst uç (A e_y 42 / B 51)** | 3,015 (X, LC-K4; yükten bağımsız) · kol eğilme 2,79 · kaza 1,86 · pimler ≥ 1,11 (X uç □38×3 el 1,12) | **3,12** (dikme A2, H1750 250 kg) · λ 7,2 · H1625 750 kg 3,39 | 67,6 (TAHMİN, dış ölçü aynı) | 1117 (TAHMİN) | ≈ **59,8** (TAHMİN: CAD rev D 57,3 + dış t2,5 1,95 − iç 63,5 0,15 + □38×3 0,71 − D-1 0,05) | — | — | — | Analiz GEÇER (çerçeve; FEA/test 5 bekliyor). İzinli: H1000–H1625 750 kg, H1750 250 kg (model 750 kg'ı da geçiriyor, pay %0,4 → önerilmez). Kerem KARAR bekliyor; CAD yok |
| **V2 rev D seti (K-26 iç boru □64,5×2,5 + tapa □55, K-28 X/bacak kademe pimi Ø12 SD-PM-13, K-29 X alt burcu ortalı + alt pim y 92 → 100) — 2026-12-06 (Emre, CAD ölçümü)** | **RED** (Deniz revD_H1750, H1750 250 kg, K4 olası, gerçek X □50/44/38: oran_guv 0,89; X α 2,67; kol eğilme 2,79; bacak 4,4) | **2,77 RED** (B dikmesi alt ucu, alt e_y 65; D-1/D-2/D-3 üst seçenekleri 2,76–2,78) | **67,6** (tek ünite katlı, CAD: 232 × 261 × 1117; pençe hariç 64,4) — değişmedi | **1117** (pençe hariç 1063) — değişmedi | **57,3** (CAD 57,25: dikme A 6,24 + B 6,26 + iç borular 9,32 (+1,70) + dikme pimleri 0,70 + başlıklar 3,78 + X 13,70 + bacaklar 12,41 + kol 2,40 + pençe 2,44 TAHMİN) | — | — | — | Çakışma: kısa uç H1000/H1750/katlı 0 (`cad/cikti/V2/revD/cakisma_X.json`; X ucu ↔ manşon 2 mm), ürün 0 (`cakisma_urun.json`), kol/bacak 0 (`cakisma_KL.json`); dikme geçmesi □70×2 ↔ □64,5×2,5 çap boşluğu min 0,52 / nom 1,5 / maks 2,4; rev D üst pim kaçıklığı (K-33) modele girmedi (Deniz sonucu bekleniyor); STEP YOK |
| **V2 rev B + rev C seti (halka z 3, X-4 kol-2 x 90) + kol/bacak parça resimleri — 2026-12-05 (Emre, CAD ölçümü)** | — (Deniz revC_R15: kol eğilme 2,78, X kulak yüzü rev C 2,08/2,87; dikme H1750 S_b 2,24 RED → t2,5 önerisi Kerem'de) | bacak 5,14 (Deniz) | **67,6** (tek ünite katlı, CAD: 232 × 261 × 1117; pençe hariç 64,4) — değişmedi | **1117** (pençe hariç 1063) — değişmedi | **55,4** (CAD, tüm pimler modelli: dikme A 6,21 + B 6,23 + iç borular 7,62 + dikme pimleri 0,70 + başlıklar 3,84 + X 13,66 + bacaklar 12,30 + kol 2,40 (4 pimle) + pençe 2,44 TAHMİN) | — | — | — | Çakışma: ürün H1000/H1750/katlı 0, kol/bacak takım içi 0 (`cakisma_urun.json`, `cakisma_KL.json`); kol katlı 620 → 645 ve KL-11 katlı 2. delik düzeltildi; SD-KL-01/02/11/12/13 resimleri (Kerem kontrolü bekliyor); STEP YOK |
| **V2 rev B + SD-DK-03A/B + X (□50/44/38×2,5) + kol □40/35 + bacak — a1.9, 2026-12-04 (Emre, CAD ürün montajı TASLAK)** | — (Deniz; R-15/R-17/R-20/R-21 açık) | — (Deniz) | **67,6** (tek ünite katlı, CAD: 232 × 261 × 1117 mm, X + bacaklar + kol + başlık + pençe dahil; pençe hariç 232 × 261 × 1063 = 64,4) | **1117** (pençe z −54 … başlık duvarı z 1063; pençe hariç 1063) | **55,3** (CAD: dikme grupları 12,42 + iç borular 7,62 + dikme pimleri 0,70 + başlıklar 3,84 + X 13,66 + bacaklar 12,35 + kol 2,26 + pençe 2,44 TAHMİN; + kol uç/düğüm pimleri 0,18 TAHMİN → ≈ 55,5) | — | — | — | Çakışma: kısa uç 3 poz 0, ürün H1000/H1750 + katlı 0 (`cad/cikti/V2/revB/cakisma_urun.json`); DK-03 ve X ÇİZİM (Kerem), ürün montajı TASLAK; STEP YOK |
| V2 (v1.3, D70: dikme 70×2,0/65×2,0 Ø14; X+bacak 50×2,5/3; kol 40×1,5/2; Ø10; X kulak z50/tepe−30) | 2,26 (Yatay kol 1, LC-K1b, H1750) | S_b 3,46 (Dikme B1, LC-F3) / λ_cr 8,07 (LC-K4) | 43,7 (tel kafes); dikmeler A+B CAD-taslak 46,1 (60'lık dikme, Emre) | 1020 | **47,18** (ek parçalar TAHMİN) | 19 adım, ≈ 8–10 dk/set (TAHMİN, `docs/kurulum-senaryosu.md`) | 44 | 280 €/set (TAHMİN) | **RED (detay)**: çerçeve şartları sağlanıyor, izinli 750 kg tüm H (GEÇİCİ); SD-BK-02 boru yüzü S 0,94, X kol-2 krankı α 1,36, dikme pimi P8 0,998, pençe 17 < 18,3 kN |
| **V2 rev B (v1.4 / a1.8, 2026-12-03, Deniz doğrulaması: dikme 70/65 Ø16, manşon SD-BK-03, kaçık çatal SD-BK-05, e_x 52 dahil)** | **2,257** (yatay kol 1, LC-K1b, eğilme; script "basınçlı" 0,754 yapay — eşik hatası, Deniz) | **S_b 3,38** (dikme B1, LC-F3) / λ_cr **8,07** (LC-K4); detay min: manşon X yüzü 2,15, BK-05 manşon +x 2,17, P8 1,109 (servis ≥ 1) | **≥ 57,0** (yalnız dikmeler A+B, CAD rev B; ürün katlı zarfı yok) | 1000 (CAD dikme) | **51,96** (Deniz: CAD dikme grupları %63 + BOM boruları + TAHMİN pençe 1,8 / DK-03 0,94; Ayşe Y-3 dahil); pençe CAD 2 × 1,221 ile **≈ 52,6** (köşe lamı + SD-AY-03 hariç, TAHMİN) | değişmedi (19 adım, 8–10 dk TAHMİN) | 48 (çeşit −1: SD-BK-04 → SD-BK-03-1 ortak) | — | Detaylar **GEÇER (el hesabı)**; onay test 6 (1:1 kulak) / FEA + Ayşe denetimi bekliyor; izinli 750 kg tüm H (GEÇİCİ); pençe modeli taslak (takviyesiz büküm RED → köşe lamı zorunlu); teleskop min boşluk ≈ 0,02 mm riski |
| V2 (v1.4 / a1.7, 2026-12-02, Kerem: dikme 70/65 Ø16, manşonlu kulak SD-BK-03/04, kaçık çatal SD-BK-05) | 2,26 (değişmedi; kaçıklık momenti eklenmedi — Deniz) | 3,46 / 8,07 (değişmedi, TAHMİN) | **≥ 57,0** (yalnız dikmeler A+B, CAD rev B: 227×251×1000; X + kollar dahil ürün zarfı yok) | 1000 (CAD dikme) / 1020 (tel kafes) | **≈ 50** (TAHMİN: 47,18 + dikme grupları CAD farkı 2,7 + BOM ek parça düzeltmesi 0,45, Ayşe) | değişmedi | 44 + 4 (BK-03 ×2, BK-04, BK-05) | — | Detay RED'ler el hesabıyla kapandı (manşon ≈ 2,7/3,9, P8 ≈ 1,14, krank yok) — **Deniz doğrulaması + T-14.6/6 testi bekliyor**; teleskop min boşluk ≈ 0,02 mm riski |
| V2 (v1.3, satır C: LC-K1b + LC-K4 kaza sınıfı) | — | — | — | — | ≈ 35 (TAHMİN: 60 dikme taraması 32,4 + dikme 70) | — | — | — | Sami "forklift hata sınıfı" kararının bedeli: ≈ −12 kg |
| V2 (v1.3, φ_K 6,3 / 10,3) | K3a oranı 0,66 / 0,40 | — | — | — | yarın (TAHMİN ≈ 52 / ≥ 60) | — | — | — | φ_K ölçülmeden karar verilemez |

## ÖNCEKİ — şartname v1.2 yöntemi (2026-11-29, 03:28; `analiz/sonuclar/v12_ozet.md`)
Yöntem: §13 (2. mertebe elastik, e0 = L/200 + n−1 teleskop eklem kırığı, tolerans dahil boşluk, t − 0,04; pim P1–P10; dikme delikleri 125 mm adım; S6 pim seti Ø14 + Ø10; hG(H); LC2u, LC7b, LC8). Emniyet = yük çarpanı α. **Yeniden denetim bekliyor** (Kalite Denetçi, sonraki vardiya). "Onaylı" değil.

| Varyant | Min. emniyet katsayısı (akma) | Burkulma emniyeti | Katlanmış hacim (L) | Katlanmış en uzun boy (mm) | Ünite ağırlığı (kg) | Kurulum adımı | Parça sayısı | Kaba maliyet (€, 1.000 adet) | Durum |
|---|---|---|---|---|---|---|---|---|---|
| V2 (v1.2 kesitleri) | 3,23 (Dikme A1, H1750) | S_b 3,23 / λ_cr 10,17 | 37.6 (tel kafes) | 1010 | 34,24 (ek parçalar TAHMİN) | 21 pim (TAHMİN) | 44 | 238 €/set (TAHMİN) | **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,47 < 1). Kurulum sırası/ankraj kararı gerekli |
| V3 (v1.2 kesitleri) | 3,26 (Dikme A1, H1750) | S_b 3,26 / λ_cr 10,67 | 27.7 (tel kafes) | 743 | 40,25 (ek parçalar TAHMİN) | 27 pim (TAHMİN) | 56 | 277 €/set (TAHMİN) | **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,56 < 1). Kurulum sırası/ankraj kararı gerekli |
| V4 (v1.2 kesitleri) | 2,34 (X gergi 1a, H1750) | S_b 3,00 / λ_cr 10,17 | 28.2 (tel kafes) | 1010 | 29,20 (ek parçalar TAHMİN) | 16 pim (TAHMİN) | 38 | 247 €/set (TAHMİN) | **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,40 < 1). Kurulum sırası/ankraj kararı gerekli |

| | V2 | V3 | V4 |
|---|---|---|---|
| Kesitler | dikme 60×2,0/2 Ø14; X 50×1,5/3; bacak 50×1,5/3; kol 30×1,5/2; Ø10 | dikme 60×2,0/3 Ø14; X 50×2,0/4; bacak 50×2,0/4; kol 30×1,5/2; Ø10 | dikme 60×2,0/2 Ø14; Ø8 halat X (TAHMİN); üst başlık 30×1,5; bacak 50×1,5/3; Ø10 |
| Etiket (GEÇİCİ, ankraj doğrulanmadı) | 750 kg tüm H (m* H1750 = 808) | 750 kg (m* 815) | 750 kg (m* 750, **pay yok**) |
| ΣF_T,izin (bağlama, H1750) | 48,3 kN | 48,3 kN | 46,6 kN |
| Ortak | ayak kalkma −8,76 kN → AK1 pençesi zorunlu; LC7b ankrajsız kurulumda devrilme (0,47 / 0,56 / 0,40) | | |

Duyarlılık: bacak alt bağlantısı 150 → 75 mm ile V2'de dikme 55×2,0'a iner (−1,2 kg), V4'te yetmez (`duyarlilik_v12_zdiyag.csv`).

---
## ARŞİV — v1.1 yöntemi (denetimde RED, yalnız tarihçe için)
| Varyant | Min. emniyet katsayısı (akma) | Burkulma emniyeti | Katlanmış hacim (L) | Katlanmış en uzun boy (mm) | Ünite ağırlığı (kg) | Kurulum adımı | Parça sayısı | Kaba maliyet (€, 1.000 adet) | Durum |
|---|---|---|---|---|---|---|---|---|---|
| V1 — V1 topolojisi, şartname v1 kesitleri | **0,44** (X çapraz, LC6H) | **2,12** | 23,6 | 990 | 21,1 | ~17 pim (TAHMİN) | 37 | 181 €/set (TAHMİN) | **RED** |
| V2 — chevron, 2 kademeli dikme (seçenek A) | 2,23 (X çapraz, LC6H y) | 3,37 | 25,9 | 995 | **23,7** | 21 pim (TAHMİN) | 44 | 204 €/set (TAHMİN) | **Denetim: RED** (B1 pim, B2 kusur, B3 etiket). 12 kg: sağlamıyor. |
| V3 — chevron, 3 kademeli dikme (seçenek B) | 2,07 (X çapraz, LC6H y) | 3,89 | **20,6** | **733** | 25,7 | 27 pim (TAHMİN) | 56 | 230 €/set (TAHMİN) | Analiz: uygun. 12 kg: **sağlamıyor**. **Denetim: RED** (B1, B2: X SF_y 1,32). Bacak kapalıyken dikmeden 5 mm taşıyor. |
| V4 — chevron, 2 kademeli dikme, Ø8 halat X + diz mafsallı üst başlık | 2,14 (Dikme A1, LC6H y) | 4,01 | 21,6 | 995 | 22,2 | 16 pim (3 kalıcı) + 2 halat stopu (TAHMİN) | 38 | 224 €/set (TAHMİN) | Düzeltme öncesi analiz: uygun; ancak B1 pim bulgusu V4'te de var → **denetlenmedi, koşullu RED**. Halat değerleri TAHMİN; tepe ötelemesi 12,8 mm. |

## Kesitler (□ b×t mm, S350GD; kademeler 5 mm küçülerek iç içe; bindirme 150 mm)
| Varyant | Dikme | X çapraz | Yatay kol | Bacak / diyagonal | Kademe pimi | Uç pimi |
|---|---|---|---|---|---|---|
| V1 | 40×2,0 / 2 kademe | 30×1,5 / 3 | 40×2,0 / 2 | 35×1,5 / 3 (1 adet) | Ø10 | Ø12 |
| V2 | 45×2,0 / 2 | 35×1,25 / 3 | 30×1,5 / 2 (*) | 40×1,25 / 3 (2 bacak) | dikme Ø14, X ve kol Ø8, bacak Ø10 | Ø12 |
| V3 | 45×2,0 / 3 | 40×1,25 / 4 | 30×1,5 / 2 (*) | 45×1,25 / 4 (2 bacak) | dikme Ø14, X ve kol Ø8, bacak Ø10 | Ø12 |
| V4 | 45×2,0 / 2 | Ø8 halat (TAHMİN) + üst başlık 30×1,5 | 30×1,5 / 2 (*) | 40×1,25 / 3 (2 bacak) | dikme Ø14, kol Ø8, bacak Ø10 | Ø12 |

(*) Tarama 25×1,0 buldu. Kolun üstüne forkliftle palet konduğu için ezilme ve darbeye karşı pratik alt sınır 30×1,5 alındı (TAHMİN).

## Yükseklik kademesine göre izinli üst yük (kg; φ = 2,0 ve 0,8 g dahil; LC'lerin en kötüsü)
| H (mm) | 1000 | 1125 | 1250 | 1375 | 1500 | 1625 | 1750 |
|---|---|---|---|---|---|---|---|
| Renk | beyaz | sarı | turuncu | kırmızı | mavi | yeşil | siyah |
| V1 | 325 | 325 | 325 | 325 | 325 | 325 | 164 |
| V2 | 1049 | 1043 | 1027 | 983 | 942 | 904 | **837** |
| V3 | 1017 | 1004 | 986 | 963 | 936 | 904 | **777** |
| V4 | 932 | 931 | 926 | 900 | 869 | 837 | **802** |
**Geçersiz (denetim B3):** bu değerler doğrusal ölçeklemeyle bulundu; gerçek kütleyle V2 837 kg'da SF 1,83, V3 777 kg'da 1,94. Etiket en çok 750 kg ve her kademe bisection ile yeniden hesaplanacak.

## Ortak bulgular (V2, V3)
- Ayak kalkma kuvveti −8,55 kN (LC6H): ayak, alt palete AK1 pençesiyle ankrajlanmalı (sartname §6A). Ayak yatay kuvveti ≤ 1,95 kN.
- Tepe yatay ötelemesi ≤ 1,8 mm (yarı rijit pim boşlukları dahil değil; gerçek değer daha büyük olur, TAHMİN).
- Belirleyici durum: yanal 0,8 g + eksantrik yük (LC6H y). Kısa uç X çaprazları (burkulma + kusur) ve dikme kademe pimi ezilmesi (Ø14) kütleyi belirliyor.

## Tarama (2. vardiya, `analiz/sonuclar/tarama_*.json`) — 12 kg'a ne kadar yaklaşılabiliyor?
Ünite kütleleri AK1 pençesi (+1,5 kg TAHMİN) dahil; geometri kütlesi.
| Taban | Senaryo | kg | Katlanmış (mm) | Not |
|---|---|---|---|---|
| T-V1 | V1 topolojisi, kesit optimizasyonu | 24,7+ | 1000 | **Uygun çözüm yok** (yatay kol en büyük adayda bile yetmiyor) → V1 topolojisi elendi |
| T-K2 | chevron, S350, bindirme 100/150/200 | 23,2 / 22,4 / 24,6 | 970 / 995 / 1020 | Bindirme 150 en hafif |
| T-K2 | + S550GD (EN 10346) | 20,3 | 995 | −2,1 kg; dikme 45×1,5, pim Ø12 |
| T-K2 | + palet yönü etiketle sabit (y'de 0,5 g) | 20,4 | 1000 | −2,0 kg |
| T-K2 | + S550GD + yön sabit | **18,7** | 995 | En iyi senaryo, hâlâ 12 kg'ın %56 üstünde |
| T-K2O | tapa pimli (oturmalı) kademe | 22,6 | 990 | Kazanç yok (deliksiz iç boru daha ağır) |
| T-K3 | 3 kademeli dikme, S350 / S550 | 24,1 / 22,3 | 733 | Kompakt; +1,7 kg |
| T-K3G | kısa uçta zincir gergi X, üst başlık yok | — | — | Mekanizma (kısa uçta üst başlık yok) |
| T-K2G | V4: zincir G80 Ø6 X + diz mafsallı üst başlık 30×1,5 | 23,1 / 21,2 (S550) | 995 (21,0 L) | Zincir ağır (0,8 kg/m), kütle kazancı yok |
| T-K2H | V4: halat Ø8 X + üst başlık (halat değerleri TAHMİN) | **21,3** | 995 (**21,0 L**) | V2'ye göre −1,1 kg ve −4,9 L. Ancak boy ayarı (H'ye göre halat boyu) için mekanizma gerekiyor |
| T-K2H | + S550GD + yön sabit | **18,3** | 995 | En hafif bulunan çözüm |

Sonuç: **12 kg, mevcut yük varsayımları (φ = 2,0, iki yönde 0,8 g, SF 2/3) ve çelik boruyla bu topolojide ulaşılamıyor.** En iyi senaryo 18,3 kg (V4 halat + S550GD + yön sabit). Kütlenin büyük kalemleri: dikmeler (≈ 8,8 kg, kademe pimi ezilmesi ve yanal yükteki devirme), ek parçalar (≈ 4,0 kg TAHMİN, AK1 pençesi dahil), bacaklar (≈ 4,4 kg). Kalan kaldıraçlar: yük varsayımları ([SAMİ KARARI]), dikmede pim yatağı burcu, alüminyum (değerlendirilmedi).
