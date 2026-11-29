# v1.2 yeniden boyutlandırma özeti (şartname §13)

Kaynak: `python3 analiz/tam_analiz.py V2 V3 V4` -> `analiz/sonuclar/ozet_<V>.json`, `<V>_H*.csv`, `<V>_yuk_tablosu.csv`, `bom_<V>.csv`; tarama: `tarama_<V>_v12.{csv,json}`. Bu dosya `python3 analiz/v12_ozet.py` ile üretilir. Kalite Denetçi onayı DEĞİLDİR (CLAUDE.md kural 2). Fiziksel testin yerini tutmaz.

## V2
- Yöntem: v1.2 (sartname §13)
- Kesitler (□ b×t nominal; hesapta t − 0,04): dikme: 60×2,0 / 2 kademe, pim Ø14; x_capraz: 50×1,5 / 3 kademe, pim Ø10; yatay_kol: 30×1,5 / 2 kademe, pim Ø10; diyag_kol: 50×1,5 / 3 kademe, pim Ø10; uç pimi Ø10
- Min α akma: **3,23** (Dikme A1, LC6H ex-ey- x-0.8g, H1750) — şart ≥ 2,0
- Kusurlu burkulma α (T-c, S_b): **3,23** (Dikme A1, LC6H ex-ey- x-0.8g, H1750) — şart ≥ 3,0
- λ_cr,sis: **10,17** (LC6H ex-ey- x-0.8g, H1750) — şart ≥ 3,0
- S_b,χ (duyarlılık, eğri c): 3,32 (Dikme A1, LC6H ex-ey- x-0.8g, H1750)
- En kötü pim kontrolü: kademe P2 dikme oran 1,12 (H1750, LC6H ex-ey- y-0.8g); uç P3 diyag_kol oran 1,17 (H1750, LC6H ex-ey- x-0.8g) — oran = değer/hedef, ≥ 1 geçer
- Ünite: 34,24 kg (ek parçalar 3.98 kg TAHMİN); katlanmış [248, 150, 1010] mm, 37.6 L, en uzun 1010 mm (tel kafes, CAD değil); katlanma uyumu: evet
- Etiket (GEÇİCİ, ankraj doğrulanmadı): H1000: 750 kg, H1125: 750 kg, H1250: 750 kg, H1375: 750 kg, H1500: 750 kg, H1625: 750 kg, H1750: 750 kg
- LC8 ΣF_T,izin: H1750 48,28 kN, H1000 48,98 kN; ΣF_T = 20 kN bilgi koşusu (H1750): α_y 7,51, S_b 7,51, λ 23,46
- LC7b ankrajsız (rijit cisim): M_stab/M_dev = 0,47 (−y (kenar y=c, 1 kN kenar üstünde)) -> **DEVRİLİR**; ankrajlı çerçeve min α 18,54, min Rz -209 N
- Ayak min Rz -8.76 kN (kalkma: var), tepe kancası en büyük 3.09 kN
- Parça 44, pim 21, kaynak 20, boru çeşidi 7; 238 €/set (TAHMİN)
- Çerçeve + burkulma + pim şartları: sağlanıyor. Hüküm: **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,47 < 1). Kurulum sırası/ankraj kararı gerekli. onay bayrağı: False (onay = SF şartları ∧ katlanma uyumu ∧ (ankraj doğrulandı ∨ kalkma yok). Kalite Denetçi onayı değildir (CLAUDE.md kural 2).)

