# Rev B (a1.7) detay doğrulaması — Deniz Arslan, 2026-12-03

**Durum: el hesabı + çerçeve modeli. Test 6 / FEA bekliyor** (Gmsh/CalculiX yok). Formül biçimleri EN 1993-1-8 metninden bu ortamda okunmadı → DOĞRULANMADI (Ayşe denetimi).
Scriptler: `analiz/revB_detay.py` (detaylar + BOM), `analiz/revB_cerceve.py <H> <e_x>` (çerçeve, dikme pimi Ø16 + X kaçıklığı). Ham sonuçlar: `revB_detay.json`, `revB_cerceve_H1000_e52.json`, `revB_cerceve_H1750_e52.json`.
Kuvvetler: v13 tam LC kümesi (`v13_detay_V2_v13_D70.json`): X ucu 9,75 kN, bacak ucu 6,96 kN (LC-K4, olası). Hedef S ≥ 2,0 (akma), burkulma ≥ 3,0, P8–P10 ≥ 1,0 (servis).

## 1. SD-BK-03 manşonlu kulak (L73×73×3 halka z 10–190, kulak 37×60×4 S355MC)
| Kontrol | X kulağı (A, +y) | Bacak kulağı (+x) | Kerem TAHMİN | Hüküm |
|---|---|---|---|---|
| Manşon yüzü, çekme (halka tek başına, plaka ucu halka ucuna 10 mm → bir uçta yayılım yok) | **2,15** | 3,11 | 2,7 / 3,9 | GEÇER (X sınırda) |
| Manşon yüzü, halka ucu sürekli/kaynaklı olsaydı (bilgi) | 3,08 | 4,46 | — | — |
| Kulak–manşon kaynağı a2, 2×60 | 4,72 | 6,48 | 3,2 | GEÇER |
| Plaka Tablo 3.9 a (≥ 1, S = 2 dahil) / c | 1,73 / 4,33 | 1,90 / 5,04 | — | GEÇER |
| Plaka ezilme 1,5·t·d·f_y | 4,37 | 6,12 | — | GEÇER |
| Halka–boru çevre kaynağı a1,5 (tek uç, 3 yüz) | 8,9 | 11,7 | — | GEÇER |
| Halka köşe dikişi a2 | 25,6 | 40,3 | — | GEÇER |

Yöntem: yüz dayanımı akma çizgisi (rijit bölgeler, c_opt = b/2): iki uçta yayılım P = 8m(h/b + 2) (Tablo 7.13 biçimi), bir uç halka ucunda P = 8m((h+a)/b + 1), m = f_y t²/4; k_m 0,91; moment kapasitesi 0,5·N·h; doğrusal etkileşim. Kerem'in (3/2)² × 1,3 ölçeklemesi halka ucu etkisini (X plakası z 20–80, halka z 10'dan başlıyor) içermiyordu → 2,7 değil **2,15**.
Geçerlilik (Ayşe Y-4): halka b0/t0 = 24,3 ≤ 35, c/t = 21,3 ≤ 33ε = 27,0 → sınıf 1, aralık içinde. Ama halka köşe dikişli ve içinde boru var (sürekli RHS değil) → test 6 / FEA şartı sürer.
**Öneri (KARAR Kerem):** halkayı z 0'a uzatıp alt ucunu SD-AY-01 taban plakasına çevre kaynakla bağlamak X yüzünü 2,15 → ≈ 3,1'e çıkarır (+≈ 0,04 kg). Zorunlu değil; X kulağı 2,15 ile geçer.

