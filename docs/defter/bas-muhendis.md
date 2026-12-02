# Rapor Defteri — Kerem Yıldız (Baş Mühendis) · `bas-muhendis`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

## 2026-12-03 01:20 — Rev B doğrulamasının entegrasyonu, a1.8, şartname v1.5, kalite kapısı (3 çizim), pençe kararları
- Görev: Selin Aydın (Ar-Ge Lideri) — Emre/Deniz'e arayüz öncelikleri; Emre'nin teslimine kalite kapısı; Deniz sonuçlarına göre karar; skor tablosu V2; entegrasyon raporu.
- Yaptıklarım:
  - Gece başı öncelik mesajları (Emre, Deniz; "geometri değişirse ikimize aynı anda yaz" kuralı).
  - Deniz rev B doğrulaması → KARAR: SD-BK-03 (X 2,15 / bacak 3,11), SD-BK-05 (2,91 / 2,17), Ø16 P8 1,109 GEÇER kabul (test 6 şart); K-2 tahminimin bileşen hatası kabul edildi; pençe ≥ 19,2 kN; halka z 3 + taban kaynağı rev C adayı (Emre: 10 mm dikiş erişimi; sıra önerisi kaydedildi).
  - Arayüzler a1.8 §5.5 (M-7, M-4a/b, K-2, K-5, K-6, M-3b, P-2, P-3, P-5, P-6); şartname v1.5 §16 (pençe 19,2 kN, T-14.6/7 pençe çekme testi, test 6 kapsamına BK-05); kararlar +5.
  - Kalite kapısı: SD-DB-00 rev B, SD-BK-05, SD-BK-03-1 — 1. tur 8 bulgu, 2. turda hepsi kapandı → **3 ÇİZİM**; güncel toplam 9. SD-BK-04 iptal (= SD-BK-03-1, çeşit −1).
  - Pençe: P-2 dış yüz 8 mm istisnasız → bacak t8; Deniz t8 kontrolü büküm SF 1,04 RED → P-6 2 × t8 köşe lamı zorunlu, sıfır boşluk.
  - Skor tablosu V2 rev B: 51,96 kg (pençe CAD ile ≈ 52,6), α 2,257, S_b 3,38, λ 8,07, ≥ 57 L / 1000 mm, 750 kg GEÇİCİ.
- Ürettiğim dosyalar: `docs/arayuzler.md` (a1.8), `docs/sartname.md` (v1.5), `docs/kararlar.md` (+5), `docs/skor-tablosu.md`, `docs/inceleme-2026-12-03.md`, `docs/entegrasyon/2026-12-03.md`.
- Ofis görüşmeleri:
  - Deniz Arslan: rev B sonuçları → KARAR kabul; halka z 0 önerisi → rev C; pençe t8 sorusu → büküm/tırnak RED, lam önerisi → KARAR P-6.
  - Emre Kaya: pençe 19,2 kN KARAR; halka 10 mm sorusu → dikiş erişimi, rev C sırası; 3 sayfa inceleme + ortaklaştırma (a)(b) KARAR → düzeltildi, antet "K. Yıldız"; P-2 sorusu → KARAR seçenek (2).
- Varsayımlar / TAHMİN'ler: kaza sınıfı ≈ 40 kg (35 + rev B ekleri); pençe moment kolu 36 mm (Deniz); lamlı büküm ≥ 3; pençe palet tarafı kapasitesi bilinmiyor.
- Açık sorular ve riskler: test 6 (2,15 / 2,17 sınırda); pençe palet çivi sınırı (R-13); S_b 3,38 + SD-DK-03 kaçık çatal (R-14); teleskop 0,02 mm (R-11, Elif 3. gece bekliyor); ürün katlı zarfı yok (R-12); Ayşe 8 sayfa denetim birikimi; Sami'nin 3 kararı.
- Sonraki adım: Ayşe denetimi bulgularını çözmek; pençe (lam + SD-AY-03) incelemesi; Sami kararları gelirse v1.6.

