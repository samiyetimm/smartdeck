# Senkron teleskopik ünite — kaba yapısal fizibilite (Deniz Arslan, 2026-12-11)

Script: `analiz/konsept_senkron.py` (`alt`, `konsept`, `diger`, `hepsi`) → `analiz/sonuclar/konsept_senkron.json`.
Yöntem: şartname §13 (kusurlu 2. mertebe kapalı form 13.1.4, e0 = L/200 + teleskop kırığı 0,248·θ·L, δ_max = 1,5 + 0,2·t,
S_b = α ≥ 3,0, statik/K1a/F3 S_y ≥ 2,0, λ_cr,sis ≥ 3,0), yükler §14.1/14.2/14.4 (K3a φ_K 3,65 × eksantriklik 1,70; K2b; K2c;
K4 μW = 3,7 kN tek başlığa z = H + 60; K1a 2,5 kN z 400; F3 1,84 kN H/2; F1 0,25 g). 750 kg, H1000–H1750.
Durum: KABA (konsept). Bütün ek-parça kütleleri, geometri ölçüleri ve Al değerleri TAHMİN; FEA yok; fiziksel test yerini tutmaz.

## 1. ≤ 25 kg alt sınırı (kapalı form, eleman bazında en hafif kesit)

Ünite = 2 teleskop dikme (2 kademe, boru 1100, L_ov ≥ 150) + 2 teleskop X + 1 yatay kol (sabit) + 1 teleskop çapraz kol.
Ek parçalar M_EK (başlık, ayak/pençe, mandallar, senkron bağlantı, pimler): çelik 5,0 / Al 3,8 kg (TAHMİN).
Min et: çelik 1,5, Al 2,0 (TAHMİN). Senaryo **iyimser**: X kesişimi pimli (L_cr = L/2) + kısa uç traversi (K4y iki çapraza);
**kötümser**: X tek çapraz tam boy, +1 kg.

Ünite kütlesi alt sınırı (kg), iyimser – kötümser:

| Malzeme | H | 250 kg | 375 | 500 | 625 | 750 kg |
|---|---|---|---|---|---|---|
| S350GD | 1000 | 22,2–24,2 | 22,5–24,5 | 22,7–25,8 | 23,1–26,2 | 25,3–28,4 |
| S350GD | 1250 | 23,2–25,3 | 23,8–26,8 | 24,3–28,4 | 25,3–28,4 | 25,9–29,9 |
| S350GD | 1500 | 25,4–28,5 | 27,0–30,1 | 27,5–31,5 | 27,5–31,6 | 29,9–34,4 |
| S350GD | 1750 | 28,2–31,3 | 28,7–32,8 | 28,7–33,9 | 30,3–35,5 | **30,9–36,0** |
| 6082-T6 | 1000 | 12,6–14,6 | 12,9–14,8 | 13,4–15,3 | 13,6–15,6 | 14,2–16,6 |
| 6082-T6 | 1250 | 13,5–15,4 | 14,0–15,9 | 14,2–16,6 | 14,4–16,9 | 14,9–17,3 |
| 6082-T6 | 1500 | 14,6–16,5 | 14,8–17,2 | 15,5–17,9 | 16,0–19,2 | 16,3–20,1 |
| 6082-T6 | 1750 | 14,8–17,2 | 15,5–18,8 | 17,4–21,3 | 17,9–21,9 | **18,9–22,9** |
| 6082-T6 kaynaklı (HAZ 125, β ≤ 18) | 1750 | 15,9–18,4 | 17,1–20,4 | 17,4–21,3 | 17,9–22,2 | **19,9–24,9** |

Sonuç:
- **Çelik S350GD: 750 kg @ H1750'de ≤ 25 kg MÜMKÜN DEĞİL** (alt sınır 30,9 kg). Çelikte ≤ 25 kg yalnız H1000 ≤ 625 kg (iyimser)
  / ≤ 375 kg (kötümser), H1250 ≤ 500 kg (iyimser). H ≥ 1500'de hiçbir yükte değil. Dikmeler tek başına 2 × 6,8 = 13,5 kg.
- **Al 6082-T6: 750 kg @ H1750'de alt sınır 18,9–22,9 kg (kaynaklı 19,9–24,9) → kağıt üstünde mümkün**, pay 0–6 kg.
- Belirleyici LC'ler: dikme F3 (direk, S_y ≥ 2) ve K4y (3,7 kN → dikmeye +8,8 kN eksenel + 60 mm başlık kaçıklığı);
  X ve kollar K4 (μW). K3a (11,4 kN/köşe) kapalı kutu dikmede belirleyici değil.
