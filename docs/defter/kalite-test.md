# Rapor Defteri — Ayşe Koç (Kalite, Test ve Sertifikasyon Mühendisi) · `kalite-test`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

## 2026-12-02 01:10 — 7 çizim + v1.3 yöntem denetimi, test planı t1.0
- Görev: Selin Aydın — 7 çizimin (SD-DK-01, SD-DK-02, SD-DA-00, SD-DB-00, SD-AY-01 rev B, SD-DA-01, SD-BK-02) standart A/B/C denetimi; v1.3 yöntem denetimi; test planı (T-14.1, T-14.6, LC-K ölçümleri).
- Yaptıklarım:
  - 9 PDF sayfasının metni çıkarıldı; SD-DB-00 s.1, SD-BK-02 s.6 ve `SD-DB-00_detay_pim.png` görsel incelendi. SD-BK-02.py ve SD-DB-00.py koşuldu (0,0475 / 3,8975 kg, el hesabıyla ✓).
  - `v13_tam.py V2_v13_D70 1750` ve `v13_detay.py V2_v13_D70` kopyada koşuldu: repo sonuçlarıyla birebir aynı. α 2,257, S_b 3,465, λ 8,066, Rz −9174 N.
  - El hesabı: kalkma 3,7·1,81/0,73 = 9,17 kN (birebir) → pençe ≥ 18,3 kN ✓; φ_K 1+√7 = 3,65 ✓; kol basit kiriş α ≈ 2,7 brüt (script 2,26 tutucu); F3 basit kiriş α ≈ 5,5 (script 3,46 tutucu); kulak kaynağı 1,61 ve ezilme 4,37 ✓.
  - Hükümler: çizimler ŞARTLI (Kerem KARAR sonrası 5 çizim + 2 taslak), yöntem ŞARTLI, V2 v1.3 tasarım RED (detay).
  - Ana bulgular: φ_K 3,65 varsayım (T-14.6 olmadan onay yok); LC-K4 3,7 kN fiziksel üst sınır değil; teleskop tolerans zinciri eksik/çelişkili (min boşluk 0,10); BOM içerik hataları (+0,5…0,7 kg); Tablo 7.13 geçerlilik (□70×2 sınıf 3, TAHMİN); pim yayı modelde yok.
- Ürettiğim dosyalar: `docs/denetim-2026-12-02.md`, `docs/test-plani.md` (t1.0, ilk sürüm), bu kayıt.
- Ofis görüşmeleri: Kerem'e 11 bulgu (BİLGİ) → Kerem KARAR: v1.4 §15.3 T-14.6 planım aynen, §15.5 metin düzeltmeleri, R-8 köşe x ≤ 210, SD-DA-00/DB-00 rev A taslağa düştü (7 → 5), tolerans zinciri rev B'de (EN 10305-5, Z275 −0,08, doğrusallık ≤ 0,5/1000). Emre'ye rev B'ye taşınacak 5 çizim bulgusu (BİLGİ).
- Varsayımlar / TAHMİN'ler: EN 1993-1-8 Tablo 7.13 / 1-1 Tablo 5.2 sınırları hafızadan (DOĞRULANMADI); test kabul değerleri (pim ≤ 200 N, kayma ≤ 150 N, 500 N zorlama, 2000 çevrim) TAHMİN.
- Açık sorular ve riskler: Deniz'e 4 soru (denetim §2.3: BOM boy 950, ek parça 3,98 ↔ 4,43, Tablo 7.13 geçerlilik, F3 fark kaynağı). Rev B (SD-DK-01/02 rev B, SD-BK-03/04/05) denetlenmedi → denetim bekliyor. Standart uygulanabilirlik analizi (`docs/standartlar.md`) henüz yok.
- Sonraki adım: rev B denetimi (önce SD-DK-01/02 rev B, SD-BK-03); `docs/standartlar.md`; test planına T-14.1 mekanizması belli olunca ayrıntı.
