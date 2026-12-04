# Rapor Defteri — Deniz Arslan (Yapısal Analiz ve Simülasyon Mühendisi) · `yapisal-analiz`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

## 2026-12-05 00:52 — R-15 gerçek pim geometrisi + t_cor yeniden koşusu, rev C doğrulaması
- Görev: Selin (vardiya): R-15 yeniden koşusu, rev C halka z3 doğrulaması, kısa detaylar (dil t8, R-18, R-17, R-20, R-21), Elif'e eleman kriter tablosu.
- Yaptıklarım:
  - `revC_R15.py`: §17.1 kurallarını uyguladım. X pimleri rijit bağla 57 mm içeride, kol-2 x 55 kaçık iki uçta, bacak alt pimi x 92, kol pimleri 92↔1108, t_cor, b0 76. Eksen modeliyle karşılaştırdım.
  - X uç kuvveti ×1,064 (H1750) / ×1,025 (H1000); Kerem'in ×1,156'sı fazlaydı. **Asıl etki dikmede:** X düşey bileşeni × 57 mm → dikme S_b H1750 3,22 → **2,24 RED** (K4), K4/K1b kaza sayılsa bile 2,79 RED; H1500 2,80 RED; H1000 4,31 GEÇER. **750 kg etiketi H1500–1750 için geçersiz.**
  - X kademe pimi Ø10 P8 servis 0,943 RED (t_cor) → Ø12 ile ≈ 1,13. Dikme pimi Ø16 P8 1,077 GEÇER. λ 7,65; kaza 1,89 GEÇER. Kalkma −9,20 kN → pençe ≥ 18,4 kN.
  - Dikme taraması: iç boru □65×2,5 → K4 olası 2,73, kaza ise 3,01 (H1750), H1500 3,40 GEÇER. t2,5 dış+iç: teleskop boşluğu 0 RED. Y kaçıklığı 40 + t2,5 → 3,42 (bilgi amaçlı).
  - Rev C: X kulak yüzü rev B t_cor 1,78 RED → rev C 2,08 (taban kaynağı sayılmadan) / 2,87 (kaynaklı, TAHMİN) GEÇER. BK-05 manşon 2,10, U kaynağı 2,82, sırtsız plaka 3,16 GEÇER.
  - Bacak dili t8 b25 e1 12,5: Tablo 3.9 a 0,77 ve e/d0 1,19 RED → b 28 / e1 16 → 1,14 GEÇER (Emre uyguladı). R-18 kaçık burç: X oranı 1,05 → 0,95–1,00 (sınırda) → burç ortalı olsun önerisi.
  - Eleman kriter tablosu: kütlenin %83'ü rijitlik/burkulma ile boyutlanıyor, bacak 1,71 oranla aşırı.
- Ürettiğim dosyalar: `analiz/revC_R15.py`, `analiz/revC_detay.py`, `analiz/sonuclar/revC_R15.md`, `analiz/sonuclar/eleman_kriter.md`, `analiz/sonuclar/revC_cerceve_H{1000,1500,1750}_*.json`, `revC_detay.json`.
- Ofis görüşmeleri: Elif — eleman kriter tablosu istedi, tablo + yol gönderildi. Elif bunu docs/malzeme-alternatifleri.md rev 1'e işledi (çelik gerekli 56,8 kg; A 51,6, B 45,0, C 40,9 kg). Sami A/B seçerse Al bacak □60/54/48×2,5 çerçeve koşusu benden. Emre — kol/bacak SF ve dil t8 sordu: kol 2,78, bacak 5,14 resim notuna yazıldı; dil RED → b28/e1 16 uygulandı (SD-KL-13-3, çakışma 0). İç boru □65×2,5 önerisi ve tapa (iç 60) kontrol sorusu iletildi; Emre Kerem kararını bekliyor.
- Varsayımlar / TAHMİN'ler: bacak üst pimi kol ekseninde (gerçekte −40); kol/bacak düğümü y = dikme ekseni; rev C kaynaklı kenar = iki uç yayılımı; R-18 e/2 tahmini; Ø12 P3 el hesabı (script p1 25 kullanıyor); iç boru t2,5 kütlesi.
- Açık sorular ve riskler: dikme H1750 ancak Sami karar 1(b) ile geçiyor (3,01, pay yok); X yüzü 2,08 payı az (test 6); dikmede eğilmeli basınç için test 5 ya da FEA; R-17 kovan ve R-21 buton kilidi yapılmadı; v13 basınç eşiği hâlâ mutlak.
- Sonraki adım: Kerem kararından sonra (iç boru t2,5, Ø12, burç ortalı) tam doğrulama, H1625 ve H1750 izinli yük bisection'ı; R-17, R-21; delik adımı p1'i H'ye özgü delik zincirinden okumak.