## 2. SD-BK-05 kaçık kutu çatal (B alt ucu, kol-2, e_x = 52 mm)
Kaçıklık: r = (52, 0, 0), F birim düzleminde (y–z) → **burulma T = e·F_y, eğilme M_y = e·F_z.** Kerem K-2'de bileşenler ters atanmış (7,6 kN burulmaya). θ zarfı (H1000 38,4°, H1750 23,6°): F_y 6,06 kN, F_z 8,93 kN → **T = 0,32 kN·m, M_y = 0,46 kN·m**.
| Kontrol | Değer | Hüküm |
|---|---|---|
| Dikme dış boru □70×2, yalnız kaçıklık | τ **17,0** MPa, σ **38,8** MPa (TAHMİN 22 / 27) | bilgi |
| A tepesi iç boru □65×2 (SD-DK-03 entegre çatal) | τ 19,9 MPa, σ 45,2 MPa | bilgi (çerçeve dışı, el hesabı) |
| **Çerçeve, e_x = 52 dahil** (dikme oranı, H1750, LC-F3 B1) | 1,155 → **1,126** (S_b 3,46 → 3,38) | GEÇER |
| Kutu–manşon U kaynağı a2 (y 17 düşey 60 + z 20/z 80 yatay 2×56) | **2,91** (f_w 148 N/mm) | GEÇER |
| Manşon +x yüzü (kutu moment çifti çekmesi 5,4 kN, a = 10) | **2,17** | GEÇER (sınırda) |
| Kutu kesiti (4 mm kapalı kutu) | 19,4 | GEÇER |
| Halka–boru burulma aktarımı (tek uç a1,5) | 10,5 | GEÇER |
| Dış plaka Tablo 3.9 a | 1,73 (≥ 1) | GEÇER |
Model kabulü (v13.coz_x_kacik): e_x dört X alt ucuna (A_x1, B_x1) +x yönünde uygulanıyor; gerçek rev B'de kol-2 B altı + A tepesi. A kol-1 altına fazladan moment → toplam tutucu; A tepesi iç boru ayrıca el hesabı (yukarıda).

## 3. Dikme pimi Ø16 (delik Ø16,5) + P8 — çerçeve koşusu (e_x 52 dahil)
| H | Dikme pimi en kötü | P8 servis | X kademe pimi (değişmedi) |
|---|---|---|---|
| 1750 | **1,109 (P8)** | **1,109** (TAHMİN 1,14; Ø14: 0,998) | 1,026 (P10) |
| 1000 | 1,315 (P2, LC-K3a) | ≥ 1,31 | 1,254 (P10) |
**GEÇER.** P1–P7 hepsi P8'den büyük. e1 45 ≥ 1,2·16,5 = 19,8; p1 125 ≥ 2,2·16,5 = 36,3. Dikme oranındaki 1,155 → 1,126 düşüşü kaçıklık + Ø16,5 delik net kesitinin birlikte etkisi (ayrıştırılmadı).

