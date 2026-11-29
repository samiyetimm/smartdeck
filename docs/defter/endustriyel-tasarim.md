# Rapor Defteri — Zeynep Çelik (Endüstriyel Ürün Tasarımcısı) · `endustriyel-tasarim`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

## 2026-11-30 02:10 — Kurulum senaryosu, forklift poka-yoke, sıkışma listesi, etiket taslağı
- Görev: Selin Aydın (Ar-Ge Lideri), Sami'nin 2026-11-30 talimatı (vardiya-notu madde 3 ve 5).
- Yaptıklarım:
  - Kurulum senaryosu V2 bazında (Kerem KARAR). Ortak rampa bölümü: 16 adım, 356 s. R akışı (rampada sar, istifi bütün taşı) **19 adım, ≈ 606 s (10,1 dk)**; D akışı (üst palet dorsede konur) **19 adım, ≈ 491 s (8,2 dk)**. 31 el işlemi (21 pim + 4 pençe + 2 kilit + 4 TK1), 1 kişi + forklift. Bütün süreler TAHMİN.
  - Söküm: 15 adım, ≈ 330 s. Boş set saklama: dik istifte 12 set/EUR palet ayak izi (1154 mm), yatık istifte 9 set; duvarda 150 mm/ünite (TAHMİN, kesit 250 × 150 varsayımı).
  - Akışı belirleyen bulgu: form kilitli sırada bir yüze kalan boşluk ≈ 13 mm/yüz. Dorse içinde ünite kurulamaz, streç film de sarılamaz. Ayak izinden taşma ≤ 10 mm olmalı.
  - Forklift: rijit köşe başlığı yalnız ±15 mm ve ±1,2° yakalar (45° pah, 10 mm dışa, R ≥ 3). Operatör sapması TAHMİN ±25–50 mm, yani rijit başlık tek başına yetmez. Ek önlemler: sarı-siyah bant, ▲ merkez okları, iki aşamalı iniş, komşu paleti kılavuz kullanma; yaylı kanat (G2) Sami'ye alternatif. LC-K girdileri: merkezleme 2,2–3,7 kN, sürtme 2,9 kN, 3° eğik, düşürme 13–15 / 50 mm, kanca kuralı.
  - Sıkışma: 12 nokta (EN ISO 13854:2019 boşlukları). En kritik üç: S1 üst palet iniş bölgesi, S2 iç boru düşmesi (47 mm), S3 B → A kapanma ve X makası.
  - Etiket/piktogram taslak panosu: A3, 220 dpi. Read ile açıp okunaklılığını kontrol ettim.
- Ürettiğim dosyalar: docs/kurulum-senaryosu.md, docs/sikisma-noktalari.md, docs/gorseller/etiket-taslak-2026-11-30.png (+ .py).
- Ofis görüşmeleri:
  - Kerem Yıldız:
    - Varyant sorusu: V2 baz (KARAR); R ve D iki akış olarak yazılır, K-13.6 yeniden açıldı.
    - Konsept görüşü K0–K4: sıralamam K4 > K0 > K3 > K1 > K2. K1 forklift hatasında riskli, K2 tek kişiyle kurulamaz.
    - Pim ekseni x (KARAR).
    - Forklift girdileri şartname v1.3 §14.4'e işlendi. TK1 elle devreye alınacak, sıyrılma ≈ 6 kN; benim önerdiğim ≤ 1,5 kN RED (LC2u).
    - H1000 açıklığı 47 mm (KARAR, iç boru 997 mm).
  - Emre Kaya:
    - Dikme ölçüleri: □60/□55 × 2,0, L kılıf 3 mm dışarıda.
    - Renkler eşleşti: aynı RAL/hex, k = 0 beyaz … k = 6 siyah.
    - Pim düzeni: baş x = 0'da gömme (çıkıntı 5 mm), halka +x tarafında, detent yok.
    - Sıkışma önlemleri modele işleniyor: 47 mm ölçü çizgisi, pah notu.
- Varsayımlar / TAHMİN'ler: bütün süreler; operatör doğruluğu; μ ahşap–çelik 0,3–0,5 (EN 12195-1 Ek B ile doğrulanmalı); iniş hızı 0,45–0,55 m/s; katlı kesit 250 × 150; EN ISO 13857 ≤ 4 mm değeri bellekten yazıldı (DOĞRULANMALI).
- Açık sorular ve riskler:
  - D akışında uzak 2 TK1 diline erişim yok (Kerem'e iletildi).
  - Ünite 34,2 kg > 25 kg (ISO 11228-1): tek kişi taşıyamaz, teker ya da 2. kişi gerekir.
  - R akışında 2,5 m'lik istifin streçle sarılması için yardımcı araç gerekir.
  - H1000'de el için 100 mm boşluk yok; önlem yalnız tutma kuralı ve piktogram.
  - Hiçbir çıktı onaylı değil (Ayşe denetimi yok).
- Sonraki adım: katlı poz modeli gelince saklama sayısını kesinleştirmek; AK1 kam kolu sıkışma ölçüleri; prototip kullanıcı ve forklift testi planı (§8); R/D seçiminden sonra etiket metnini sabitlemek.

