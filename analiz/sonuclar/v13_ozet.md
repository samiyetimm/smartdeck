# v1.3 yeniden boyutlandırma özeti — V2 (şartname §14 yük durumları, §13 yöntemi)

Deniz Arslan (yapisal-analiz), 2026-12-01 gecesi. **Denetim bekliyor** (Ayşe Koç bu gece çalışmadı) — "onaylı" değildir (CLAUDE.md kural 2). Hesaplar fiziksel testin yerini tutmaz. FEA yok (gmsh/CalculiX yok): detaylar kapalı form, "FEA bekliyor".

Kaynak dosyalar: `analiz/v13.py` (LC'ler + kontroller), `analiz/v13_tarama.py` (kesit taraması), `analiz/v13_tam.py` (tüm LC × tüm H + izinli yük + BOM + LC-K5), `analiz/v13_detay.py` (SD-BK-02, SD-PM-02, X krankı). Sonuçlar: `tarama_V2_v13*.{csv,json}`, `V2_v13_D70_H*.csv`, `V2_v13_D70b_H*.csv`, `ozet_V2_v13_D70.json`, `ozet_V2_v13_D70b.json`, `bom_V2_v13_D70*.csv`, `v13_detay_V2_v13_D70.json`. Doğrulama testleri koşuldu: `dogrulama.py` GEÇTİ, `dogrulama_v12.py` 8/8.

## 1. Sonuç (V2, v1.3 bazı — Kerem KARAR'ları 2026-12-01, geçici)
| Büyüklük | v1.2 | **v1.3 (D70)** | Not |
|---|---|---|---|
| Dikme | 60×2,0 / 55×2,0, Ø14 | **70×2,0 / 65×2,0**, Ø14 (boşluk 0,5/taraf korunur) | LC-F3 + LC-K4; 60 dış boru ile çözüm yok |
| X + bacak (aynı set, S6) | 50×1,5 / 3 kademe | **50×2,5 / 45 / 40**, Ø10 | X/bacak pim P8–P10 servis zarfı (K1a/K4 kuvvetleri, Kerem isteği) ve LC-K4 (X basınç) |
| Yatay kol | 30×1,5 / 2 | **40×1,5 / 35** | LC-K1b (1 kN kol ortasında yanal) |
| X bağlantıları | alt z 100, üst tepe−60 | **alt z 50, üst tepe−30** (Kerem KARAR, arayüz a1.5) | Dikme momentini azaltır (aşağıda) |
| **Ünite kütlesi** | 34,24 kg | **47,18 kg** (BOM; ek parçalar 3,98 kg TAHMİN) | 12 kg hedefinin 3,9 katı. v1.3 beklentisi (23–27 kg) **tutmadı**: LC6H kalktı ama LC-K (forklift hatası) yükleri daha ağır |
| Katlanmış (tel kafes) | 248×150×1010, 37,6 L | 268×160×1020, **43,7 L**, en uzun 1020 mm | CAD-taslak dikmeler A+B: 46,1 L (Emre, 60'lık dikmeyle) |
| Min α (akma, olası LC) | 3,23 | **2,26** (Yatay kol 1, LC-K1b kol ortası y+, H1750) | hedef ≥ 2,0 |
| Min S_b (basınçlı üye α, olası) | 3,23 | **3,46** (Dikme B1, LC-F3 direk z≈836 y+, H1750) | hedef ≥ 3,0 |
| λ_cr,sis min | 10,17 | **8,07** (LC-K4 B2 y+ yüklü, H1750) | hedef ≥ 3,0 |
| Kaza LC (K3b) min α | — | 5,62 (Dikme A2, uzun kenar düşmesi φ 5,58) | hedef ≥ 1,0 |
| Pim P1–P7 (güvenlik) | ≥ 1,12 | ≥ 1,0 (en kötü güvenlik oranı 1,128 = yatay kol üyesi) | |
| Pim P8–P10 (servis: sökülebilirlik) | — | **dikme Ø14 P8 = 0,998 (H1750) — sınırda RED**; X uç P10 1,03 | K1a/K4 kuvvetleri kütleden bağımsız → etiketle düzelmez. Çözüm: Ø14 burcu / dış boruda yerel takviye ya da P8'i yalnız LC1/LC6/F1/F2'ye bağlamak (Kerem kararı) |
| 1,75 m izinli yük | 750 (GEÇİCİ) | **750 kg** (GEÇİCİ: ankraj/pençe doğrulanmadı; P8–P10 hariç güvenlik kriteriyle) | Tüm H'de 750 (aşağıda) |
| Ayak kalkması | −8,76 kN (LC6H) | **−9,17 kN** (LC-K4 B2 y+ BOŞ) | Pençe 17 kN TAHMİN < 2 × 9,17 = 18,3 kN → **pençe ≥ 18,3 kN şartı** (Kerem P-3, Emre) |
| Tepe kancası en büyük | 3,09 kN | 1,62 kN (LC2u y−) | LC6H kalktı |
| Belirleyici LC | LC6H | Dikme: LC-F3 (1,155); X: LC-K4 (1,172); kol: LC-K1b (1,128); bacak: LC-K4 (1,78); dikme pimi: P8 servis (0,998) | oran = kapasite/hedef, ≥ 1 geçer |

İzinli yük (kg, GEÇİCİ), tüm LC, gerçek kütleyle yeniden çözüm (25 kg ızgarası): H1000 750 · H1125 750 · H1250 750 · H1375 750 · H1500 750 · H1625 750 · H1750 750. Etiketi kütle değil LC-K kuvvetleri (sabit) belirliyor; 750 kg'da bile güvenlik oranları ≥ 1,06.

## 2. Duyarlılıklar ve alternatif satırlar (Sami/Kerem kararları için)
| Satır | Değişiklik | Sonuç | Ünite kütlesi |
|---|---|---|---|
| A | v1.3 baz (yukarıda) | geçer (P8 0,998 sınırda) | **47,2 kg** |
| B | Tüm Ø10 pim → Ø12 (X, bacak, kol; perforasyon Ø12,5), dikme 60 taramasında | X/bacak yine 50×2,5 (55×2,0'da LC-K4 üye oranı 0,854); yatay kol 40×1,5 | −1,0 kg (60 dikmede 44,4 → 43,4; perforasyon artışı) → D70'te ≈ 46,2 kg (TAHMİN) |
| C | LC-K1b + LC-K4 "kaza" sınıfı (S ≥ 1,0; P8 zarfından da çıkar) | X/bacak 45×1,5, kol 35×1,5 | 60 dikmeyle çerçeve 32,4 kg → **≈ 35 kg (TAHMİN, dikme F3 için 70 kalırsa)**. LC-F3 olası kaldıkça dikme 70 gerekir |
| D | a_F = 0,15 / 0,25 / 0,40 g (LC-F1) | 0,40 g taraması 0,25 ile **aynı kesitler** (tur 0); F1 hiçbir grupta belirleyici değil; D70'te F1s (0,40 g) güvenlik oranı ≥ 1 | **değişmez** (47,2). 0,15 g daha hafif yapamaz (F1 belirleyici değil). Literatür değeri yok → test önerisi duruyor ama kütleyi etkilemiyor |
| E | φ_K = 6,3 (δ_eş 1,1 mm) | D70 H1750 K3a oranı 0,66 (dikme pimi; dikme üyesi 0,99) | **"yarın"**: dikme ≥ 70×2,5 + Ø16 dikme pimi gerekir (TAHMİN ≈ +5 kg → ≈ 52 kg) |
| F | φ_K = 10,3 (yalnız çelik+ahşap δ_st 0,34 mm) | D70 K3a oranı 0,40 (dikme üyesi 0,60) | **"yarın"**: tek dikme ≈ 2,5× kapasite; 80×3 sınıfı (TAHMİN ≥ 60 kg) — pratikte RED |
| G | X bağlantıları z 100 / tepe−60 (v1.2), 60 dikme | dikme oranı LC-K4 0,846 (B1 altı, X alt ucu yatay bileşeni × 100 mm) | z 50 / tepe−30 ile 60 dikmede K4 ≥ 1,0; F3 yine 0,789 → 70 dikme kararı z'den bağımsız |
| H | Dikme seçenekleri (F3 / K4 oranı, H1750) | 60×2,0: 0,789/0,907 · 60×2,5 (arayüze aykırı): 0,972/1,153 · **70×2,0: 1,155/1,270** · 70×2,5: 1,418/1,478 | dikme çifti 13,16 / 16,30 / 15,54 / 19,28 kg |

## 3. LC-K3a δ_st ve φ_K (Kerem isteği: iki satır)
| δ_st bazı | δ (mm) | φ_K (h = 15 mm) |
|---|---|---|
| Yalnız çelik (çerçeve, merkezi 1,0 g, iş-eşdeğer çökme) | 0,022 (D70) / 0,030 (v1.2 kesit) | 37,6 / 32,6 |
| Çelik + iki palet ahşabı (el hesabı: üst tahta eğilmesi 0,21, takoz 0,03, kol teması 0,01, alt palet ayak altı 0,08; E90 300 MPa, E0 11 000 MPa TAHMİN) | 0,34 | 10,5 |
| **Tasarım bazı (Kerem KARAR): δ_eş = 5 mm** (koli esnekliği + yerel ezilme, TAHMİN) | 5,0 | **3,65** (K3b, h = 50: 5,58) |
Hız duyarlılığı (δ = 0,35): v 0,5 m/s → φ 10,3; 0,3 → 6,3; 0,2 → 4,5; 0,1 → 3,0. Doğrusal-elastik çarpma formülü bu kadar rijit bir sistemde fiziksel değildir; tepe kuvvetini yükün kendi esnekliği belirler → **T-14.6 düşürme/oturtma testi şart** (φ_K ölçülmeden onay yok); aşılırsa elastomer ped (δ ≥ 5 mm, −25 °C/sürünme testi).

## 4. LC-K5 kurulum devrilmesi (D akışı = rampada kurulum, §3.1 adım 3–15; rijit cisim, ünite 47,2 kg)
| Ara konum | M_stab/M_dev | Hüküm |
|---|---|---|
| Tam kurulu boş sistem, pençesiz (1 kN kol + 0,3 kN tepe) | 0,64 | < 1,5 → pençesiz kurulum YASAK (T-14.1 sıra kilidi) |
| Tek ünite açık, kollar bağlı değil, pençesiz, düzlem dışı (x) dışa / içe | 0,03 / 0,06 | Kendiliğinden durmaz → T-14.1 zorunlu |
| Tek ünite, pençesiz, ünite düzleminde (y) | 0,32 | aynı |
| Katlı ünite köşeye konmuş, pençe kapanmadan (taban 150, TAHMİN) | 0,11 | elle tutulur; kurulum adımı 3–4 "bir el üniteyi tutar" |
| **Tek ünite açık, pençeli** (0,3 kN × 1,75 m; pençe hattı plaka kenarından 50 mm, TAHMİN) | pençe çekmesi 5,09 kN/pençe | 17 kN / 5,09 = **3,34 ≥ 2 geçer** |
| Tam sistem pençeli, LC-K4 boş (en büyük kalkma) | 9,17 kN | 17 / 9,17 = 1,85 < 2 → **pençe ≥ 18,3 kN** |

## 5. Detaylar (kapalı form, FEA bekliyor; `v13_detay_V2_v13_D70.json`; a = 1,5 Emre/Kerem D-2)
En büyük uç kuvvetleri (olası LC, H1000/1750): X 9,75 kN (LC-K4 B2 y+ yüklü), bacak 6,96 kN (LC-K4 A2 x+ yüklü).
| Kontrol | X kulağı | Bacak kulağı | Hedef |
|---|---|---|---|
| Plaka ezilmesi 1,5·t·d·f_y | 4,37 | 6,12 | ≥ 2 |
| Tablo 3.9 a / c (geometri) | 1,73 / 2,88 | 1,90 / 3,36 | ≥ 1 |
| Plaka net kesit | 8,6 | 12,0 | ≥ 2 |
| Köşe kaynağı a1,5, 2×40 (kesme + moment F·22) | **1,61** | 2,18 | ≥ 2 |
| **Boru yüzü** (Tablo 7.13 boyuna plaka, 2 mm duvar; N + M doğrusal) | **0,94** | **1,33** | ≥ 2 |
**SD-BK-02 RED**: 2 mm boru yüzü kulak kuvvetini taşımıyor (X'te S < 1). Öneri (Emre/Kerem): kulakları boruya saran U-kelepçe/manşon plaka (yükü yan duvarlara verir) ya da X pimini dikmeden geçen burçla taşımak (çift kesme, 2 duvar); kulak boyu 40 → 80 yalnız ≈ ×1,6 kazandırır, yetmez. Kaynak a1,5: X'te 1,61 → manşon çözümünde dikiş boyu artar.
- **SD-PM-02** (Ø28 gövde, L87, a1,5, serbest uçta 1,0 kN yanal TAHMİN): kaynak 2,28 geçer; boru yüzü momenti 1,59 < 2 → izinli yanal kuvvet 0,80 kN (S=2). Öneri: gövdenin uç tarafına destek (ikinci kaynak/semer) ya da etiket "pim gövdesine basma/yaslanma yok". Yük kaynağı TAHMİN.
- **X kol-2 krankı e = 52 mm** (Kerem/Emre, a1.5): N = 9,75 kN (K4) ile krank uç momenti N·e: α dış kademe 2,08, iç kademe 1,36 (kaçıksız 3,52); hedef 3,0 → **RED**. Krank yerine kol-2 ucunda pim üzerinde ara burç/pul (kaçıklık pimde, üyede moment yok) ya da kol-2 düzlemini kulakta kaydırmak önerilir. Tam çerçeveye kaçıklık momenti eklenmedi (v13.coz_x_kacik hazır; e_x=0 bazı).

## 6. Yöntem kararları (bu koşu; denetim incelemeli)
1. LC uygulaması (Kerem ile ofiste, KARAR 00:3x): K2 3 takoz noktasına 1/3 ve 1/4-1/2-1/4 (TAHMİN) + 0,1 g kol seviyesinde; K4 3,7 kN + 60 mm kol momenti, boş ve yüklü (1,0 g) — belirleyici çoğunlukla YÜKLÜ (X, dikme), kalkmada BOŞ; K1a/K1b boş ve yüklü, K1a z = 100 ve ≈ 400 düğümleri; F2 doğrusal çerçevede 13 mm tepe ötelemesine kadar (V2 rijit: a_F2 = 0,8 g sınırına takılıyor, yani F2 ≡ 0,8 g merkezi yatay; teleskop/pim boşluğu modelde yok → gerçek a_F2 daha küçük, muhafazakâr); F3 dikmede z = 400 / H/2 / H, x ve y ±.
2. Sınıflar: olası α ≥ 2 (çekme/eğilme), basınçlı üye α ≥ 3, λ ≥ 3, pim P1–P10 ≥ hedef; kaza (K3b) α ≥ 1, λ ≥ 1, pim ≥ 0,5 (SF 1), W_el ile — plastik rezerv kullanılmadı (muhafazakâr).
3. P8–P10 servis zarfı: LC1, LC6, LC-F1, LC-F2, LC-K1a, LC-K4 (Kerem isteği). İzinli yük P8–P10 hariç güvenlik oranıyla aranır (P8–P10 kütleden bağımsız forklift kuvvetlerine bağlı); P8–P10 ayrıca raporlanır.
4. Tarama H1750'de azaltılmış LC kümesiyle (28 LC) yapıldı; tam küme (≈190 LC) tarama kümesinin kaçırdığı LC-F3 orta yükseklik ve K4 karşı köşelerini gösterdi → dikme kararı tam kümeyle verildi. Tarama ikiye bölme ile (uygunluk kütleyle tekdüze kabulü, TAHMİN).
5. Kademe başına t (`t_k`) analizde `geometri.kesitler` sarılarak desteklendi (cad/ dosyası değiştirilmedi).
6. X kulağı z 50 / tepe−30 geometrisi analizde `z_x_alt`, `dz_x_ust` ile; CAD (SD-DA-00/DB-00 rev B, SD-DK-03) Emre'de.
7. H_gerçek = H_nominal + 3 mm (başlık kapak plakası, Kerem) ihmal edildi.

## 7. TAHMİN listesi
a_F = 0,25 g; δ_eş = 5 mm (φ_K 3,65); h_K3a 15 mm; h_K3b 50 mm; K2 takoz dağılımı; F_D 1,84 kN; K1a 2,5 kN, K1b 1,0 kN, K4 3,7 kN (μ 0,5); LC-K5 0,3 kN / 1 kN, pençe hattı 50 mm, pençe kapasitesi 17 kN; ahşap E90/E0; SD-PM-02 yanal 1,0 kN; kaynak a1,5 (çizim), S355MC kulak; ek parçalar 3,98 kg; birim fiyatlar.

## 8. Hüküm
V2 (v1.3, D70) **çerçeve olarak şartları sağlıyor** (α 2,26 / S_b 3,46 / λ 8,07; izinli 750 kg tüm H, GEÇİCİ) ama **RED** kalemleri var: (1) SD-BK-02 boru yüzü (S 0,94 / 1,33 < 2), (2) X kol-2 krankı (α 1,36 < 3), (3) dikme pimi P8 servis 0,998 (sınırda), (4) pençe kapasitesi 17 < 18,3 kN (TAHMİN). Kütle 47,2 kg/ünite — 12 kg hedefinden çok uzak; kütlenin ana sürücüleri LC-K4 (3,7 kN başlık sürtmesi) ve LC-F3 (direk teması) ile P8 servis zarfı. Sami'nin "forklift hata sınıfı" kararı (satır C) kütleyi ≈ 12 kg düşürür.

## 9. Test önerileri (Ayşe Koç / Sami; para harcama kararı Sami'nin)
1. T-14.6 oturtma/düşürme testi: 750 kg tipik yük (koli + palet), 15 mm eşdeğer düşüş (0,5 m/s iniş), kol ve dikme ayak kuvveti ölçümü → φ_K (3,65 varsayımı).
2. Köşe başlığı sürtme testi: μ ölçümü (ahşap–galvaniz, kuru/ıslak), 3,7 kN varsayımı.
3. Kulak (SD-BK-02) 1:1 çekme/basma testi 60/70×2,0 boru üzerinde: boru yüzü göçme kuvveti (hesap 6,8 kN/plaka).
4. Pençe çekme testi ≥ 18,3 kN.
5. Dikmeye direk teması: 1,84 kN orta yükseklikte yatay, kalıcı şekil değiştirme ve pim sökülebilirliği.