## 2026-12-03 01:10 — Rev B (a1.7) detay doğrulaması: SD-BK-03, SD-BK-05, Ø16 pim, BOM
- Görev: Selin (vardiya), Kerem öncelik sırası: manşonlu kulak, kaçık çatal, Ø16 + P8, Ayşe §2.3 + BOM (Y-3), pençe girdisi.
- Yaptıklarım (el hesabı + çerçeve; test 6/FEA bekliyor):
  - SD-BK-03: X yüzü **2,15** (Kerem TAHMİN 2,7; halka ucu etkisi), bacak 3,11, kaynak a2 4,72/6,48, Tablo 3.9 a 1,73 → GEÇER. Akma çizgisi bir-uç-serbest formülü türetildi.
  - SD-BK-05: burulma e·F_y 0,32, eğilme e·F_z 0,46 kN·m (K-2 bileşenleri tersti) → □70 τ 17 / σ 39 MPa; U kaynak 2,91; manşon +x yüzü 2,17; çerçeve e_x 52 ile dikme 1,155 → 1,126 → GEÇER.
  - Ø16: P8 1,109 (H1750), 1,31 (H1000) → GEÇER.
  - Çerçeve rev B (Ø16 + e_x 52, tam LC, H1000/H1750): α 2,257, S_b 3,38, λ 8,07, kaza 2,05; kalkma −9,58 kN → pençe ≥ 19,2 kN. v13 basınç eşiği yapay RED (yatay kol N −2,1 N → 0,754; fiziksel 1,13).
  - BOM rev B 51,96 kg/ünite (CAD dikme grupları); Ayşe §2.3 dört soru cevaplandı.
- Ürettiğim dosyalar: `analiz/revB_detay.py`, `analiz/revB_cerceve.py`, `analiz/sonuclar/revB_detay.{md,json}`, `analiz/sonuclar/revB_cerceve_H{1000,1750}_e52.json`.
- Ofis görüşmeleri: Emre — pençe sorusu (t, kavrama, bağlantı, yük yolu) → düşey çekme 19,2 kN, üst+bağlantı tahtası altı kavrama, ≥ 4900–5100 mm² temas, t10 × b80–100 S355MC, pim Ø10 ya da a3–a4 kaynak; t5 TAHMİN'i RED. Kerem — öncelik sırası alındı; sonuçlar + skor değerleri + halka z 0 önerisi iletildi (KARAR onda).
- Varsayımlar / TAHMİN'ler: k_m 0,91; plaka ucu–halka ucu 10 mm serbest kenar; e_x dört X altına (tutucu); A tepesi çatal el hesabı; pençe 1,8 kg, DK-03 0,94 kg, f_c90 3,75 MPa.
- Açık sorular ve riskler: X yüzü/BK-05 yüzü sınırda (test 6); palet çivisi sökülmesi pençe sınırı; X kademe pimi P10 1,026; φ_K ve K4 TAHMİN'leri.
- Ek (Kerem SORU, kayıttan sonra): pençe t8×b100 → bacak çekmesi SF 29,6 GEÇER; büküm SF 1,04 ve tırnak t10 kökü 1,69 (W_el, e ≈ 36 mm TAHMİN) RED → büküm köşesine +x tarafında 2 × t8 köşe lamı (≥ 40×40) ZORUNLU; ahşap 2,95 MPa GEÇER; bacak dış yüze sıfır boşlukla oturmalı.
- Sonraki adım: v13 basınç eşiğini göreli yap; SD-DK-03 kaçık çatal modeli gelince kontrol; pençe modeli doğrulaması; Ø12/D70 ve V4 v1.3.

