# DD-L8 PyNite tam çerçeve + 500/750 + teleskop 19/13 — Deniz Arslan, 2026-12-09 (gece 1/2)

**Scriptler:** `python3 analiz/ddl8_cerceve.py` → `analiz/sonuclar/ddl8_cerceve.json` (her koşu × her LC); `python3 analiz/ddl8_teleskop.py` → `analiz/sonuclar/ddl8_teleskop.json`. Bütün sayılar bu iki dosyadan.
**Durum:** ONAYSIZ (Ayşe denetimi yok). Hesaplar fiziksel testin yerini tutmaz. Katı FEA bu gece yapılmadı (**FEA bekliyor**, §6).

## 0. Model
- Bir set = iki ünite, dört köşe dikmesi, 3D. Statik **PyNite 3.2.2**. Çapraz kontrol ve burkulma özdeğeri **analiz/cerceve.py** (numpy, doğrulanmış) ile aynı geometride yapıldı. PyNite ile numpy arasında eksenel kuvvet farkı ≤ %0,7 (çoğu koşuda %0,02–0,4); `capraz_kontrol_dN` alanı.
- **Dikme:** keskin köşe L (dikdörtgenler, kök radyüsü yok → K-59 kaynaklı L ile aynı kabul; ek düzeltme gerekmez), t − 0,04 (G4). Net kesitte Ø10,5 bilezik deliği S-levhada. Asal eksenler 45°; simetrik olmayan eğilme σ = rᵀJ⁻¹M̃. Yerel eksenin simetri eksenine hizası kodda `assert` ile denetleniyor.
- **X lamalar** yalnız çekme alır. Basınca düşen lama 1e-4 rijitlikle kalır (gevşek lama); PyNite'ın kendi tension-only seçeneği bu modelde tekil matris verdiği için kullanılmadı. Burkulmada her yüzde en az bir diyagonal aktif sayıldı. **Kiriş ve basma çubuğu** iki ucu mafsallı. **Oturak bileziği** rijit gövde: ped, lama üst pimi ve kiriş uçları dikmeye rijit bağlı.
- **Yöntem** §13.1.4: α kapalı form. a = N/A_net, m = σ(M_I + N·e_tot) net kesitte, Ncr = λ_dikme·N. λ_dikme, yalnız dikmelerin Kg'siyle çözülen özdeğerdir; λ_cr,sis ayrıca raporlanıyor. e_tot = L_b/200 + 0,248·(0,5/150)·L_b. Muhafazakâr kabul: tutulu boydaki en büyük N, en büyük M ile aynı kesitte alındı.
- **Burulma (yeni):** L açık kesit. τ = T·t/J ve von Mises S_vM = f_y/√(σ² + 3τ²) raporlandı. Burulma, oturak kaçıklığı ile yatay kuvvetin çarpımından ve lama dili kaçıklığından doğuyor.
- **LC'ler** (36 adet/koşu, ± işaretler dahil): LC6D φ2 eksantrik + sway, LC-F1x/y 0,25 g, LC-K2b (köşede %60×1,5, komşu köşelerde %20×1,5 TAHMİN, + 0,1 g x/y), LC-K2, LC-K2c, LC-K4x/y (μW = 3,7 kN, z H + 60), LC-K1a (2,5 kN, z 400), LC-K1b (1,0 kN, dikme ucu z 1810).

### Topolojiler (koşulan varyantlar)
| Kod | X üst düğümü | X alt düğümü | Düğüm kaçıklığı | Kaynak |
|---|---|---|---|---|
| **bilezik** | Bilezikte, z H − 40 (H ile kayar) | Kavrama dili z −30, ayrı mesnet (DL-3) | Kısa uç (−14, 35), uzun kenar (35, −5) | 12-07 + DL-3. **K-60 ile seçilen düzen** |
| K58 | Dikmede sabit, z 1750 | Kavrama dili | Aynı | K-58 (Kerem, sonra iptal) |
| CAD | Dikmede sabit, z 1750 | Dikmede z −100 (dil kaynaklı) | Dil x/y 125 (113 mm); ped (37,3; 38,3) + 7,5; UB pimleri (58, 18) / (18, 58); zemin z −144, kavrama z −27 | Emre CAD 12-09 (K-58 sürümü) |
| CAD_X2 | CAD + dikmede ara düğüm z 825 (iki katlı X) | Aynı | Aynı | Deneme |

