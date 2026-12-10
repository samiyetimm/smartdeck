# DD-L8 v0.2 / v0.2a — CAD-K60 çerçeve, UB kulak, lama ucu, devrilme, CalculiX FEA (orta ek + bilezik) — Deniz Arslan, 2026-12-10

**Durum:** ONAYSIZ (Ayşe denetimi yok). Hesaplar fiziksel testin yerini tutmaz. Ölçüt (CLAUDE.md, §13): statik S ≥ 2,0, burkulma S ≥ 3,0.
**Geometri kaynağı:** Emre BİLGİ 12-10 (v0.2, commit c2134c2) ve v0.2a (K-68, 73ee364: bilezikte L-levha iç duvarı + 2 × Ø10 eksen y). Kararlar: K-64 (4 kademe), K-66…K-69 (Kerem).

| Script | Çıktı |
|---|---|
| `analiz/ddl8_v02.py` (çerçeve + el hesapları) | `analiz/sonuclar/ddl8_v02.json` |
| `analiz/ddl8_fea_yuk.py v02` (FEA yükleri, çerçeveden) | `analiz/sonuclar/fea/ddl8_fea_yuk_v02.json` |
| `analiz/ddl8_fea_ek.py` + `analiz/fea_ortak.py` | `analiz/sonuclar/fea/ddl8_fea_ek_kaba.json`, `ddl8_fea_ek_orta.json` |
| `analiz/ddl8_fea_bilezik.py` | `analiz/sonuclar/fea/ddl8_fea_bilezik_v02_kaba.json`, `ddl8_fea_bilezik_v02a.json`, `ddl8_fea_bilezik_v02a_pp.json`, `ddl8_fea_bilezik_v02_pp.json` (bölge istatistikleri) |

## 1. Çerçeve: CAD-K60 v0.2 (t8, 750 kg, 36 LC/kademe) — **GEÇER**
Geometri: X alt düğümü kısa (−8,5; 84; −25) / uzun (82; −7,5; −25) → e 71,05 / 70,05 mm. X üst düğümü kısa (−8,5; 84; H−45) bilezik dili / uzun (82; −4; H−45) ped kulağı. UB-01/02 yatay pimli kulak (−7; 130 / 128; −6; H−29,5). KK artık L60×40×4. Mesnet GEOM_CAD ile aynı (zemin z −144 düşey, z −27 yanal + burulma). PyNite ↔ numpy ΔN ≤ 9e-4.

| H | S_b dikme (≥ 3,0) | Belirleyici | λ_sis (≥ 3,0) | S_vM burulma dahil | Lama | Basma BU | Kiriş KK | Bilezik pimi | Kalkma (kN) | Hüküm |
|---|---|---|---|---|---|---|---|---|---|---|
| 1000 | **3,42** | K1b uç y+, DA0 z 955…1000 | 8,8 | 3,05 | 4,01 | 7,67 | 6,72 | 13,7 | 7,11 | GEÇER |
| 1250 | **4,03** | K1a z400 y−, DA0_400 | 7,2 | 3,06 | 3,63 | 6,94 | 5,74 | 13,7 | 8,33 | GEÇER |
| 1500 | **3,72** | K1a z400 y− | 6,1 | 3,07 | 3,27 | 6,29 | 4,99 | 13,7 | 9,54 | GEÇER |
| 1750 | **3,50** | K1a z400 y− | 5,2 | **3,00** (K4y) | **2,96** | 5,72 | 4,34 | 13,7 | **10,75** | GEÇER |

