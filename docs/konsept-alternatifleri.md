# Konsept Alternatifleri — SmartDeck

| Alan | Değer |
|---|---|
| Sürüm / tarih | k1.0, 2026-11-30 (gece vardiyası) |
| Hazırlayan | Kerem Yıldız (Baş Mühendis); kurulum/kullanım görüşü Zeynep Çelik (endustriyel-tasarim, ofis mesajı 2026-11-30 ~01:05) |
| Talimat | Sami (vardiya notu 2026-11-30 madde 5): "Sadece benim anlattığım tasarıma odaklanmayın, farklı alternatifler varsa onları da değerlendirin." |
| Durum | **Karar Sami'nin.** Tüm kütle ve ölçüler TAHMİN (el hesabı, aşağıda gösterildi); hiçbiri analizden ya da CAD'den geçmedi. |

## 0. Ortak hesap tabanı
- Malzeme S350GD, ρ = 7,85 kg/dm³; kare boru kütlesi m = (b² − (b − 2t)²)·ρ·L (köşe radyüsü ihmal).
- Yük: 750 kg, şartname v1.3 (Bölüm 14). Form kilidinde aparatın yatay payı a_F = 0,25 g (LC-F1, TAHMİN).
- Dikme başına form kilidi yatay kuvveti (4 dikme): 0,25·750·9,81/4 = **460 N**, kol z_G = 1750 + 144 + 500 = 2394 mm → konsol momenti **M = 1,10 kNm** (çaprazsız konseptlerde dikme ayağında ya da tepesinde).
- K0 değerleri v1.2 analizinden (`analiz/sonuclar/v12_ozet.md`, V2), v1.3'te düşmesi bekleniyor (TAHMİN −%20…−35).
- Kurulum sütunu Zeynep'in değerlendirmesi: 1 kişi, eldivenli, el işi süresi, forklift ve streç hariç (TAHMİN).

## 1. Konseptler

### K0 — Mevcut: 2 uç ünite + X çapraz + uzun kenarda chevron kollar, teleskop (V2)
- Kaba ölçü: ünite 800 × 60 × (1000…1750); kollar 1200 boyunca.
- Kütle: **34,2 kg/ünite, 68,5 kg/set** (v1.2, analiz). v1.3 TAHMİN 23–27 kg/ünite.
- Katlanmış: 248 × 150 × 1010 mm, **37,6 L/ünite**, en uzun **1010 mm** (tel kafes ölçüsü).
- Kurulum: 17 el adımı (+4 forklift/streç), ≈ 275 s, 21 pim (V2). Tek kişi taşıması 25 kg'ın üstünde HAYIR (ISO 11228-1 referans kütle 25 kg, Zeynep).
- Forklift hatası: orta. Kollar ve X çerçeveyi kilitler; çarpma tek dikmeye gelir, yük çapraz sisteme dağılır. Kurulum devrilmesi ankrajsız RED (LC7b 0,40–0,56), çözüm: pençe sıra kilidi (T-14.1).
- Sıkışma noktaları çok: B–A kapanması, teleskop yakaları, X/kol menteşeleri.

