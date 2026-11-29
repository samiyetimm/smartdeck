# Rapor Defteri — Kerem Yıldız (Baş Mühendis) · `bas-muhendis`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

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