- **Model düzeltmesi (λ_sis):** v0.2'de KK/BU uçları 116 mm'lik rijit ofset kollarına bağlanınca λ_sis 2,42'ye düştü. Neden: burkulma özdeğerinde rijit bağların (R*) geometrik rijitliği de toplanıyordu (çift sayım: uçtaki kuvvetin yön değişimi bağlı elemanın kendi Kg'sinde zaten var). `ddl8_cerceve.py` → `RIJIT_KG_YOK = True`. Düzeltmeden sonra H1750 K4y 5,18; mod hâlâ A0 kulak ucunda (gerçek mod, ≥ 3). Kerem K-67 (1) ile kabul. 12-09 sonuçlarına etkisi: λ_sis yalnız yükselir (o modellerde ofset kollar kısaydı); S_b değişmez (λ_dikme grubu ile).
- 12-09 CAD-K60 (e 70, v0.1) ile fark: H1750 3,31 → 3,50 (alt düğüm z −100 → −25: K4y momenti kısalan kolla azaldı, belirleyici K1a'ya geçti).

## 2. UB-01/02 yatay pimli kulak (İ-37 b) — Emre v0.2 (t4, e1 14) **RED** → K-67: t8 + e1 ≥ 20 **GEÇER**
N_KK 3,71 kN, N_BU 3,84 kN (zarf, 4 kademe). Pim Ø10 tek kesme, C45 f_ub 600 (TAHMİN), f_u 420 (muhafazakâr), γ_M2 1,25 dayanımda, ayrıca S ≥ 2.

| Kontrol | UB-01 t4 e1 14 | UB-02 t4 e1 14 | t8 / e1 20 (öneri) |
|---|---|---|---|
| Pim kesmesi (T3.4) | 6,09 | 5,89 | aynı |
| Ezilme (T3.4, k1 2,5, αb 0,44) | 3,98 | 3,85 | ↑ |
| T3.9 uç geometrisi a ≥ F/(2tf_y) + 2d0/3 | **1,31** | **1,26** | 5,79 / 5,60 |
| Plaka zayıf eksen eğilmesi, eklem rijit (M = N·11,5) | **0,77** | **0,74** | 2,55 / 2,47 |
| Profil eğilmesi, eklem mafsal (M = N·9,5, L60×40×4) | 11,2 | 10,9 | — |
| Net kesit / pim eğilmesi / kaynak a3 × 114 | 9,9 / 4,3 / 19,9 | 9,5 / 4,1 / 19,2 | — |
Karşı parça (bilezik dili / ped kulağı, t4, pim → uç 14) aynı T3.9 durumunda → e1 ≥ 20 (K-67 (2)).

## 3. X lama uçları (Ø10 tek kesme, e1 20, yan kenar e2 13,8 — Emre) **RED** → K-67 rev 2 çözümü **GEÇER**
| Lama | T (kN) | Ezilme | T3.9 yan | T3.9 uç | Pim kesme | Net | Hüküm |
|---|---|---|---|---|---|---|---|
| Kısa 40×3 (v0.2) | 9,33 | **1,34** | **1,12** | 1,72 | 2,43 | 3,15 | RED |
| Uzun 30×3 (v0.2) | 6,70 | **1,87** | **1,56** | 2,40 | 3,37 | 2,89 | RED |
| Kısa 40×3 + uç pulu t3 (t6 etkin, e2 13,8) — K-67 rev 2 | 9,33 | 2,70 | 2,26 | 3,47 | 2,43 | 6,33 | **GEÇER** |
| Uzun 30×5 tüm boy (e1 20, e2 15) — K-67 rev 2 | 6,70 | 3,63 | 3,24 | 4,0 | 2,43 | 4,85 | **GEÇER** |
| (bilgi) kısa t4 | 9,33 | 1,79 | 1,50 | 2,30 | | | RED |
Not: 30×5 lama çerçevede koşulmadı (rijitlik artışı lama kuvvetini ≤ birkaç % değiştirir, TAHMİN) → 12-11 doğrulama.

## 4. Ankrajsız devrilme (Kerem sorusu, K-65) — **ankrajsız çözüm YOK**
Rijit cisim, tek köşe başlığına yatay kuvvet, zeminden H + 204 kolu; karşı koyan üst yük W (merkez), set 2 × 52,88 kg, isteğe bağlı alt palet + alt yük 325 kg (yalnız set alt palete bağlıysa).
| Durum | H1000 S_dev (y / x) | H1750 S_dev (y / x) | +325 kg alt yük, H1750 (y / x) |
|---|---|---|---|
| LC-K4 (μW 3,68 kN), 750 kg | 0,76 / 1,14 | **0,47 / 0,70** | 0,64 / 0,97 |
| LC-K1b 1,0 kN tepe, 750 kg | 1,72 / 2,58 | 1,72 / 2,58 | 2,37 / 3,56 |
| LC-K1b 1,0 kN tepe, BOŞ set | **0,21 / 0,32** | 0,21 / 0,32 | 0,87 / 1,30 |
- Global (S = 1) kenar ankrajı H1750 y: 4,79 kN/kenar. Çerçeve (tek köşeye yığılma) kalkması 10,75 kN/köşe → S = 2 için **≥ 21,5 kN/köşe; K-61 22,2 kN geçerli** (Kerem K-67 (4)).
- LC-K4 şartnamede "Olası" (§14.4) → S ≥ 2 ve "devrilme yok". Alt yük karşı ağırlığı (ort. 300 kg) de yetmez (gereken ≈ 1,9 t, S_dev 1,5 için).

## 5. CalculiX FEA — orta katlanma eki SD-DD-01/02 (İ-38) — **RED (H1750 LC-K4y)**
**Model:** L80×8 keskin köşe, z 500…1000, bindirme z 680…800 (alt iç 4 mm, üst dış 4 mm), 4 × Ø10 pim (delik Ø10,5 dolu, iki parçaya bağlı). Omuzlar (z 680,5 / 799,5) 0,5 mm açık (muhafazakâr: eksenel kuvvet de pimden). C3D10. Alt uç z 500 ankastre; üst uç rijit gövde (ref. düğüm ağırlık merkezinde) ile çerçevenin z 740 kesit kuvvetleri (F, M; v0.2 çerçevesi, köşe A0'a dönüştürülmüş) üst uca taşınarak.
**Temas:** CCX yüzey-yüzey (98k yay) spooles hatası, düğüm-yüzey ≈ 1 dk/iterasyon (4 artım × ~10 iterasyon) → bu makinede (2 çekirdek, ≈ 6 GB) koşulamadı. Yerine **iki sınır model**: (A) temassız: bindirme yüzleri 0,02 mm açık, yük yalnız pimlerden (üst sınır gerilme; yüzlerde 0,29 mm girişim → fiziksel değil, muhafazakâr); (B) bağlı: bindirme yüzleri yapışık (alt sınır gerilme). Gerçek temas A ile B arasında.
**Değerlendirme:** "nominal" = ek bölgesi (z 640…840), pim deliği çevresi r ≤ 9,25 ve omuz köşeleri ± 4 mm dışı en büyük vM (tekil noktalar hariç). Pim yatağı tekil (bağlı pim) → ezilme el hesabıyla (bilezik_pim tarzı, S ≥ 5).

| LC (z 740 kesiti) | Ağ (h, düğüm) | Uzak alan vM (S) | A temassız vM nominal (S) | B bağlı vM nominal (S) | Hüküm |
|---|---|---|---|---|---|
| H1000 K1b y+ (M 0,73 kN·m) | kaba 3,0 / 105k | 70 (5,0) | 234 (**1,49**) | 120 (2,92) | şartlı |
| **H1750 K4y+ (M 0,51, T 0,19 kN·m)** | kaba 3,0 / 105k | 130 (2,69) | 304 (**1,15**) | 174 (2,02) | |
| **H1750 K4y+** | orta 2,5 / 152k / 138k | 134 (2,61) | 309 (**1,13**) | 179 (**1,96**) | **RED** |
| H1000 K1b x+ | kaba 3,0 | 69 (5,1) | 214 (**1,64**) | 112 (3,12) | şartlı |
- **Ağ yakınsaması (K4y):** nominal A 304 → 309 (+%1,6), B 174 → 179 (+%2,8), uzak 130 → 134 → yakınsadı. Pim yatağı ve omuz köşesi tepe değerleri ağla büyüyor (1848 → 2323) → tekil, değerlendirmeye alınmadı.
- **Kök neden:** bindirme ucunda tek 4 mm yarım kesit bütün momenti taşıyor → S_ek ≈ S_uzak / 2 (A modelinde 2,6 → 1,13). Bağlı (en iyimser) modelde bile H1750 K4y 1,96 < 2,0 → **orta ek H1750'de RED; H1000 K1b şartlı (A 1,49 – B 2,92).** 12-09 TAHMİN'i (1,7–2,2) A için fazla iyimserdi.
- Seçenekler (Kerem K-69 (2) sırası): (b) çerçevede M(z) taraması z 600…900 (K4y/K1b), katlı ≤ 1150 içinde ek konumu; (a) ek bölgesinde yerel t10 (5 + 5) → kısa uçta zarf 14,5 → 16, uzun kenarda 12 > 11 → Sami. Her durumda **T-DD5 4 nokta eğilme testi** prototip onay şartı.

## 6. CalculiX FEA — oturak bileziği SD-DD-04 + ped (İ-42)
**Model:** dikme L z 1400…1810 (H1750 konumu, bilezik altından 165 mm), S-levha ve (v0.2a) L-levha delik kolonu K-64, bilezik C (dış t3, iç t2,5, gövde t3, yarık x −10,5…−7 z H−85…H−10), ped t10 80×80 + uzantı x 69,5…142, bilezik dili (x −7…−3, y 74…144), ped kulağı (y −6…−2, x 70…142), pimler bağlı. Yükler çerçeveden (v0.2): ped üst yüzü (F + z H+60 kolundan moment, doğrusal dağılım), delik yüzeylerine X lama ve UB kuvvetleri. z 1400 ankastre. C3D10.
**Duvar ↔ S-levha 0,5 mm boşluk:** "serbest" (boşluk açık) modelde bilezik pim ekseni etrafında mekanizma verdi (u 58 mm) → fiziksel değil, atıldı. Rapor "bağlı" modelden (duvarlar S-/L-levhaya yapışık = boşluk kapanmış hâl, en rijit sınır).

### 6.1 v0.2 (Emre c2134c2) — **RED**
| LC (köşe A0) | u_max (mm, yer) | Ped içi vM p99 / max | S-duvarı (iç) p99 / max | Dikme bilezik altı p99 / max | Hüküm |
|---|---|---|---|---|---|
| H1000 K4x+ | **11,6** (kulak ucu x 142) | 426 / 818 | 196 / 462 | 72 / 93 | RED |
| H1000 K4y+ | 3,3 | 149 / 314 | 84 / 91 | 116 / 164 | şartlı |
| H1750 K4y− | **7,3** | 234 / 456 | 139 / 317 | 134 / 161 | RED |
| H1750 K2b x+ | **9,3** | 259 / 537 | 182 / 440 | 36 / 38 | RED |
Kök neden: ped bileziğe yalnız iç duvar üstü şeridiyle (2,5 × 76 mm) bağlı → y ekseni etrafında mafsal. K2b 6,6 kN × 46 mm = 0,30 kN·m; K4x ped +3,68 / UB-02 −3,65 kN çifti 0,33 kN·m. Şerit W_pl 119 mm³ → M_pl 42 N·m (S 0,14). → Emre'ye öneri (A): L-levha iç duvarı + 2 pim → **K-68 / v0.2a.**

### 6.2 v0.2a (Emre 73ee364, L biçimli iç kovan) — kovan/duvar/dikme **GEÇER**, ped uzantısı kökü **RED (K4x)**
| LC | u_max (mm) | Ped ana (x < 69) p95 / p99 | **Ped uzantısı (x > 69,5) p95 / p99** | S-duvarı p99 | L-duvarı p99 | Dil p99 | Kulak p99 | Dikme bilezik altı p99 / max | Hüküm |
|---|---|---|---|---|---|---|---|---|---|
| H1000 K4x+ | 2,5 | 140 / 325 | **341 / 522** | 43 | 61 | – | 135 | 70 / 93 | **RED** (uzantı kökü) |
| H1000 K4y+ | 2,6 | 96 / 135 | 120 / 165 | 73 | 69 | 65 | 30 | 110 / 153 | GEÇER (p99 S 2,1) |
| H1750 K4y− | 2,6 | 71 / 164 | 162 / **234** | 70 | 71 | 105 | 44 | 126 / 152 | sınırda (p99 S 1,50) |
| H1750 K2b x+ | 1,0 | 115 / 188 | 132 / 213 | 22 | 48 | 21 | 44 | 37 / 49 | sınırda (p99 S 1,64) |
- **L iç kovan çalışıyor:** ped kulak ucu yer değiştirmesi 11,6 → 2,5 mm; duvar gerilmeleri 440 → ≤ 85 MPa (S ≥ 4); dikme S-levhası bilezik altında ≤ 153 MPa (S ≥ 2,3, burulma + eğilme dahil; çerçevenin S_vM 3,0'ı ile tutarlı, FEA yerel ped ve pim etkisini de içeriyor).
- **Kalan zayıf nokta: ped uzantısı kökü (x ≈ 69, L-levha ucu).** L iç duvarı x 69'da bitiyor, ped kulağı (gövde) x 70'te başlıyor ve y −6…−2 düzleminde: x 69…70 arasında gövde yok → K4x M_y ≈ 0,33 kN·m yalnız ped levhasından (≈ 83 × 10) geçiyor: el hesabı σ ≈ 239 MPa (S 1,46), FEA p95 341 MPa.
  - **Öneri (Emre'ye):** (i) L iç duvarını x 69'dan kulak boyunca x 142'ye uzat ve kulakla birleştir (y −6…0, t6 sürekli gövde; L-levha x 69'da bittiği için kayma engeli yok, palet zarfı dışında) → T kesit sürekliliği, el hesabı S > 4 (TAHMİN). (ii) Ped t10 → t18 (alt yüz H−18 ≥ yük zarfı H−20, pay 2) → W × 3,2 → σ ≈ 74 MPa (S ≈ 4,7).
- Tekil noktalar (bağlı duvar uçları, ped–duvar iç köşeleri, x 69 / y 74,5 / z H−10) 1000–6000 MPa gösteriyor; ağla büyüyor, değerlendirme dışı. Gerçek kaynak köşesi detayı (pah, kök) imalat resmiyle FEA'da ayrıca bakılmalı.
- **Ağ yakınsaması (v0.2a, K4x, belirleyici):** kaba h 4,2 (141k düğüm) → ince h 3,8 (174k): ped uzantısı p95 341 → 345, p99 522 → 532 (+%2); u_max 2,46 → 2,47; S-duvarı p99 43 → 43; dikme bilezik altı p99 70 → 69 → yakınsadı. Tekil tepe (x 69, z H−10) 6223 → 6261 (tekil, dışarıda).

### 6.3 v0.2b (Emre 643e9cd: kulak y −6…0 t6 + x 69…70 köprü → x 0…142 sürekli düşey gövde) — **GEÇER (nominal)**
| LC | u_max (mm) | Ped ana p99 | Ped uzantısı p95 / p99 | Kulak p99 | Dil p99 | Gövde p99 | S-/L-duvarı p99 | Dikme bilezik altı p99 / max | min S (p99) |
|---|---|---|---|---|---|---|---|---|---|
| H1000 K4x+ (kaba / ince) | 1,55 / 1,55 | 35 / 34 | 26 / 44 → 25 / 42 | 58 / 57 | 10 | 29 / 28 | 42 / 46 | 68 / 91 → 67 / 89 | 3,9 |
| H1000 K4y+ | 2,64 | 113 | 58 / 90 | 49 | 66 | **163** | 73 / 69 | 110 / 154 | **2,15** (gövde) |
| H1750 K4y− | 2,65 | 81 | 39 / 60 | 19 | 105 | 141 | 70 / 70 | 126 / 151 | 2,48 |
| H1750 K2b x+ | 0,46 | 73 | 46 / 66 | 70 | 18 | 76 | 17 / 28 | 37 / 49 | 4,6 |
- Ped uzantısı kökü 522 → 44 MPa (p99, K4x): sürekli gövde sorunu çözdü. Ağ kaba 4,2 → ince 3,8 (K4x): bütün bölgelerde ≤ %5 fark → yakınsadı.
- En düşük nominal S: gövde (y 71,5…74,5) p99 163 MPa → **S 2,15** (H1000 K4y+); dikme bilezik altı max 154 → S 2,27. **Hüküm: bilezik + ped + kulak v0.2b statikte GEÇER (bağlı-duvar sınır modeli).**
- Tekil nokta: ped–gövde–iç duvar köşesi (−2,8; 74,5; H−10) 338–908 MPa (ağla büyüyen keskin köşe) → kaynak detayı (köşe dikişi, pah, kök) teknik resimde; yorulma/darbe için T-DD4'te gerinim pulu bu köşeye.

## 7. Açık riskler
1. Orta ek H1750 RED (K4y); H1000 şartlı → K-69 (b)/(a), T-DD5.
2. ~~Ped uzantısı kökü (v0.2a) K4x RED~~ → v0.2b ile çözüldü (S ≥ 2,15); ped–gövde köşesi kaynak detayı açık.
3. Temaslı FEA bu makinede koşulamıyor (bellek/süre) → bilezik ve ek sonuçları iki sınır modelle; test şart.
4. Ankraj ≥ 22,2 kN/köşe, ankrajsız devrilme RED (K-65, Sami kararı).
5. Uzun lama 30×5 ve kulak t8 çerçevede koşulmadı (12-11).
6. Bilezik ↔ S-levha 0,5 mm boşluk: ilk 0,5 mm'de bilezik pim ekseni çevresinde döner (serbest model mekanizması) → pim yatağında darbe/aşınma; T-DD4'te ölçülmeli.

## 8. Test önerisi (Ayşe)
- **T-DD4 (güncel):** bilezik + ped + kulak, H1750 konumu. (a) Ped merkezine 2 × 6,6 kN düşey (K2b), (b) ped üstünde +x 2 × 3,68 kN (z H+60) ile UB-02 kulağında −x 2 × 3,65 kN birlikte (K4x). Ölçüm: ped kulak ucu yer değiştirmesi (FEA 2,5 mm / v0.2a), kalıcı şekil değiştirme, ped uzantısı kökünde gerinim pulu.
- **T-DD5:** orta ek, 4 nokta eğilme, M ≥ 2 × 0,73 kN·m (K1b) ve burulma 2 × 0,19 kN·m; ek ile tam L karşılaştırması.
- **T-DD6:** kavrama/ankraj çekme ≥ 22,2 kN (K-61).