## 2026-12-02 01:00 — a1.7 (manşon, kaçık çatal, Ø16), şartname v1.4, rev B kalite kapısı, Ayşe denetiminin çözümü
- Görev: Selin Aydın (Ar-Ge Lideri) — Emre'nin çizim incelemesi; manşonlu X kulağı ve kol-2 arayüz kararları (a1.7); şartname v1.4; Ayşe bulgularının çözümü; entegrasyon raporu.
- Yaptıklarım:
  - Arayüzler a1.7: manşon L 73×73×3 halka z 10–190 (SD-BK-03/03-2/04, L kılıf rev B aynı profil), kulak 60×37×4; kol-2 kaçık kutu çatal SD-BK-05 (konsol pim + ara burç RED: 0,29 kN·m Ø10'da); dikme pimi Ø14 → Ø16 (P8 4 duvar kuralı, ≈ 1,14); R-8 ≥ 120 mm.
  - El hesabı ön kontrolleri (Deniz doğrulaması bekliyor): boru(manşon) yüzü X ≈ 2,7, bacak ≈ 3,9, kaynak ≈ 3,2; kaçıklık dikmede τ ≈ 22 / σ ≈ 27 MPa.
  - Şartname v1.4 §15: dikme bazı, T-14.1 yeni tanım + kabul ölçütleri, T-14.6 (Ayşe planı, 6 test), R-8 (köşe x ≤ 230), §15.5 v1.3 metin düzeltmeleri.
  - Kalite kapısı: rev B 14 bulgu (İ-1…3, G-1/2, R-1…R-11), hepsi kapandı → 5 ÇİZİM (SD-DA-00 rev B, SD-DK-01/02 rev B, SD-DA-01 rev B, SD-BK-03). Ayşe Ç-4 ile rev A SD-DA-00/SD-DB-00 taslağa düştü (yay A2; 01.12 kapımda kaçırmıştım).
  - Ayşe'nin 11 bulgusu: çözüm tablosu (şartname + Emre KARAR + Deniz'e devir). Skor tablosu V2 a1.7 satırı (≈ 50 kg TAHMİN, ≥ 57 L dikmeler CAD).
- Ürettiğim dosyalar: `docs/arayuzler.md` (a1.7), `docs/sartname.md` (v1.4), `docs/kararlar.md` (+4), `docs/inceleme-2026-12-02.md`, `docs/skor-tablosu.md`, `docs/entegrasyon/2026-12-02.md`.
- Ofis görüşmeleri:
  - Emre Kaya: manşon M-1 + L 73 sorusu → KARAR (boy 180, tek profil); kol-2 konsol pim/kaçık çatal sorusu → KARAR kaçık kutu çatal; Ø16 KARAR; parça ayrımı (BK-03 ortak) → kabul; render ön bulguları İ-1…3 ve resim bulguları G/R → hepsi kapandı; kontrol onayı verildi. SD-DB-00 rev B/BK-05 resmi sonraki geceye.
  - Ayşe Koç: 11 bulgu (rev A ŞARTLI, v1.3 ŞARTLI) → KARAR mesajıyla çözüm; T-14.6 planı şartnameye girdi; rev B denetimi sonraki geceye.
- Varsayımlar / TAHMİN'ler: manşon ve kaçık çatal el hesapları (Tablo 7.13 sınırda); Ø16 P8 ≈ 1,14; kütle ≈ 50 kg; kaza sınıfıyla ≈ 38 kg; T-14.6 değerleri; doğrusallık ≤ 0,5/1000.
- Açık sorular ve riskler: Deniz doğrulaması (R-9); teleskop min boşluk ≈ 0,02 mm (R-11); katlı hacim CAD ≥ 57 L (R-12); R-8 alt yük geri çekilmesi; pençe 18,3 kN; Sami'nin 3 kararı.
- Sonraki adım: SD-DB-00 rev B / BK-04/05 / pim grubu incelemesi; Deniz sonuçlarıyla a1.8; Sami kararlarını işleme.