## 1. Sonuç tablosu — 750 kg (min S_b dikme; belirleyici LC)
| Varyant | t | H1000 | H1250 | H1500 | H1750 | Lama min S | Basma / kiriş α | λ_cr,sis | S_vM (burulma dahil) | Hüküm |
|---|---|---|---|---|---|---|---|---|---|---|
| **bilezik (K-60)** | **8** | **3,44** (K1b uç y) | **4,35** (K1a y) | **4,00** (K1a y) | **3,76** (K1a y) | 3,75 / 3,43 / 3,11 / **2,83** (K4x) | ≥ 7,4 / ≥ 8,9 | ≥ 13,1 | **2,56–2,59** (K4y) | **GEÇER**, en zayıf nokta: lama 30×3, H1750 |
| bilezik | 7 | 3,07 (K1b) | 3,88 | 3,57 | 3,35 | aynı | aynı | ≥ 13,1 | **2,00–2,03** | Sınırda: burulma payı yok → **t7 ELENDİ** (Kerem) |
| K58 (sabit X) | 8 | **1,59** (K4y) | **1,77** | **2,35** | 3,74 | 4,88…2,85 | ≥ 7,4 | ≥ 13,1* | 1,63–2,59 | **RED** |
| CAD (Emre, sabit X, dil 113) | 8 | **1,60** (K4y) | **1,62** | **1,80** | **2,30** | ≥ 3,07 | ≥ 8,8 / ≥ 11,6 | ≥ 16,8 | 1,6–2,5 | **RED** |
| CAD | 7 | 1,43 | 1,45 | 1,60 | 2,03 | ≥ 3,07 | | | 1,47–2,18 | RED |
| CAD_X2 (ara düğüm z 825) | 8 | 3,44 | 3,14 | 2,58 | 1,94 | ≥ 4,2 | | ≥ 12,8 | 1,79–3,5 | RED (H ≥ 1500); bu varyantta model doğrulaması eksik, kesin sonuç değil |

\* K58 H1250'de bir LC'de (K2b) λ_sis 0,14 çıkıyor. Bunun nedeni, sabit-X düzeninde iki diyagonalin de gevşek kaldığı bir yüzün mekanizma vermesi. Bilezik düzeninde böyle bir durum yok. Ayrıca incelenmedi; zaten RED olan bir varyant.

**K-58'in neden RED olduğu:** bilezik iki X düğümü arasında kalınca dikme orta açıklığında yük alıyor. LC-K4y'de (3,7 kN, z H + 60) ve ped kaçıklığında dikme kiriş gibi eğiliyor: CAD varyantı H1000'de M = 1,85 kN·m, N = 7,1 kN, σ_b ≈ 150 MPa (Kerem'in tahmini 1,45 kN·m idi). Dil kaçıklığını 113 mm'den 35 mm'ye çekmek tek başına yetmiyor (1,66 / 1,84 / 2,42 / 3,54). Bu sonuç ofiste Kerem'e iletildi ve **K-60** kararıyla X üst ucu bilezikte kaldı.

**12-07 kaba el hesabıyla karşılaştırma (bilezik düzeni, t8):** el hesabı 3,70 / – / 3,95 / 3,74, çerçeve 3,44 / 4,35 / 4,00 / 3,76 (H1000 / 1250 / 1500 / 1750). Fark −%7 / – / +%1 / +%1. H1000'de çerçeve daha düşük çıktı; nedeni K1b uç konsolu ile bilezik rijit gövdesinin birlikte etkimesi. t7'de el hesabı 3,29 / 3,51 / 3,33, çerçeve 3,07 / 3,57 / 3,35. Çekme laması 30×3 (H1750) el hesabında 3,03, çerçevede **2,83**: lama kuvveti yük paylaşımı nedeniyle %7 daha büyük. 2,0 şartının hâlâ üstünde. Kısa uç laması 40×3 ≥ 3,75.