## 2026-12-01 03:30 — V2 v1.3 (§14) yeniden boyutlandırma, φ_K, detay kontrolleri
- Görev: Selin (vardiya), Kerem öncelikleri: V2'yi §14 LC'leriyle boyutlandır; δ_st/φ_K; SD-BK-02, SD-PM-02; X krankı; LC-K5; a_F ve φ_K duyarlılığı; skor tablosu v1.3 satırı.
- Yaptıklarım:
  - `analiz/v13.py`: LC-F1/F1s/F2/F3, K1a/K1b (boş+yüklü), K2/K2b/K2c, K3a/K3b, K4 (boş+yüklü), K5; sınıf hedefleri (olası/kaza); P8–P10 servis zarfı K1a/K4 dahil; güvenlik oranı (P8–P10 hariç) ayrı; kademe başına t (t_k); X kaçıklık momenti (e_x) seçeneği. Doğrulama: dogrulama.py GEÇTİ, dogrulama_v12 8/8.
  - δ_st: çelik 0,02–0,03 mm, ahşap 0,32 mm → φ_K 32–38 / 10,5 (fiziksel değil). Kerem KARAR: δ_eş 5 mm → φ_K 3,65 + T-14.6 testi.
  - Taramalar: V2 (dikme serbest) → 60×2,5 (arayüze aykırı, iptal); dikme 60×2,0 sabit + X z50/tepe−30 (Kerem KARAR) Ø10 ve Ø12; kaza K1b+K4 satırı; a_F 0,40 (aynı kesitler).
  - Tam LC kümesi LC-F3 (direk orta yükseklik, 0,789) ve K4 karşı köşe (0,907) ile 60 dikmeyi reddetti → Kerem KARAR dikme 70×2,0/65×2,0.
  - Sonuç D70: 47,18 kg/ünite; α 2,26 (kol, K1b), S_b 3,46 (dikme, F3), λ 8,07; izinli 750 kg tüm H (GEÇİCİ); kalkma −9,17 kN (K4 boş) → pençe ≥ 18,3 kN; dikme pimi P8 0,998 (sınırda).
  - Detay: SD-BK-02 boru yüzü S 0,94 (X) / 1,33 (bacak) RED, kaynak a1,5 X'te 1,61 RED; SD-PM-02 kaynak 2,28, boru yüzü 1,59 (izin 0,8 kN); X kol-2 krank e=52 α 1,36 RED.
  - LC-K5: pençesiz 0,03–0,64 (T-14.1 zorunlu); pençeli tek ünite pençe 5,09 kN → 3,34 geçer.
- Ürettiğim dosyalar: `analiz/v13.py`, `analiz/v13_tarama.py`, `analiz/v13_tam.py`, `analiz/v13_detay.py`, `analiz/sonuclar/v13_ozet.md`, `tarama_V2_v13*.{csv,json}`, `V2_v13_D70*_H*.csv`, `ozet_V2_v13_D70*.json`, `bom_V2_v13_D70*.csv`, `v13_detay_V2_v13_D70.json`; `docs/skor-tablosu.md` v1.3 satırları.
- Ofis görüşmeleri: Kerem — LC uygulama kabulleri (7 madde KARAR, K4 boş+yüklü, P8 zarfına K1a/K4), φ_K bazı 3,65 KARAR, G-4(c) iptal, dikme 60 sabit → X z50/tepe−30 → dikme 70×2,0 KARAR, Ø12 ve kaza satırı istendi. Emre — SD-BK-02 kaynak iki yüz × 40, a = 1,5 (DÜZELTME), SD-PM-02 a1,5, SD-DB-00 = A ile ortak parçalar, L kılıf/kızak yok; G-4(c) kaçıklık 100/152 mm (iptal).
- Varsayımlar / TAHMİN'ler: v13_ozet.md §7 (a_F, δ_eş, h, K2 dağılımı, kuvvet değerleri, pençe 17 kN, ahşap modülleri, PM-02 1 kN).
- Açık sorular ve riskler: SD-BK-02 kulak çözümü (manşon/burç) Emre; X kol-2 krankı yerine burç/pul; P8 dikme pimi 0,998 kararı (Kerem); pençe 18,3 kN (Emre P-3); φ_K testi; K3a/K3b fiziksel test olmadan açık.
- Sonraki adım: φ_K 6,3/10,3 kütle taraması (dikme 70+ ve Ø16 pim adayları); Ø12 + D70 tam doğrulama; V4 aynı paket; kulak manşonu el hesabı / FEA; X kaçıklığı tam çerçevede (coz_x_kacik).