## V3
- Yöntem: v1.2 (sartname §13)
- Kesitler (□ b×t nominal; hesapta t − 0,04): dikme: 60×2,0 / 3 kademe, pim Ø14; x_capraz: 50×2,0 / 4 kademe, pim Ø10; yatay_kol: 30×1,5 / 2 kademe, pim Ø10; diyag_kol: 50×2,0 / 4 kademe, pim Ø10; uç pimi Ø10
- Min α akma: **3,26** (Dikme A1, LC6H ex-ey- x-0.8g, H1750) — şart ≥ 2,0
- Kusurlu burkulma α (T-c, S_b): **3,26** (Dikme A1, LC6H ex-ey- x-0.8g, H1750) — şart ≥ 3,0
- λ_cr,sis: **10,67** (LC6H ex-ey- x-0.8g, H1750) — şart ≥ 3,0
- S_b,χ (duyarlılık, eğri c): 3,36 (Dikme A1, LC6H ex-ey- x-0.8g, H1750)
- En kötü pim kontrolü: kademe P2 dikme oran 1,12 (H1750, LC6H ex+ey+ y+0.8g); uç P10 diyag_kol oran 1,50 (H1750, LC1 statik 1,0g) — oran = değer/hedef, ≥ 1 geçer
- Ünite: 40,25 kg (ek parçalar 3.98 kg TAHMİN); katlanmış [248, 150, 743] mm, 27.7 L, en uzun 743 mm (tel kafes, CAD değil); katlanma uyumu: evet
- Etiket (GEÇİCİ, ankraj doğrulanmadı): H1000: 750 kg, H1125: 750 kg, H1250: 750 kg, H1375: 750 kg, H1500: 750 kg, H1625: 750 kg, H1750: 750 kg
- LC8 ΣF_T,izin: H1750 48,28 kN, H1000 48,98 kN; ΣF_T = 20 kN bilgi koşusu (H1750): α_y 6,38, S_b 6,38, λ 20,55
- LC7b ankrajsız (rijit cisim): M_stab/M_dev = 0,56 (−y (kenar y=c, 1 kN kenar üstünde)) -> **DEVRİLİR**; ankrajlı çerçeve min α 18,21, min Rz -209 N
- Ayak min Rz -8.76 kN (kalkma: var), tepe kancası en büyük 3.09 kN
- Parça 56, pim 27, kaynak 20, boru çeşidi 8; 277 €/set (TAHMİN)
- Çerçeve + burkulma + pim şartları: sağlanıyor. Hüküm: **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,56 < 1). Kurulum sırası/ankraj kararı gerekli. onay bayrağı: False (onay = SF şartları ∧ katlanma uyumu ∧ (ankraj doğrulandı ∨ kalkma yok). Kalite Denetçi onayı değildir (CLAUDE.md kural 2).)

## V4
- Yöntem: v1.2 (sartname §13)
- Kesitler (□ b×t nominal; hesapta t − 0,04): dikme: 60×2,0 / 2 kademe, pim Ø14; x_capraz: Ø8 çelik halat (gergi); yatay_kol: 30×1,5 / 2 kademe, pim Ø10; diyag_kol: 50×1,5 / 3 kademe, pim Ø10; üst başlık 30×1.5; uç pimi Ø10
- Min α akma: **2,34** (X gergi 1a, LC6H ex+ey+ y+0.8g, H1750) — şart ≥ 2,0
- Kusurlu burkulma α (T-c, S_b): **3,00** (Dikme A1, LC6H ex-ey- x-0.8g, H1750) — şart ≥ 3,0
- λ_cr,sis: **10,17** (LC6H ex+ey+ x+0.8g, H1750) — şart ≥ 3,0
- S_b,χ (duyarlılık, eğri c): 3,09 (Dikme A1, LC6H ex-ey- x-0.8g, H1750)
- En kötü pim kontrolü: kademe P2 dikme oran 1,12 (H1750, LC6H ex+ey+ y+0.8g); uç P3 diyag_kol oran 1,17 (H1750, LC6H ex-ey- x-0.8g) — oran = değer/hedef, ≥ 1 geçer
- Ünite: 29,20 kg (ek parçalar 3.98 kg TAHMİN); katlanmış [186, 150, 1010] mm, 28.2 L, en uzun 1010 mm (tel kafes, CAD değil); katlanma uyumu: evet
- Etiket (GEÇİCİ, ankraj doğrulanmadı): H1000: 750 kg, H1125: 750 kg, H1250: 750 kg, H1375: 750 kg, H1500: 750 kg, H1625: 750 kg, H1750: 750 kg
- LC8 ΣF_T,izin: H1750 46,64 kN, H1000 47,34 kN; ΣF_T = 20 kN bilgi koşusu (H1750): α_y 6,34, S_b 6,34, λ 21,58
- LC7b ankrajsız (rijit cisim): M_stab/M_dev = 0,40 (−y (kenar y=c, 1 kN kenar üstünde)) -> **DEVRİLİR**; ankrajlı çerçeve min α 13,73, min Rz -209 N
- Ayak min Rz -8.76 kN (kalkma: var), tepe kancası en büyük 3.09 kN
- Parça 38, pim 16, kaynak 20, boru çeşidi 8; 247 €/set (TAHMİN)
- Çerçeve + burkulma + pim şartları: sağlanıyor. Hüküm: **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,40 < 1). Kurulum sırası/ankraj kararı gerekli. onay bayrağı: False (onay = SF şartları ∧ katlanma uyumu ∧ (ankraj doğrulandı ∨ kalkma yok). Kalite Denetçi onayı değildir (CLAUDE.md kural 2).)