## 2026-12-01 03:30 — B dikmesi arayüzü (a1.3–a1.6), kalite kapısı (7 çizim), v1.3 sonuçlarının entegrasyonu
- Görev: Selin Aydın (Ar-Ge Lideri) — Emre'ye SD-DB-00/SD-DK-03/pençe arayüz girdileri (a1.3), Deniz'e v1.3 öncelikleri; Emre'nin çiziminin tasarım incelemesi; Deniz'in v1.3 sonuçlarının değerlendirilmesi; entegrasyon raporu.
- Yaptıklarım:
  - Arayüzler a1.3 → a1.6: B dikmesi B-1…B-9 (ray yok, L kılıf yok, kayma pahı 1,5×45°, katlı A–B 105, T-14.1 yeniden tanım), köşe başlığı C-1…C-9 (H_gerçek = H + 3), pençe P-1…P-4 (≥ 18,3 kN), X kol düzlemleri (R-8: alt yük kısa uçta ≥ 113 mm geri), kaynak a 1,5, X kulağı z 50 / tepe − 30, dikme □70×2,0 / □65×2,0.
  - KARAR'lar (10 mesaj): G-4 (c) iptal → (a); bacak kulağı z 150; φ_K tasarım bazı 3,65 + test; dikme 60×2,5 iptal (I-01 boşluğu 0); X z 50; dikme 70/65; P8 zarfı korunur; krank yok.
  - Kalite kapısı: SD-DB-00, SD-AY-01 rev B, SD-DA-01, SD-BK-02 → ÇİZİM (10 bulgu, hepsi aynı gece kapandı). Toplam 7 çizim, "denetim bekliyor", STEP yok. Rev B gerekiyor (dikme 70).
  - v1.3 değerlendirmesi (Deniz): V2 47,18 kg (v1.2 34,24), min α 2,26 / S_b 3,46 / λ 8,07, izinli yük 750 kg tüm H (GEÇİCİ), katlı 43,7 L / 1020 mm (tel kafes). 4 detay RED. LC-F1 payı etkisiz; kütleyi LC-K belirliyor; kaza sınıfı seçeneği ≈ 35 kg.
  - LC-F1 kaynak araması (1 web araması): aparat payı için literatür değeri bulunamadı; 0,25 g TAHMİN kalır, artık kütleyi etkilemiyor.
- Ürettiğim dosyalar: `docs/arayuzler.md` (a1.6), `docs/kararlar.md` (11 satır), `docs/inceleme-2026-12-01.md`, `docs/entegrasyon/2026-12-01.md`.
- Ofis görüşmeleri:
  - Emre Kaya: B dikmesi 4 soru → KARAR (ray yok, L kılıf yok, ortak parçalar, T-14.1 delik yok); G-4 (c) geometri → (a)'ya dönüş; X kol düzlemleri → R-8; bacak z 150; inceleme R-1…R-8, D-1…D-3 → hepsi giderildi, antet "K. Yıldız".
  - Deniz Arslan: LC uygulama 7 madde → kabul + 3 ek; φ_K ACİL → tasarım bazı 3,65 + test (KARAR); 60×2,5 → arayüz çelişkisi, iptal; X z 50 / tepe − 30 → KARAR; dikme seçenekleri → 70/65 KARAR; kesin sonuçlar alındı.
- Varsayımlar / TAHMİN'ler: φ_K 3,65 (δ_eş 5 mm), a_F 0,25 g, LC-K değerleri, kaza sınıfı ≈ 35 kg, □70 katlı zarf ≈ 52,6 L (dikmeler), L kılıf 75×75×3.
- Açık sorular ve riskler: kütle 47 kg (R-1); R-8 alt yük geri çekilmesi; φ_K testi; 4 detay RED; Sami'nin 3 kararı (sınıf, akış, konsept) cevapsız.
- Sonraki adım: şartname v1.4 (T-14.1, T-14.6, φ_K, P8, R-8 kullanım koşulu); Emre rev B + SD-DK-03 incelemesi; Sami kararlarını işleme.