- Al kesitleri (750 / H1750): dikme dış □65×3 / iç □58×3 (4,2 kg/adet), X □35×2 (iyimser) … □55×2,5 (kötümser),
  çapraz kol □55×2,5, yatay kol □35×2.

### 1.1 Zarf 16/11 teleskop L (R0) — 12-09 sonucu + bu gece
| Kesit (iç içe L, çelik) | S_b H1000 / 1250 / 1500 / 1750 | dikme kg | Hüküm |
|---|---|---|---|
| L60×4 / L52×4 (Emre 12-11 (a)/(c)) | 1,02 / 0,91 / 0,85 / 0,80 | ≈ 8,0 | RED |
| L100×5 (tasarım zarfı 16/11) | 2,30 / 2,06 / 1,92 / 1,83 | 16,2 | RED |
| L100×6 (mutlak 19/13) | 3,71 / 3,32 / 3,09 / 2,94 | 19,4 | H ≤ 1500 GEÇER, ünite > 25 kg |
Belirleyici LC-K1a (açık L eğilmesi). **500 kg ile yeniden koşuldu: S_b birebir aynı** (K1a yükten bağımsız) → yük düşürmek kazanç sağlamaz.

## 2. Konsept çerçeveleri (cerceve.py 3D set + özdeğer, 750 kg; oran = min α / gerekli α, ≥ 1 GEÇER)

Al kesit seti: dikme □65×3/□58×3, X □45×2, çapraz kol □55×2,5, yatay kol □35×2, travers □40×2 (6082-T6).
Çelik seti: dikme □60×1,75, X □35×1,5, çapraz kol □50×1,5, yatay □35×1,5, travers □40×1,5.

| Durum | H1000 oran / λ_min | H1750 oran / λ_min | En zayıf nokta (H1750) | Ünite kg (TAHMİN) | Hüküm |
|---|---|---|---|---|---|
| (a) Al □, kilitli X, travers, üçgen kol | 1,60 / 14,4 | **1,09 / 5,9** | dikme A1, K4x (α 3,28; M 0,30 kN·m) | **20,7** | GEÇER (kaba) |
| (a) Al □, X kesişimi pimsiz | 1,59 / 14,4 | 0,99 / 4,4 | dikme A2, K4y (α 2,97) | 20,7 | sınırda RED → kesişim pimi şart |
| (a) Al □, **serbest kayan X (mandalsız)** | 0,00 / 3,1 | **0,09 / 1,3** | travers/dikme portal, K4y M 3,35 kN·m | 20,7 | **RED** |
| (a) Al □, Emre yarım kollar (x 600 düğümü) | 0 / 0 | **0 / 0** | uzun kenar mekanizma | 20,7 | **RED** |
| (a) Çelik □60×1,75 | 1,46 / 20,0 | 1,04 / 8,2 | dikme A1, K1a y (S_y) | 33,6 | GEÇER ama > 25 kg |
| (a) Emre L60×4 iç içe (16/11) | — | — | §1.1: S_b 0,80 | — | RED |

Kerem sorusu, dikme uçta dışarıda (BX 1150 → 1270): oran 1,094 → 1,091, λ 5,91 → 5,88 → **etkisiz** (K4x dikme momenti başlık
kaçıklığından; uzun kenar açıklığı X/kol açılarını az değiştirir).

Bulgular:
1. **Serbest kayan (mandalsız) X taşıyıcı değildir.** X boyu kilitlenmezse kısa uç düzlemi travers + dikme portalına döner:
   K4y'de dikme/travers köşe momenti 3,35 kN·m, oran 0,09, λ 1,3 (< 3). Yanal stabilite için X'in boyu her kademede kilitli
   olmalı (her X'te mandal ya da X'i dikme mandalına bağlayan senkron kol). Ya da X yalnız-çekme lama ise iki çapraz da
   ön gerilmesiz kilitli boyda olmalı.
2. **Emre (a) kol düzeni (yatay kol A tepesinden, çapraz kol B altından, x 600'de birleşir) mekanizmadır:** iki çubuklu düğüm
   uzun kenar düzleminde x yükünü taşıyamaz (düğümde ΣF_z = 0 → çapraz kuvveti 0). Kollar dikme düğümlerinde üçgen kurmalı:
   yatay kol tepe–tepe, çapraz kol bir dikmenin altından öbürünün tepesine (ya da x 600 düğümü bir ara dikmeye bağlanır).
3. X kesişim pimi: Al seti H1750'de pimli 1,09, pimsiz 0,99 → pim şart (teleskop X'te pim, iki X'in de simetrik uzaması
   ile orta noktada kalır; mekanizma çiziminde kontrol edilmeli — Emre).