## Skor tablosu satırları (mevcut sütun düzeni; `docs/skor-tablosu.md`'ye Ar-Ge Lideri işler)
| Varyant | Min. emniyet katsayısı (akma) | Burkulma emniyeti | Katlanmış hacim (L) | Katlanmış en uzun boy (mm) | Ünite ağırlığı (kg) | Kurulum adımı | Parça sayısı | Kaba maliyet (€, 1.000 adet) | Durum |
|---|---|---|---|---|---|---|---|---|---|
| V2 (v1.2 kesitleri) | 3,23 (Dikme A1, H1750) | S_b 3,23 / λ_cr 10,17 | 37.6 (tel kafes) | 1010 | 34,24 (ek parçalar TAHMİN) | 21 pim (TAHMİN) | 44 | 238 €/set (TAHMİN) | **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,47 < 1). Kurulum sırası/ankraj kararı gerekli |
| V3 (v1.2 kesitleri) | 3,26 (Dikme A1, H1750) | S_b 3,26 / λ_cr 10,67 | 27.7 (tel kafes) | 743 | 40,25 (ek parçalar TAHMİN) | 27 pim (TAHMİN) | 56 | 277 €/set (TAHMİN) | **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,56 < 1). Kurulum sırası/ankraj kararı gerekli |
| V4 (v1.2 kesitleri) | 2,34 (X gergi 1a, H1750) | S_b 3,00 / λ_cr 10,17 | 28.2 (tel kafes) | 1010 | 29,20 (ek parçalar TAHMİN) | 16 pim (TAHMİN) | 38 | 247 €/set (TAHMİN) | **RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme (M_stab/M_dev = 0,40 < 1). Kurulum sırası/ankraj kararı gerekli |

| H (mm) | 1000 | 1125 | 1250 | 1375 | 1500 | 1625 | 1750 |
|---|---|---|---|---|---|---|---|
| V2 (GEÇİCİ) | 750 | 750 | 750 | 750 | 750 | 750 | 750 |
| V3 (GEÇİCİ) | 750 | 750 | 750 | 750 | 750 | 750 | 750 |
| V4 (GEÇİCİ) | 750 | 750 | 750 | 750 | 750 | 750 | 750 |

## Duyarlılık: bacak alt bağlantısı z_diyag_alt (geometri önerisi, KARAR DEĞİL; `analiz/duyarlilik_v12.py`)
Belirleyici eleman her üç varyantta dikme (LC6H x, H1750): bacak dikmeye 150 mm yükseklikte bağlanıyor, ayak kesmesi bu kaçıklıkla dikmede 1. mertebe moment yaratıyor. Tüm H kademeleri, tüm LC:
| Varyant | z_diyag_alt | Dikme | Ünite kg (geometri) | Katlanma | min oran (≥ 1 geçer) | H | S_b | kritik | pimK oranı |
|---|---|---|---|---|---|---|---|---|---|
| V2 | 75.0 | 55x2.0 | 32.88 | True | 1.042 | 1750 | 3.13 | Dikme A2 | 1.12 |
| V2 | 75.0 | 50x2.0 | 31.7 | True | 0.848 | 1750 | 2.54 | Dikme B1 | 1.13 |
| V4 | 75.0 | 55x2.0 | 28.09 | True | 0.875 | 1750 | 2.62 | Dikme A1 | 1.12 |
| V4 | 75.0 | 50x2.0 | 26.91 | True | 0.69 | 1750 | 2.07 | Dikme A1 | 1.13 |
Sonuç: V2'de z_diyag_alt = 75 mm ile dikme 55×2,0'a iner (≈ −1,2 kg/ünite), tüm kontroller geçer. V4'te yetmiyor (S_b 2,62). Ayak/bacak kulağı detayına bağlı; CAD ve Baş Mühendis kararı gerekir.