## 2026-11-30 02:10 — Parça ağacı, şartname v1.3 (form kilidi + LC-K), konsept alternatifleri, ilk çizim kalite kapısı, entegrasyon
- Görev: Selin Aydın (Ar-Ge Lideri) — vardiya notu 2026-11-30: parça ağacı/SD numaraları + arayüzler (V2/V4), şartname v1.3, en az 2 alternatif konsept (Sami talimatı), Emre'nin çıktısına tasarım incelemesi (kalite kapısı), entegrasyon raporu.
- Yaptıklarım:
  - Referans varyant **V2** (KARAR; V4 S_b 3,001, halat TAHMİN; dikme ve ayak ikisinde aynı). Parça ağacı + SD-<alt montaj>-<no> numaraları, ortak parçalar (SD-DK-01/02, SD-AY-01 A–B ortak), dikme/ayak ölçüleri ve arayüz/tolerans tablosu I-01…I-11 (`docs/arayuzler.md` a1.0 → a1.2). İlk mesaj Emre'ye ~13. dakikada.
  - KARAR'lar: z referansı (plaka 0–3, yuva z 908), iç boru delikleri üstten 92 + k·125, iç boru 950 → 997 (H1000 sert dayama, sıkışma açıklığı 47 mm), kulak SD-BK-02, dış yüz çıkıntısı ≤ 8 mm, pim ekseni x (uç gömme, yay gövdesi +x), malzeme S350GD+Z275 (L kılıf, plaka), forklift çarpması 2,5 kN, TK1 ≈ 6 kN sıyrılma, D akışında TK1 yok (geçici), X kulak çakışması için geçici (c).
  - Şartname v1.3 §14: LC3/4/5/LC6H kaldırıldı; LC-F1 (aparat payı 0,25 g TAHMİN), LC-F2 (≤ 13 mm boşluk kapanması), LC-F3 (direk 1,84 kN); streç film yapısal değil; kullanım koşulu 7 madde + etiket metni; LC-K1a/b/c, K2/K2b/K2c, K3a (15 mm, φ_K 3,6 TAHMİN)/K3b (50 mm), K4 (3,7 kN tek başlık), K5 (kurulum devrilmesi, pençe sıra kilidi), LC-T koşullu; "olası/kaza" sınıfı [SAMİ KARARI]; T-14.1…T-14.5.
  - Konsept alternatifleri K1 (4 köşe dikmesi ≈ 45 kg/set, 26 L), K2 (tek kafes ≈ 66 kg, 2 kişi), K3 (yan panel ≈ 33 kg/ünite), K4 (kendi tablası ≈ 56 kg/set, en iyi forklift toleransı), melez K4' (−7,54 kg bacak, +6,5 kg yarım tabla); el hesapları dosyada; CLAUDE.md 6 ölçüt tablosu.
  - Tasarım incelemesi: ilk kontrolde 8 bulgu (iç boru kesitte görünmüyor, yazı/ölçü çakışmaları, yanlış kesit dairesi, malzeme tutarsızlığı, izdüşüm sembolü, kesit izi, katlanmış/kurulum pozu eksik); Emre iki turda giderdi. Sonuç: **SD-DK-01, SD-DK-02, SD-DA-00 = ÇİZİM** ("kontrol eden: K. Yıldız", "denetim bekliyor"); diğerleri taslak.
  - Entegrasyon raporu: 9 çelişki ve çözümü, sayısal durum, 7 risk, Sami'ye 3 karar.
- Ürettiğim dosyalar: `docs/arayuzler.md`, `docs/sartname.md` (v1.3 §14), `docs/konsept-alternatifleri.md`, `docs/inceleme-2026-11-30.md`, `docs/entegrasyon/2026-11-30.md`, `docs/kararlar.md` (7 satır), `docs/gorevler.md`.
- Ofis görüşmeleri:
  - Emre Kaya: parça no/ölçü KARAR'ı → kabul, modelledi; kulak ve z referansı önerisi → kabul; pim çıkıntı bütçesi → pim düzenini değiştirdi (ilk düzen mekanik olarak çalışmıyordu, kendisi düzeltti) → kabul; H1000 sıkışma → iç boru 997; inceleme bulguları İ-1…İ-5, B-1…B-4 → giderildi; G-4 X kulak çakışması → geçici (c), yarın.
  - Zeynep Çelik: konsept görüşü (K4 > K0 > K3 > K1 > K2) ve pim ekseni (x) → dosyaya işlendi; R/D akışı → iki akış yazıldı, Sami kararı; forklift girdileri K1–K7 → LC-K'ya işlendi; TK1 D erişimi → geçici karar; 13 mm/yüz kısıtı → şartname §14.3-7.
- Varsayımlar / TAHMİN'ler: a_F = 0,25 g; LC-K değerlerinin çoğu (2,5 kN raf emsali EN 15512 DOĞRULANMADI, δ_st 5 mm, μ 0,5, h 15/50 mm); EN 12195-1 boşluk sınırı DOĞRULANMADI; konsept kütleleri el hesabı; kaza sınıfı S ≥ 1,0 plastik önerisi.
- Açık sorular ve riskler: R/D akışı (Sami); kaza sınıfı (Sami); konsept seçimi (Sami); kütle 12 kg hedefinin 2–3 katı; LC-F1/F2 değerleri literatürsüz; D'de TK1 yok → LC2u; G-4 (c) eksantriklik; SD-DA-01/SD-AY-01/SD-BK-02 resimleri incelenmedi.
- Sonraki adım: SD-DA-01/AY-01/BK-02 incelemesi; Sami kararlarını şartnameye işleme; arayuzler a1.3 (B dikmesi, köşe başlığı SD-DK-03, pençe + sıra kilidi, katlama düzeni şartları G-4/G-5); Deniz'e v1.3 analiz paketi.