### K1 — 4 bağımsız köşe dikmesi + üst köşe başlıkları (çaprazsız)
Her köşede pençeli tek teleskop dikme; üstte palet köşesini saran L başlık. Uzun ve kısa kenarda bağlantı elemanı yok; yatay yükü form kilidi ve dikme konsolu taşır.
- Kesit el hesabı: konsol M = 1,10 kNm, S_y = 2 → M_Ed = 2,2 kNm. □60×2 (W = 8,7 cm³) σ = 253 MPa (eksenel ve 2. mertebe hariç, pay yetersiz) → **□70×2,5 / □65×2,5** (W = 14,7 cm³, σ = 150 MPa). Konsol burkulması L_e = 2·1750 = 3500 mm: N_cr = π²EI/L_e² = 86,8 kN; N_Ed (LC6D, dikme başına ≈ 5,5 kN) × 3 = 16,5 kN → sağlar (kusur hariç).
- Kütle: dikme çifti 9,7 kg + pençe/plaka/başlık ≈ 1,5 kg = **≈ 11 kg/dikme, ≈ 45 kg/set** (K0 v1.2 setinin %65'i).
- Katlanmış: 4 çubuk 70 × 70 × 1010 + başlık → demet ≈ 160 × 160 × 1010 = **26 L/set** (K0: 75 L/set), en uzun 1010 mm.
- Kurulum: ≈ 16 adım (4 × koy, pençe, H, başlık), ≈ 170 s, tek kişi (parça ≈ 11 kg).
- Forklift hatası: **YÜKSEK risk.** Kurulum anında form kilidi yok; dikme konsoldur, eğik bırakma ya da çarpma dikmeyi devirir. 4 bağımsız H ayarı → eşleşmeme (palet eğik oturur). **Kritik açık nokta:** 1,1–2,2 kNm konsol momenti ahşap palet köşesine pençeyle aktarılmalı (100 mm kolda ≈ 11–22 kN çivi çekmesi) — EPAL çivi dayanımı bilinmiyor (şartname 6A.3), büyük olasılıkla sağlanmaz (TAHMİN).

### K2 — Tek parça katlanır kafes (akordeon/makas gövde)
İki uç ünite ve kollar tek gövde; makas düğümleriyle katlanır, iki uç aynı anda açılır.
- Kütle: ≈ 2 × K0 ünitesi − ayrılabilir uç pimleri/kulakları (≈ 2 kg) = **≈ 66 kg/set** (v1.2), v1.3 TAHMİN 46–52 kg, **tek parça**.
- Katlanmış: ≈ 1010 × 800 × 150 = **121 L/set**, en uzun 1010 mm (makasın yatay katlanması 1200 açıklığı kısaltırsa; yoksa 1200).
- Kurulum: ≈ 8 adım, ≈ 120 s ama **2 kişi** (4 el), tek kişi HAYIR.
- Forklift hatası: düşük risk (rijit tek gövde, yük dağıtır). Sıkışma: en çok (her makas düğümü).

### K3 — Kısa uçlarda katlanır yan panel (X yerine kayar sac diyafram)
Her uç ünitede iki dikme arasında, birbirinin üstünde kayan iki perfore sac panel (diyafram, X çaprazın yerine kayma rijitliği). Uzun kenar kolları K0 gibi kalır.
- Kütle: 2 sac 800 × 950 × 1,0 = 11,9 kg, %40 perforasyonla 7,2 kg; dikmeler 13,2 kg; kollar 8,2 kg; ek parçalar 4 kg → **≈ 33 kg/ünite** (v1.2 yükleriyle K0'dan hafif değil). Sac burkulması (1,0 mm, 800 mm genişlik) ve kayan panel birleşimi hesap gerektirir.
- Katlanmış: düz paket ≈ 1010 × 800 × 60 = **48 L/ünite**, en uzun 1010 mm; düz olduğu için istiflemesi çok iyi.
- Kurulum: ≈ 10 adım, ≈ 150 s, tek kişi (panel ≤ 12 kg ise).
- Forklift hatası: orta. Panel y yönünde rijit, x yönünde kol şart. Sıkışma: kayan panel kenarı "giyotin" (parmak), sac kenarları.

### K4 — Kendi tablalı yapı (4 dikme + palet ölçüsünde tabla)
Aparat üstte 1200 × 800 çelik ızgara tabla taşır; üst palet doğrudan tablaya konur. Kollar ve X yok; tabla üst çerçeve görevi görür.
- Tabla el hesabı: çevre □40×2 4,0 m = 9,5 kg + 2 enine □40×2 = 3,8 kg → **≈ 13 kg** (2 yarım tabla × 6,5 kg pimli yapılabilir).
- Dikmeler: tabla ile rijit düğümlü portal, taban mafsallı → dikme yine konsol gibi çalışır (L_e ≈ 2L) → K1 gibi **□70×2,5 / □65×2,5**, 4 × 9,7 = 39 kg; pençe/plaka 4 kg.
- Kütle: **≈ 56 kg/set** (K0 v1.2 setinin %82'si); tabla-dikme moment düğümü (4 adet) ayrıca hesap ister. Tabla sabit 40 mm yükseklik kaybı (H − 40).
- Katlanmış: tabla 1200 × 800 × 40 = 38 L + dikmeler ≈ 20 L = **≈ 58 L/set**, **en uzun 1200 mm**; set palet gibi istiflenir (tabla üstüne dikmeler).
- Kurulum: ≈ 10 adım (4 dikme + tabla forkliftle), ≈ 100 s el işi + 1 ek forklift işi; tabla tek parça ise 2 kişi.
- Forklift hatası: **EN DÜŞÜK risk** (Zeynep). Tam tabla eksantrik/eğik bırakmaya ±50 mm ve üstü tolerans verir, merkezleme tabla kenarında; üst palet köşe başlığı aramaz.

## 2. CLAUDE.md ölçüt tablosu (set başına; + iyi, 0 nötr, − kötü; tümü TAHMİN)
| Ölçüt (öncelik) | K0 mevcut (V2) | K1 4 köşe dikmesi | K2 tek parça kafes | K3 yan panel | K4 kendi tablası |
|---|---|---|---|---|---|
| 1. Güvenlik (SF, kurulum devrilmesi, forklift hatası) | 0 — SF'ler analizde geçiyor; kurulum devrilmesi pençe sıra kilidiyle çözülecek | **−** konsol dikme, kurulumda devrilme, palet köşesine 1,1–2,2 kNm moment | + rijit gövde | 0 — sac burkulması ve kayar panel birleşimi belirsiz | + tabla eğik bırakmayı tolere eder; − portal düğüm momenti |
| 2. Kompaktlık (katlanmış L / en uzun mm) | 75 L / 1010 | **+ 26 L / 1010** | − 121 L / 1010–1200 | 0 96 L / 1010 (düz, istiflenir) | + 58 L / 1200 |
| 3. Hafiflik (set kg / en ağır parça kg) | 68 / 34 (v1.3: 46–54 / 23–27) | + 45 / 11 | − 66 / 66 | 0 66 / 33 | 0 56 / 13 (tabla) |
| 4. Kurulum (adım / s / kişi; poka-yoke) | 0 17 / 275 / 1 (≤ 25 kg ise) | 0 16 / 170 / 1; 4 bağımsız H = yanlış eşleşme | − 8 / 120 / **2** | + 10 / 150 / 1 | + 10 / 100 / 1–2 + forklift |
| 5. Basitlik (parça, çeşit, kaynak) | − ~44 parça/ünite, 7 boru çeşidi, 21 pim | **+** ~6 parça/dikme, 2 boru çeşidi, 4 pim | − çok mafsal | 0 | + az parça, ama 4 moment düğümü (kaynak) |
| 6. Üretilebilirlik | + standart boru, lazer sac | + | − makas düğüm toleransları | − büyük perfore sac + kayıt rayı | + standart boru; tabla kaynaklı ızgara |
| Sıkışma noktası (Zeynep) | çok | az | en çok | giyotin kenarı | az |
| Ana risk | Kütle (12 kg hedefinin 2–3 katı) | Palet köşesine moment, kurulumda devrilme | 2 kişi şartı, hacim | Sac diyafram hesabı yok | Tabla 1200 uzunluğu, H − 40, portal düğümü |

Zeynep sıralaması (kurulum + güvenlik): **K4 > K0 > K3 > K1 > K2**.
Kerem sıralaması (CLAUDE.md öncelik sırası, TAHMİN): **K0 ≈ K4 > K1 > K3 > K2**. K1 kompaktlık ve hafiflikte açık ara en iyi, ama birinci ölçütte (güvenlik: kurulum devrilmesi ve palet köşesine moment) bugünkü bilgiyle elenir; tek kurtarıcısı köşe dikmelerini kurulumda geçici bağlayan hafif bir üst çerçeve olur ki bu K4'e yaklaşır.

## 3. Melez öneri (değerlendirmeye değer, TAHMİN)
**K4' = K0 uç üniteleri + yatay kollar yerine 2 yarım tabla.** X çaprazlar kısa uçta kalır (y rijitliği), tabla x yönünde diyafram olur ve chevron bacakları gereksizleşebilir (ünite başına −2 bacak: v1.2 BOM'unda diyag_kol 3 kademe × 2 adet = 2,83 + 2,51 + 2,20 = **−7,54 kg**). Tabla yarımı ≈ 6,5 kg eklenir → net ≈ −1 kg/ünite, ama kurulum toleransı K4 kadar iyi ve parça sayısı azalır. Analiz (yapisal-analiz) ve kurulum senaryosu (endustriyel-tasarim) ile kontrol edilmeli.

## 4. Sami'ye soru
Hangi konseptler bir sonraki tura analiz için alınsın? Öneri: **K0 (V2) ana hat + K4 ve melez K4' paralel kaba analiz**; K1 yalnız "palet köşesi moment kapasitesi" testi olumlu çıkarsa; K2 ve K3 dondurulsun.

## 5. 2026-12-11 eki — senkron teleskop + ≤ 25 kg altında temelden farklı yollar (Kerem, TAHMİN, hesapsız eleme)
Bağlam: `docs/konsept-senkron.md` §4 (16/11 zarfında teleskop dikme hiçbir malzemede S_b ≥ 3 vermiyor; ≤ 25 kg yalnız Al kapalı □ ile).
| # | Konsept | Fikir | Artı | Eksi / çözülmesi gereken |
|---|---|---|---|---|
| A5-1 | **Dikme köşe başlığına basar, X yükü paylaşır (kafes kule)** | Kısa uç düzleminde X'ler basınçta da çalışır (□ Al), dikme burkulma boyu X düğümleriyle yarıya iner | Dikme kesiti küçülür (L_b/2 → P_cr ×4) | X teleskop + senkron + mandal sayısı artar (her X'te mandal) |
| A5-2 | **Makas (pantograf) tek düzlem, dikmesiz** | Kısa uçta 2 katlı makas, üst ve altta kayar ray; yük makas düğümlerinden | Gerçek senkron (tek serbestlik derecesi), katlı çok alçak | Makas H1750'de dik açıya yakın → yanal rijitlik/burkulma zayıf; mandal kayar rayda (tek mandal tüm yükü taşır); yük zarfı alt rayı palet kenarına koyar |
| A5-3 | **Üst paleti asan "köprü" (2 ünite + uzun kenar kirişi)** | Yük köşelerde değil, kısa uç üst traversinde; dikmeler ayak izinin dışında yalnız uçlarda | Yan zarf tamamen boş, kenara kadar yük | Uç zarfı ↑ (konsept-senkron seçenek 1 ile aynı bedel); travers eğilmesi 750 kg × 800 açıklık |
| A5-4 | **Gaz yaylı dengeleme** | Senkron hareketi yay dengeler (Doleco ConnectedDeck < 44 N referansı) | Tek kişi kaldırma kuvveti ≪ 250 N | +0,8–1,5 kg/ünite (TAHMİN), −25 °C'de gaz yayı kuvveti düşer (Elif) |
Seçim Sami'nin; A5-1 ve A5-4 Emre'nin konseptlerine eklenti olarak değerlendirilebilir.