## Yöntem notları (bu koşuda verilen kararlar; Kalite Denetçi incelemeli)
1. §13.1.3 kesit kontrolü her alt elemanda kendi net kesiti, kendi N ve M_I'siyle yapıldı; e_tot = L/200 + e_k (en büyük H'de) her kesite eklendi (muhafazakâr), Ncr üye bazında. İlk sürümde "en ince kademe kesiti + üyenin en büyük M_I'si" birlikte alınmıştı; dikmede ayaktaki kalın kademedeki momenti ince kademeye taşıdığı için kaldırıldı.
2. Dikme Ncr = λ_cr,sis · N_Ed (§13.1.2, ilgili LC'nin en düşük modu). En düşük mod X/bacak modu olduğunda bu muhafazakârdır; dikme α ≤ λ_cr,sis sınırına doğrudan bağlanır.
3. P5 (Tablo 3.9 geometrisi) tek başına kapı alınmadı: sağlanmazsa birleşim cıvata tipi sayılır ve P2 yerine P3 (Tablo 3.4, αb, k1, f_u/1,25) kullanılır. Kontrol sırası `analiz/v12.py: pim_v12`.
4. Uç pimleri boru duvarından geçiyor kabul edildi (e1 = 32, p1 = 25, grubun en dar kademesi). Kulak (lug) detayı CAD'de tanımlanınca yeniden hesaplanmalı.
5. Sway H_φ = φ·ΣV/4 dikme tepelerine, x ve y bileşenleri aynı anda (eksantrikliğin işaretiyle), yalnız düşey LC'lerde (LC1, LC2, LC2s, LC6, LC6D, LC8).
6. Kol ortasında net kalkma olursa kuvvet aynı kenarın köşe kancalarına aktarıldı (denetim Y4). "tepe kancası en büyük" bu kuvvettir.
7. Servis zarfı (P8–P10): LC1, LC6 (4), LC4 x±/y± 0,5 g, katsayısız.
8. Etiket: 25 kg ızgarasında gerçek kütleyle yeniden çözüm (doğrusal tahmin yalnız başlangıç). 750 kg'da tüm şartlar sağlandığı için tüm kademeler 750 kg; `<V>_yuk_tablosu.csv`'de doğrusal tahmin (m*) ayrıca var. "GEÇİCİ": ankraj B4 doğrulanmadı.
9. LC7b ankrajsız: rijit cisim, tam kurulu boş sistem (2 ünite), 1 kN kol1 ortasında (y = c kenarı), 0,3 kN yatay A1 tepesinde. 1 kN kenar üstündeyken devirmeye karşı katkısı sıfır. Bu değerler TAHMİN (şartname §13.6).
10. Tarama H = 1750, azaltılmış LC (LC2, LC6D++, 12 LC6H, 2 LC2u) ve 3 LC'nin özdeğeriyle yapıldı; seçilen kesitler `tam_analiz.py` ile tüm LC ve tüm H'de doğrulandı. Yatay kol alt sınırı b ≥ 30 ve t ≥ 1,5 (TAHMİN, denetim T3).
11. V4 S_b = 3,00 (sınırda, 3,0011): tolerans payı yok. Dikme 60×2,0 en büyük aday kesit listesinin sonuna yakın.

## Yarım kalan / bu turda yapılmayanlar
- A15 CalculiX pim bölgesi modeli (P4/P5/P6 doğrulaması), Gmsh + CalculiX bu ortamda koşulmadı. Katı model STEP yok (`build123d-mcp` bağlı değil).
- Sınıf 4 etkin kesit (G5) uygulanmadı: seçilen tüm kesitler sınıf ≤ 3 (tarama 42ε ile süzüyor), S550 senaryoları yeniden koşulmadı.
- `cerceve.py` C1 (gergi yeniden devreye girme eşiği) düzeltilmedi.
- `devrilme.py`, `halat_ayar.py`, `pim_burcu.py` yeni kesitlerle yeniden koşulmadı (h_G(H) devrilme tablosu dahil).
- 12 kg ünite hedefi hiçbir varyantta sağlanmıyor (29–40 kg).

## Prototip test planı önerisi (Sami'ye; para harcama kararı Sami'nin)
1. Teleskop eklem boşluğu ölçümü: her boru çiftinden ≥ 10 numune, δ ölçümü (§13.8 δ_max varsayımını doğrular).
2. 1:1 X/bacak basma testi (3 kademe, en büyük H, pimli uçlar): göçme yükü ≥ 3 × N_Ed (LC6H) beklenir; kusur ölçülüp kaydedilir.
3. Dikme kademe pimi bölgesi çekme/basma testi (Ø14, 60×2,0 + 55×2,0, e1 = 45): P3/P4 doğrulaması, ezilme sonrası pimin elle çıkarılabilirliği (P8–P10).
4. Tam sistem statik test: 750 kg × 2,0 düşey + 0,8 g eşdeğer yanal itme, H = 1750; tepe ötelemesi ve kalıcı deformasyon.
5. AK1 ayak pençesi/çivi çekme testi (B4): 8,8 kN × 2 = 17,5 kN hedef; geçmeden etiket "GEÇİCİ" kalır.
6. Kurulum devrilme denemesi (LC7b): ankrajsız boş sistem, tepeye yaslanma kuvveti ölçümü; sonuca göre kurulum sırası (önce pençe) kararı.
7. −25 °C'de tutsak pim yayı ve kilit fonksiyonu; eldivenle kurulum süresi ölçümü.