4. Model kabulleri: X uçları dikme eksenine bağlı (Emre (a)'daki y 70 / 730 kaçıklığı modelde YOK → ek dikme momenti,
   CAD gelince koşulacak), dikme tabanı mafsallı köşe kavrama, düğümler ideal; ünite kütlesi tüp + M_EK 3,8.

### 2.1 (b) Makas / pantograf (3 kat, lama 50×6 S350, pim-pim 811,5)
Kızak kuvveti (sanal iş) F = P·n·w/h; açı küçüldükçe büyür:

| H | açı | statik W/2: F_kızak / N_çubuk / S_b düzlem dışı (yarım–tam) | K2c 1,5W: F / N | K3a köşe çifti 18,1 kN: F / N |
|---|---|---|---|---|
| 1000 | 24° | 24,5 / 23,1 kN / 0,37–0,11 | 73,5 / 69,3 | 120,6 / 113,7 |
| 1250 | 31° | 18,4 / 16,8 / 0,51–0,15 | 55,3 / 50,3 | 90,8 / 82,6 |
| 1500 | 38° | 14,1 / 12,2 / 0,69–0,20 | 42,3 / 36,7 | 69,5 / 60,3 |
| 1750 | 46° | 10,7 / 8,7 / 0,97–0,28 | 32,0 / 26,2 | 52,5 / 43,0 |

- Lama 50×6 zayıf eksen Ncr (yarım boy) 11,3 kN: **statik yükte bile S_b < 1 → RED.** Ayrıca düzlem içi eğilme
  M 2,6–16,7 kN·m (modelde makas kollarının orta pim kuvvetinden; kaba model).
- Eğilmeyi yok sayan iyimser alt sınır (Al □, S_b ≥ 3, K3a): H1750 □65×3 (6 çubuk 9,8 kg), H1000 □80×3,5 (14,1 kg) +
  ray/travers/kızak; kızak kilidi K3a'da 52–121 kN taşımalı (7,5 mm kremayer bu yükü taşımaz). **Makas ≤ 25 kg ile RED.**
  Düşük H'de (en sık kullanılan) en ağır — kuvvet büyümesi ≈ 1/tan(açı).

### 2.2 (c) Halat–tambur senkron
- Halat Ø5 (MBL ≈ 15,5 kN TAHMİN) K3a köşe 11,4 kN: S 1,36 (gereken ≥ 2,5, f_u modu; kaldırma pratiği ≥ 5) → RED;
  halat uzaması ≈ 40 mm (yük altında kademe kaybı).
- Mil Ø16×2: T 362 N·m (ünite K3a 18,1 kN × r 20) → burulma S 0,31 RED; Ø30×3 1,75; **Ø40×3 3,35**.
- Pawl (Ø60 çark) 12,1 kN. → **Halat/tambur yük taşımamalı**; yalnız senkron (eş zamanlı uzama) için, yük iç dikme mandallarından
  geçmeli. O durumda (c) yapısal olarak (a) ile aynıdır (dikme L ise RED, Al □ ise (a) sonucu).

## 3. Mandal (yaylı diş) kaba kontrolü (750 kg)

Diş, teleskop ekleminde dikme eksenel kuvvetinin TAMAMINI taşır.
- Yükler: K3a köşe **11,4 kN**; **mandal kaçırma** (traversle bağlı iki dikmeden birinin dişi oturmamış → diğer diş ünitenin
  K3a yükünü taşır) **18,1 kN**; K2b 6,6 kN.
- Kaçırma + bir sonraki dişe kayma (bağımsız dikme): düşme h = p, φ = 1 + √(1 + 2h/δ_st), δ_st 5 mm (TAHMİN):
  p 10 → 3,24; 15 → 3,65 (= K3a); 25 → 4,32; 30 → 4,61; 50 → 5,58. **p ≤ 15 mm ise kayma K3a zarfında kalır**; p 50'de
  diş yükü 11,4 × 5,58/3,65 = 17,4 kN (kaza sınıfı LC-K3b ile aynı mertebe).

Diş (çelik), kol a = t_dış + boşluk + t_iç/2 + yuva payı ≈ 6 mm (TAHMİN), K3a 11,4 kN:

| Diş | S kesme (f_u, /1,25) | S eğilme (f_y) | Hüküm |
|---|---|---|---|
| Yaprak yay 20×2,5 (yük taşıyan) | 3,04 | **0,34** | RED |
| Yaprak yay 20×4 | 4,86 | **0,86** | RED |
| Blok diş 22×10, C45 QT (f_y 430 TAHMİN) | 5,79 | 2,31 | GEÇER |
| Blok diş 22×12, C45 QT | 6,95 | 3,32 | GEÇER |

→ Yaprak yay yalnız itici olur; yük, çelik yuvada yataklanmış blok dişten (≥ 22×10) geçer.

Al iç boru pencere köprüsü (6082-T6 t 3, f_u 290, ezilme 2,5·α_b·f_u·b·t, köprü kesmesi 2·e1·t·f_u/√3, ikisi de /1,25;
b = 22 diş genişliği, h_w pencere yüksekliği):

| p | h_w | p ≥ 2,2·h_w | 1 diş: S ezilme / kopma / kaçırma | 2 diş (karşı yüzler): S ezilme / kopma / kaçırma |
|---|---|---|---|---|
| 25 | 10 | 25 ≥ 22 ✓ | 1,68 / **1,06** / 0,67 | 3,36 / 2,12 / **1,33** |
| 30 | 12 | 30 ≥ 26,4 ✓ | 1,68 / 1,27 / 0,80 | 3,36 / 2,54 / 1,60 |
| 40 | 10 | 40 ≥ 22 ✓ | 3,36 / 2,12 / 1,33 | 6,72 / 4,23 / **2,66** |
| 40 | 14 | 40 ≥ 30,8 ✓ | 2,08 / 1,83 / 1,15 | 4,16 / 3,67 / 2,31 |
| 50 | 14 (Emre 22×14) | 50 ≥ 30,8 ✓ | 2,88 / 2,54 / 1,60 | 5,76 / 5,08 / **3,19** |

Sonuç: **köşe başına 2 diş (karşı iki yüz) şart** — tek diş K3a'da sınırda (p 50: 2,54), kaçırma senaryosunda RED (1,60).
Sık kademe ile çelişki: p 25'te 2 dişle bile kaçırma 1,33 (RED, t 4 ile 1,77). **Önerilen pencere: p ≥ 40, h_w 10–14, t_iç ≥ 3,
2 diş**; daha sık yükseklik ayarı gerekiyorsa iki sıra pencere yarım adım kaydırılır (p 40 iki sıra → efektif 20 mm adım,
"vernier"), her köşe yine 2 diş. Pencere kenarına ≥ 3 mm R/pah (çentik). Mandal yuvası çelik bilezik (Al dış boruya perçinli,
tahmini 0,15–0,25 kg/eklem; ünitede 5 eklem → +0,8–1,2 kg, M_EK 3,8 içinde 0,6 kg mandal payı vardı → net +0,2–0,6 kg, TAHMİN).

## 4. Öneri (konsept seviyesi)
- Malzeme: **6082-T6 Al kapalı □ teleskop**, yük zarfı içinde; çelik S350 ≤ 25 kg'ı 750 kg @ H1750'de sağlayamaz.
- Kesitler: dikme □65×3 / □58×3 (boşluk 0,5/taraf), X □45×2 / iç □40×2 (kesişim pimli), çapraz kol □55×2,5, yatay □35×2,
  travers □40×2. Kaba çerçeve: H1750 oran 1,09 (S_b ≥ 3,27), λ_min 5,9, ünite ≈ 20,7 kg + mandal net +0,4 → **≈ 21 kg
  (pay ≈ 4 kg)**.
- Şartlar: X boyu kilitli + kesişim pimli; kollar dikme düğümlerinde üçgen; köşe başına 2 blok diş (yaprak yay itici);
  yük halat/makas kilidinden geçmez.
- RED: (b) makas (lama ve Al □ ile), (c) yük taşıyan halat/mil, 16/11 zarfında her L dikme, serbest kayan X.
- Açık: K4/F3/K1a Al dikmede ince et yerel ezilme (çarpma, LC-K1c 180–225 J) koşulmadı; Al kaynaklı birleşimler HAZ;
  EN 1999 değerleri bellekten (DOĞRULANMALI); FEA (pencere köprüsü + bilezik, 2 ağ) bekliyor.
- Test önerisi (Ayşe): T-M1 pencere köprüsü çekme testi (Al □58×3, p 40/50, 2 diş, 3 numune, kırılma yükü ≥ 2,5 × 11,4 kN);
  T-M2 mandal kaçırma düşme testi (p kadar serbest düşüş, 750 kg köşe yükü eşdeğeri); T-14.6 φ_K ölçümü (değişmedi, kritik).