## 4. Çerçeve özeti rev B (Ø16 + e_x 52, tam LC kümesi, H1000 ve H1750)
| Büyüklük | H1750 | H1000 | Not |
|---|---|---|---|
| α_min (olası) | 2,257 (yatay kol 1, K1b, eğilme) | 2,252 | ≥ 2,0 GEÇER |
| S_b (gerçek basınç üyeleri) | **3,38** (dikme B1, LC-F3) | 4,55 (dikme, K3a) | ≥ 3,0 GEÇER |
| λ_cr,sis | 8,07 (K4) | 28,9 | GEÇER |
| Kaza en kötü | 2,05 | 2,37 | GEÇER |
| Kalkma Rz_min | **−9,58 kN** (K4 B2 y− boş; v1.3: −9,17) | −6,30 | **pençe ≥ 2 × 9,58 = 19,2 kN** (kaçıklık dahil, tutucu) |
**Kod uyarısı (v13 sınıflaması):** script yatay kol 1'i K1b'de "basınçlı" sayıp α 2,26 / 3,0 = 0,754 veriyor; üye ekseni kuvveti **N = −2,1 N** (kaçıklıkla işaret değiştiriyor; e_x = 0'da −0,1 N). Eşik `N < −1 N` mutlak → yapay. Fiziksel olarak eğilme üyesi: oran 2,26/2,0 = 1,13 (v1.3 ile aynı). Düzeltme önerisi (sonraki gece, kendi kodum): basınç eşiği göreli (|N| > 0,01·N_pl ya da N/N_cr > 0,01).
İzinli yük 1,75 m: **750 kg (GEÇİCİ)** — değişmedi (bu düzeltmeyle; pençe ve φ_K testi açık).

## 5. BOM düzeltmesi (Ayşe Y-3) — rev B
| Kalem | kg |
|---|---|
| X + kollar boru (BOM satırları, değişmedi) | 27,22 |
| SD-DA-00 A grubu (CAD rev B: DK-01, DA-01, AY-01, BK-03, PM-02) | 6,21 |
| SD-DB-00 B grubu (CAD rev B: DK-01, AY-01, BK-03/04/05, PM-02) | 6,31 |
| SD-DK-02 iç boru ×2 (CAD, **L 997**) | 7,63 |
| SD-PM-01 Ø16 ×2 (CAD) | 0,65 |
| X/kol pimleri Ø10 ×19 (TAHMİN 0,05) | 0,95 |
| SD-DK-03 + A tepesi kaçık çatal (TAHMİN) | 0,94 |
| Üst uç kulakları (TAHMİN) | 0,25 |
| SD-AY-02 pençe ×2 (TAHMİN, t10 × 80) | 1,80 |
| **Toplam / ünite** | **51,96** (rev A BOM 47,18; Ayşe düzeltmesi ≈ 47,8; Kerem a1.7 TAHMİN ≈ 49) |
Fark: manşon + kutu çatal + Ø16 (≈ +2,6 kg), iç boru L997 (+0,36), pençe 1,5 → 1,8, köşe başlığı/kaçık çatal tepe (+0,9). Model ölçümü (CAD) %63 kütleyi kapsıyor; X/kol boruları hâlâ BOM formülü (CAD modelleri gelince değiştirilecek).

## 6. Ayşe §2.3 soruları
1. **İç boru 950:** `bom.py` boyları `GEO.teleskop_bilgi` ile hesaplıyor: L_s = (L_max + (n−1)·bindirme)/n — tüm kademeler eşit; `parametreler.DK2_L` (997, Kerem KARAR) okunmuyor. Düzeltme: rev B'de dikme kütlesi CAD'den alındı (§5), 997 ile 3,81 kg/adet. `bom.py` rev A sonuçları için düzeltilmedi (tarama ile karşılaştırılabilirlik).
2. **"Ek parçalar 3,98 kg":** `parametreler.EK_KUTLE_UNITE` sözlüğünün toplamı (0,70+0,38+1,50+0,60+0,50+0,30). `bom.py` "pimler + klipsler 0,60" satırını atlayıp yerine 21 × 0,05 = 1,05 kg pim yazıyor → CSV 3,38 + 1,05 = **4,43**. v13_ozet'teki 3,98 yanlış etiket; 47,18 toplamı 4,43 ile doğru. L pabuç 50×50×3 / 0,70 kg eski (CAD SD-DA-01 rev B L73×3 0,99 kg) ve SD-PM-02 eksikti → rev B toplamında (§5) CAD değerleri kullanıldı.
3. **Kesit sınıfı / b0/t0:** v1.3 SD-BK-02 kontrolünde **yapılmadı** (ve b0 = 60 sabit kalmıştı; □70 için b0 = 70 → N_Rk %4 düşük; SD-BK-02 zaten RED, rev B'de iptal). Rev B'de yük taşıyan yüz 3 mm halka: b0/t0 24,3, c/t 21,3 ≤ 27,0 → sınıf 1, Tablo 7.13 aralığında. Halka sürekli RHS olmadığı için test 6/FEA şartı kalır.
4. **LC-F3 S_b 3,46 vs basit kiriş ≈ 5,5:** ana fark eşzamanlı **eksenel basınç + ikinci mertebe büyütme** (α kapalı formu N/N_cr ile M'yi büyütür; dikme N ≈ 1,0 g yüklü üst palet payı) ve **teleskop bindirme bölgesindeki kesit (iç □65, W %16 düşük) + ilk kusur e0 (L/200 + eklem kusuru)**; teleskop kırığı δ katkısı ikincil (TAHMİN — ayrıştırma koşusu yapılmadı, bilgi amaçlı — güvenli yönde).

## 7. Açık riskler
- X kulağı yüzü 2,15 ve BK-05 manşon +x yüzü 2,17: sınırda, yalnız el hesabı → **test 6** (1:1 manşonlu kulak, X yönünde çekme ≥ 2 × 9,75 kN) şart; öneri halka z 0 + taban plakasına kaynak.
- Pençe talebi 18,3 → **19,2 kN** (kaçıklık dahil, tutucu). Asıl sınır palet çivisi sökülmesi (okunmadı) → gerçek EUR palet köşesiyle pençe çekme testi.
- X kademe pimi P10 1,026 (servis, sınırda; değişmedi).
- φ_K 3,65 ve K4 3,7 kN TAHMİN'leri (Ayşe Y-1, Y-2) kütleyi belirlemeye devam ediyor.
- A tepesi kaçık çatal (SD-DK-03) modellenmedi; iç boruda τ 20 / σ 45 MPa ek gerilme — SD-DK-03 modeli gelince kaynak/yüz kontrolü.