**Yardımcı kontroller (bilezik düzeni, t8):**
- Bilezik pimi 2 × Ø10, çift kesme TAHMİN: S 13,7. Tek kesme olursa F_v yarıya iner, S yine ≥ 6.
- **Ankraj kalkması** en çok 7,3 / 8,6 / 9,8 / **11,1 kN** (H1000 → H1750). S = 2 için gereken **≥ 22,1 kN** (H1750). Bu, **§16'daki 19,2 kN şartından büyük → kavrama (SD-DD-06) şartı 22,2 kN'a çıkmalı** (Kerem, şartname).

## 2. 500 / 750 kg karşılaştırma (H1500, H1750)
| Varyant / t | H | Dikme S_b 750 → 500 | Belirleyici | Lama S 750 → 500 | S_vM 750 → 500 | λ_sis 750 → 500 |
|---|---|---|---|---|---|---|
| bilezik t8 | 1500 | 4,00 → 4,13 (+%3) | K1a (yükten bağımsız 2,5 kN) | 3,11 → 4,67 | 2,58 → 3,88 | 13,6 → 20,4 |
| bilezik t8 | 1750 | 3,76 → 3,88 (+%3) | K1a | 2,83 → 4,25 | 2,59 → 3,89 | 13,8 → 20,6 |
| bilezik t7 | 1500 / 1750 | 3,57 → 3,68 / 3,35 → 3,46 | K1a | aynı | 2,02 → 3,04 | |
| CAD (sabit X) t8 (ara koşu, son json'da yok; K-60 ile iptal) | 1500 / 1750 | 1,80 → 2,69 / 2,30 → 3,45 | K4y (μW, yükle ölçeklenir) | 3,56 → 5,34 / 3,07 → 4,61 | 1,92 → 2,88 | |

**Hüküm:**
- **Dikme** forklift çarpmasıyla (LC-K1a, 2,5 kN, yükten bağımsız) boyutlanıyor. 500 kg'a inmek dikmede yalnız **+%3** kazandırıyor, kesit küçültmeye yetmiyor. **Selin'in "500'e inmek kazanç getirmez" tahmini dikme için DOĞRULANDI.**
- **Lama, burulma, pim, ankraj ve basma çubuğu** üst yükle (LC-K4 = μW ve LC6D) boyutlanıyor. 500 kg'da bunlarda %50 pay açılıyor. Ancak bilezik düzeninde 750 kg ile zaten hepsi geçiyor (lama 2,83, S_vM 2,56), yani bu pay kütle kazancına dönmüyor (lama 30×3 zaten ince).
- İstisna: K-58 sabit-X düzeninde belirleyici K4 olurdu ve 500 kg H1750'yi açardı (3,45). Bu düzen K-60 ile iptal edildi.

## 3. Teleskop 19/13 mutlak zarfında (iç içe çelik köşe L, §22.6 / K-57 girdisi)
Yöntem 12-07 ile aynı (kapalı form, mod ii, δ 2,0 / L_ov 250 TAHMİN, EN 1993-1-5 etkin genişlik). Bu tablo kaba kontrol, çerçeve koşusu yapılmadı. Yığın 2t + 1 ≤ 13.
| Kesit (iç içe) | Yığın y (mm) | ρ | S_b H1000 / 1250 / 1500 / 1750 (etkin) | Brüt (üst sınır) | kg/dikme (dış + iç, TAHMİN) | Hüküm |
|---|---|---|---|---|---|---|
| L80×4,5 | 10 | 0,75 | 1,59 / 1,43 / 1,33 / 1,26 | 2,82 … 2,21 | 11,6 | RED |
| L80×5 | 11 | 0,82 | 2,09 / 1,87 / 1,74 / 1,65 | 3,10 … 2,43 | 12,9 | RED |
| L100×5 | 11 | 0,68 | 2,30 / 2,06 / 1,92 / 1,83 | | 16,2 | RED |
| L80×6 | 13 (pay 0) | 0,95 | 3,26 / 2,91 / 2,70 / 2,56 | | 15,4 | RED (yalnız H1000) |
| L100×6 | 13 (pay 0) | 0,79 | 3,71 / 3,32 / 3,09 / **2,94** | 5,89 … 4,62 | 19,4 | ≤ H1500 kaba geçer, H1750 RED; **yerleştirme payı 0** |
| Karşılaştırma: DD-L8 L80×8 tek parça | 9 (16/11 içinde) | 1,0 | 3,44 / 4,35 / 4,00 / 3,76 (çerçeve) | | 19,6 + ek 1,0 | GEÇER |

**Hüküm:** tasarım zarfında (14/9 ya da K-59 16/11, t ≤ 5) teleskop **bütün seçeneklerde RED** (S_b ≤ 2,3). Mutlak 19/13 sınırında, yerleştirme payı sıfırken, L100×6 iç içe kaba hesapla H1000–H1500'ü geçiyor. Ama H1750 RED, yerel burkulma sınıf 4 ve bu kesit DD-L8'den hafif değil (19,4 kg / 20,6 kg). Katlı boy kazancı yok: orta ekli DD-L8 zaten ≈ 1060–1130 mm, teleskop da ≈ 1100. Hacimde bir miktar kazanç olabilir: iç içe L'ler tek kalınlık yerine 13 mm yığın tutar (TAHMİN, Emre ölçmeli). **Önerim: teleskop yok (K-57 (1)/(3)). 19/13 zarfı teleskopu yeniden mümkün kılmıyor.** Katlı hacim cezası teleskopla değil, orta ek ve katlama düzeniyle azaltılmalı.

## 4. Kritik detaylar ve FEA durumu
- **FEA bekliyor.** Bu gece K-58/K-60 topoloji değişikliği öne geçtiği için CalculiX koşusu yapılmadı. Bilezik düzeninde aday detaylar, öncelik sırasıyla:
  1. **Bilezik + oturak kaçıklığı burulması:** L açık kesitte τ ≈ 37 MPa, S_vM 2,56. Bu bir çubuk modeli sonucu; çarpılma (warping) ve bilezik bölgesinin yerel rijitliği FEA ile görülmeli. Kerem de aday olarak işaretledi.
  2. Orta ek (z 680–800, 4 + 4 yarım bindirme, 2 × Ø10/kanat).
  3. Lama dili.
- **El hesabı, orta ek** (bilezik düzeni, H1000, en kötü LC): ek bölgesinde dikme momenti ≈ çerçevedeki M_max seviyesinde (≤ 1 kN·m, TAHMİN). Yarım bindirme 4 mm, kesitin yarı kalınlığı demek: W_ek ≈ W/2 → σ ≈ 2 × σ_dikme. Bu, ek bölgesinde S ≈ S_b/2 ≈ 1,7–2,2 verebilir → **RİSK, FEA şart** (TAHMİN; ek bölge kesiti modelde tam L kabul edildi).

## 5. Varsayımlar / TAHMİN'ler
- K2b'de komşu köşe payı %20 × 1,5 TAHMİN. Ped yakalama payı 7,5 mm TAHMİN.
- Bilezik ↔ dikme bağlantısı rijit (2 pim, 125 mm aralıklı). Lama üst pimi z H − 40 (bilezik düzeni).
- Dikme tabanı: bilezik/K58 varyantlarında z 0 mafsal + burulma tutulu. CAD varyantında zemin z −144 düşey, kavrama z −27 yanal + burulma.
- Kusurlar: e0 L_b/200, ek kırığı δ 0,5 / L_ov 150 (12-07).
- Gevşek lama rijitliği 1e-4.
- Kiriş ve basma çubuğu: I_min iki eksende (muhafazakâr).
- Teleskop tablosu kapalı form, çerçeve koşusu yok.

## 6. Açık riskler
1. **Ankraj ≥ 22,1 kN** (H1750). §16'daki 19,2 kN'u aşıyor.
2. **Burulma:** t7 elendi. t8'de S_vM 2,56 (pay %28). FEA gerekli.
3. **Orta ek** yarım bindirme: S ≈ 1,7–2,2 olabilir (TAHMİN) → FEA ve test.
4. **K-60 orta düğüm plakası** (yarım lamalar + pimli SD-XL-03): yalnız-çekme X'te çapraz noktası pimli olsa da yük taşıyan diyagonal düz bir çizgidir. Statik açıdan düz lamaya eşdeğer olması beklenir; bu gece koşulmadı (12-10). Plaka pimleri ve plaka çekmesi ayrıca kontrol edilecek.
5. Forklift yüzü (K1a, %15–25 pay) ve LC-K1c sert çarpma koruması yok.
6. LC-F2 (komşu boşluk ≈ 8 mm) bu gece koşulmadı.

## 7. Test önerisi (Ayşe)
- **T-DD4:** bilezik + ped, köşeye 3,7 kN × 2 yatay (z H + 60) ve 6,6 kN × 2 düşey. Dikme burulma açısı ve kalıcı şekil değiştirme ölçülür.
- **T-DD5:** orta ek, 4 nokta eğilme, ≥ 2 × M_maks.
- **T-DD6:** kavrama çekme ≥ 22,2 kN.

## EK (2026-12-09, Selin görevi; Kerem İ-36 / İ-37 / K-62) — CAD-K60 koşusu
**Script:** `python3 analiz/ddl8_cad_k60.py` → `analiz/sonuclar/ddl8_cad_k60.json`; sınır koşusu `python3 analiz/ddl8_cad_k60.py 90 1250,1500,1750` → `ddl8_cad_k60_e90.json`.

**Geometri:** Emre CAD v0.1 (ped (37,3; 38,3) + 7,5, zemin z −144, kavrama z −27, UB pimleri, orta ek z 740) + K-60: X üst ucu bilezikte, z H − 40. Üst dil kaçıklığı 35 mm (TAHMİN; bilezik dili K-60 için henüz çizilmedi). Alt X düğümü dikmeye kaynaklı dilde, z −100. Dil kaçıklığı e (dikme ağırlık merkezinden, dil boyunca) parametre. t8, 750 kg, 36 LC. PyNite ile numpy arasında ΔN ≤ %0,16.

| e (mm) | H1000 | H1250 | H1500 | H1750 | min S_vM (burulma dahil) | Lama min | Hüküm |
|---|---|---|---|---|---|---|---|
| 35 | 3,44 (K1b) | 4,11 (K1a) | 3,78 (K1a) | 3,55 (K1a) | 3,00 | 2,95 | **GEÇER** |
| 70 | 3,44 (K1b) | 4,11 (K1a) | 3,78 (K1a) | **3,31 (K4y)** | 2,64 | 2,97 | **GEÇER** |
| 90 | – | 3,88 (K4y) | 3,31 (K4y) | **2,84 (K4y)** | 2,44 | 2,99 | RED (H1750) |
| 113 (CAD v0.1) | 3,44 (K1b) | 3,35 (K4y) | **2,84 (K4y)** | **2,44 (K4y)** | 2,22 | 3,00 | **RED** (H1500, H1750) |

- Belirleyici eleman, e ≥ 70'te: dikmenin **z −100…−27 parçası** (alt dil ile kavrama arası). Bu bölgede lama kuvveti × dil kaçıklığı momenti var: M 0,86 kN·m (e 70) / 1,21 kN·m (e 113), H1750, LC-K4y.
- **Sınır kaçıklık:** H1750'de e 70 → 3,31 ve e 90 → 2,84; doğrusal ara değerle S_b = 3,0 noktası **e ≈ 83 mm** (TAHMİN). **Emre için tasarım sınırı e ≤ 70 mm** (bu değer koşuldu, pay %10).
  - K-62 izi kısa uçta y ≈ 60–85 (e ≈ 46–71), uzun kenarda x ≈ 60–120 (e ≈ 48–108) veriyor → **uzun kenarda x ≤ 82 seçilmeli** (11,6 + 70).
- z bandı: dil kavramaya (z −27) yaklaştıkça moment kolu kısalır. K-62'nin −122…−44 bandında −44'e yakın konum lehtedir. Bu gece yalnız −100 koşuldu.
- 12-07 kaçıklıklı "bilezik" varyantıyla karşılaştırma: e 35'te H1000 aynı (3,44); H1250–H1750'de −%4…−%6. Fark CAD'deki ped kaçıklığından, zemin ve kavrama mesnetlerinden geliyor.
- Ankraj kalkması değişmedi: en çok 10,75 kN → ≥ 21,5 kN. K-61'in 22,2 kN şartı yeterli.

### İ-37 — UB-02 → ped pimi yük yolu (el hesabı, `analiz/ddl8_i37.py` → `ddl8_i37.json`)
- N = 3,62 kN (CAD-K60 çerçevesi, e 70, LC-K4x / K2b, H1000 ve H1750'nin büyüğü).
- Ø10 pim, tek kesme: S 6,25. Yatay kanatta ezilme (e1 20, TAHMİN): S 5,97. İkisi de **GEÇER**.
- **Pim ile L başlangıcı arasındaki 175 mm'lik yalnız-lama bölgesi (40×4): α 0,43 → RED.** Nedenleri:
  - L ağırlık merkezi ile lama orta düzlemi arasında düşey kaçıklık 17,5 mm.
  - Pim (y 18) ile dikey kanat düzlemi (y −3) arasında yatay kaçıklık 21 mm.
  - Zayıf eksende Ncr 14,0 kN.
- Bu sonuç "dikey kanat dikmeden 175 mm sonra başlar" ifadesinin yoruma dayanıyor (TAHMİN). **Emre teyit etmeli.**
- Öneriler:
  - (a) Dikey kanadı pime kadar uzatmak, çakışmayı lama dilinde çentikle çözmek.
  - (b) Pimi L ağırlık merkezi hizasına almak: düşey pim yerine yatay pimli bir kulak.
  - (c) Uç bölgeye ≥ 8 mm takviye plakası.
- Seçilen çözüm el hesabıyla yeniden kontrol edilecek.

### EK-2 (Emre v0.1 cevabı sonrası) — üst dil kaçıklığı ve İ-37 düzeltmesi (`analiz/ddl8_ust_dil.py` → `ddl8_ust_dil.json`)
- **Üst dil kaçıklığı:** CAD v0.1'de üst X düğümü kısa uçta (−8,5; 125, z H − 45), uzun kenarda (125; −7,5). Kaçıklık ≈ 112–113 mm; EK'teki 35 mm TAHMİN'i yanlıştı. Alt e 70 sabit tutularak:
  - üst e 70: H1750 **3,34 GEÇER**
  - üst e 113: H1500 **2,88**, H1750 **2,41 RED**
  - Belirleyici LC-K4y, orta ek bölgesi (z 740). → **Üst dil de e ≤ 70 olmalı** (kısa uç y ≤ 84, uzun kenar x ≤ 82). Emre bilezik gövdesine (y 71,5…74,5) almayı 12-10'da çizecek. EK tablosunun e 35 satırı üst dil 35 kabulüyle koşuldu; CAD v0.1'in kendi değerleri (üst ve alt 113) RED.
- **İ-37 düzeltmesi (Emre):**
  - v0.1'de UB-02 dikey kanadı x 72'den başlıyor. Yalnız-yatay-kanat bölgesi pimden 14 mm.
  - **UB-01'de bölge 117 mm** (bilezik X dili y 74…170'i dolduruyor).
  - Kısa uç kirişi N 3,48 kN; kaçıklık 17,5 / 21 mm. α: 117 mm'de **0,48**, 14 mm'de 0,52.
  - Belirleyici olan boy değil, kaçıklık momenti (N·e). UB-02'de ped teması bu momenti kısmen karşılayabilir (TAHMİN, FEA ya da detay gerekli).
  - **UB-01 RED, UB-02 şüpheli.**
- **Çözüm:** Emre'nin tercihi (b), pimi L ağırlık merkezi hizasında yatay pimli kulağa almak. Çizildikten sonra el hesabıyla kontrol edilecek.
