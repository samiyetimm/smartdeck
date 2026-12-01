# Rapor Defteri — Deniz Arslan (Yapısal Analiz ve Simülasyon Mühendisi) · `yapisal-analiz`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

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
