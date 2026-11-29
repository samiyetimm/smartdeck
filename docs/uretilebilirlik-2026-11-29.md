# Üretilebilirlik (DFM) Raporu — V2 / V3 — 2026-11-29 (gece vardiyası)

Hazırlayan: uretilebilirlik. Durum: **ÖNERİ.** Analiz & Optimizasyon ve Kalite Denetçi'den geçmedi (CLAUDE.md kural 2). Karar Sami'nin.
Tüm fiyatlar **TAHMİN**: 2026 Avrupa, 1.000 set/yıl (= 2.000 ünite), ağ kapalı, tedarikçi teklifi yok. Bu fiyatlar yalnızca varyantları karşılaştırmak içindir.
Standart değerleri: standart metinleri bu çalışmada açılamadı. Bu yüzden bunlar genel mühendislik bilgisidir ve **DOĞRULANMADI** diye işaretlidir.

Girdi: `docs/sartname.md` v1.1, `docs/skor-tablosu.md`, `cad/parametreler.py`, `analiz/bom.py`, `analiz/sonuclar/bom_V2.csv`, `bom_V3.csv`, `V2_H1750.csv`, `V3_H1750.csv` (+ H1000).
Yeni script: `analiz/pim_standart.py` (< 1 s sürer, çerçeve çözücüsünü çalıştırmaz, CSV okur). Kullanım: `python3 analiz/pim_standart.py [--kaynak DIZIN]`.

> **Veri bütünlüğü uyarısı (Ar-Ge Lideri için):** Bu vardiyada `analiz/sonuclar/V2_H1750.csv` ve `V3_H1750.csv` commit edilmemiş bir çalıştırmayla en az iki kez yeniden yazıldı (02:31). Bir okumada V2 X SF = 1,83, sonraki okumada yine 2,23 çıktı. V3 şu an SF_akma 1,94 gösteriyor; HEAD'de 2,07. LC1 statik dahil tüm LC'ler yaklaşık %3–5 düştü. H1000 ile diğer H dosyaları değişmedi. Bu tablo, değiştirilmiş bir parametreyle yapılmış tek seferlik bir çalıştırmanın temel CSV'nin üzerine yazdığını gösteriyor (`varyant_analiz.analiz()` her zaman `<V>_H<H>.csv` yazıyor). Bu rapordaki pim hesapları **HEAD (commit 65b7b3f) sürümüyle** yapıldı. Bu sürüm skor tablosuyla tutarlıdır. Güncel dosyalarla yapılan duyarlılık sonucu da aşağıda verilmiştir. Hangi ajanın neyi değiştirdiği bulunmalı ve dosya ya geri alınmalı ya da skor tablosu güncellenmelidir.

---

## 0. Özet

**En önemli 5 öneri** (kütle ve maliyet ünite başına; 2 ünite = 1 set):

| # | Öneri | Kütle | Maliyet (TAHMİN) | Öncelik gerekçesi |
|---|---|---|---|---|
| 1 | **Dikme perforasyon adımını 25 → 31,25 mm yap** (= 125/4, H ızgarasına oturur). Ø14 pimde EN 1993-1-8 Tablo 3.9 uç mesafesi şartı 25 mm adımda çekmede sağlanmıyor (a = 10,5 mm < 12,7 mm). | +0,32 (V2) / +0,34 (V3) kg | −0,7 € (daha az delik) | Güvenlik (1) |
| 2 | **Pimleri 2 çeşide indir: Ø10 + Ø14, X teleskobunu bir kademe büyüt** (V2 X 40/35/30 = bacakla aynı boru seti, V3 X 45/40/35/30 = bacakla aynı). Kritik eleman olan X'in SF'si 2,23 → ≥ 2,36 (V2), 2,07 → ≥ 2,28 (V3) olur. | +0,45 / +0,55 kg | −1,5 / −1,3 € pim; boru çeşidi −1 | Güvenlik (1) + Basitlik (5) |
| 3 | **Teleskop borular yalnız önceden galvanizli (Sendzimir) olsun, sıcak daldırma olmasın** (S350GD+Z275 ya da +ZM). Kesme ve kaynak yerleri rötuşlanır. Sıcak daldırma, t = 2,0 mm dikme çiftinde (45/40) teleskopu sıkıştırır (en kötü durumda −0,1 ile −0,4 mm girişim) ve delikleri daraltır. | 0 | Sıcak daldırmaya göre −8 ile −20 €/ünite | Üretilebilirlik + işlev |
| 4 | **Kaynakları 30'dan 7'ye indir:** X, kol ve bacak uçlarında kaynaklı kulak yerine boru ucunu ezip delmek (−10 kaynak). Ayrıca dikme tepe ve taban kulaklarını tek bir lazer kesim ve bükümlü "tepe başlığı" ile "taban başlığı" parçasında toplamak (−13 kaynak). | −0,25 kg | yaklaşık −19 €/ünite | Basitlik (5) + Üretilebilirlik (6) |
| 5 | **Kol kesitini 30×1,5 / 25×1,5'ten 35×1,25 / 30×1,25'e geçir**, X ve bacakla aynı boru ailesi olsun. Ayrıca X, bacak ve kol (V2) için **ortak boy** kullan (aynı boru kesim boyu). Profil çeşidi V2'de 8 → 5, V3'te 10 → 7 olur. Boru kesim boyu çeşidi V2'de 10 → 5, V3'te 13 → 9 olur. | +0,22 (V2) / +0,34 (V3) kg | Tedarikte asgari sipariş riski azalır, ≈ 0 € | Basitlik (5) + Üretilebilirlik (6) |

**Pim standardizasyon sonucu:** Önerilen **S6 = Ø10 + Ø14** (2 çeşit). Dikmede Ø14 kalır, X, kol, bacak ve uç pimleri Ø10 olur, X bir kademe büyür. V2 ve V3'te H1750 ve H1000'de bütün kontroller ≥ 2,0 çıkıyor. V3'ün güncel (değişmiş) CSV'siyle de sonuç 2,13 ile UYGUN.
- Tümü Ø12 (1 çeşit): **S350GD ile yetmez**. Dikme ezilmesi SF 1,99, X net kesiti 1,53–1,65. Dikmede S420GD ya da daha yüksek mukavemetli çelik (ezilme ×1,20 → 2,39) ve X'te +5 mm ile mümkün olur (S7). Bu sürüm 25 mm adımda Tablo 3.9'u da sağlar.
- Ø10 + Ø14, X'i büyütmeden: **YETMEZ**. Ø10,5 delik 25×1,25 iç X kademesinin net kesitini fazla azaltıyor (SF 1,94 / 1,80).
- Kütleyi artırmayan alternatif: S8 = Ø8 + Ø10 + Ø14 (3 çeşit, uç pimi Ø12 → Ø10). Ünite başına −0,24 kg, HEAD verisiyle UYGUN, ama X'te emniyet payı artmıyor.

**Standart dışı ölçü ve risk uyarıları:**
1. **t = 2,0 mm dikmede 5 mm adımlı iç içe teleskop (45/40, V3'te 40/35):** nominal çap boşluğu 1,0 mm. Hassas boru toleransıyla (EN 10305-5, TAHMİN ±0,25) en kötü durumda +0,1 mm kalıyor, yani sıkışma riski var. EN 10219 toleransıyla (±0,5) −0,4 mm girişim çıkıyor, yani boru girmez. **Sıcak daldırmayla kesin sıkışır.** t = 1,25 ve 1,5 sorun değil.
2. **45×45, 35×35 ve t = 1,25 mm EN 10219 yapı borusu stok serisinde yaygın değil** (TAHMİN). Bunlar EN 10305-5 / önceden galvanizli hassas boru serisinin ölçüleridir. S350GD+Z bu seride stok kalite değildir, fabrika siparişi ve asgari sipariş miktarı gerektirir (TAHMİN).
3. Analiz modelindeki teleskop boşluğu δ = 5 − 2t nominal alınmış. Tolerans dahil en büyük boşluk t = 1,25 için 3,25 mm (+%30), t = 2,0 için 1,9 mm (+%90). **X zaten kusurla kritik**, SF 2,07–2,23. → analiz-optimizasyon tekrar hesaplamalı (HESAP-BEKLİYOR).
4. Ø14,5 delik ve 25 mm adımda komşu delikler arası köprü 10,5 mm kalıyor. Ticari perfore teleskop borulardaki köprüden (≈ 14 mm, TAHMİN) dar. Bu, öneri 1'deki konu.

---

## 1. BOM gözden geçirme

### 1.1 Eksik ya da toplu girilmiş kalemler

`bom.py`'deki ek parçalar 5 satırda toplu olarak giriliyor ("kulaklar" 1 adet × 0,5 kg gibi). Fiziksel parça sayısı da bu yüzden düşük çıkıyor: skor tablosunda 44 / 56, gerçek sayı yaklaşık 100 / 120 (TAHMİN, 1.4).

| Kalem | BOM'da | Öneri (ünite başına, TAHMİN) | kg | € |
|---|---|---|---|---|
| Pim tutucu | "yaylı kilitli pim + kayış" 1,2 €/adet | ISO 2341-B çatal pimi ve DIN 11023 tel halkalı kilit (Klappsplint). Tek parça, eldivenle kullanılabilir, halka iç çapı ≥ 30 mm (sartname 9.2). Bilyalı hızlı pim −25 °C'de buzlanır ve 3–8 €/adet tutar; önerilmez. R-klips (DIN 11024) kaybolur, kayışla bağlanmalıdır. | gerçek pim kütlesi +0,31 (V2) / +0,46 (V3) | Ø10 ≈ 1,1, Ø14 ≈ 1,6 |
| Zincir/ip bağlantısı | pim fiyatının içinde | Pim başına ayrı satır olmalı: Ø1,5–2 galvanizli çelik tel, PU kaplı (PVC −25 °C'de sertleşir) ve krimp. Bağlantı noktası perforasyon deliği olur, ek parça gerekmez. | 0,01 × pim sayısı | 0,35 × pim sayısı |
| Tapa / kılavuz burcu | yok | Dikme dış borusunun üst ağzına POM ya da PA12 kılavuz bilezik (su ve buz girişini keser, eli korur). Teleskop boşluğu küçük olduğu için t = 2,0 dikmeye sığmaz; ancak ağız dışına geçen bir yaka (manşet) olabilir. 4 adet (V3'te 6). PA6 kullanılmamalı (sartname 9.1). | 0,04 | 1,0 (V3 1,5) |
| Burç | yok | Gerekmiyor (S6 ile dikmede Ø14 ezilmesi 2,32). Burç kaynak ya da presle takma işlemi demektir, önerilmez. | — | — |
| AK1 pençesi | 1,5 kg × 4 €/kg = 6 € (2 ayak) | 10 mm lazer kesim pençe, kam kolu (5 mm lazer kesim ve plastik tutamak), kam pimi ve mafsal pimi: ayak başına 4 parça. Kütle kabulü makul (sartname 6A). Fiyat düşük kalmış. | 0 | +3,0 |
| Kaynaklı plakalar | L pabuç 0,70, ayak plakaları 0,38, kulaklar 0,50 kg | Kütleler el hesabıyla tutarlı: 50×50×3×300 → 0,69 kg; 100×80×3 → 0,19 kg × 2; 19 kulak × ≈ 0,028 kg. **Eksik olanlar:** B köşe başlığı ve menteşesi (6.3.1/6.3.6) ile TK1 tepe kancası × 2 (≈ 0,15 kg/kanca, sartname 6.3). | +0,55 | +3,5 |
| Etiket | 1,5 € | Darbeye ve soğuğa dayanıklı alüminyum ya da laminasyonlu polyester etiket (9.4'teki 6 madde) + 14 renk noktası. Kademe numaraları zımbalama kalıbında kabartma olarak çıkar, ek maliyeti yoktur. | 0 | +1,5 |
| Kaynak | 20 nokta × 0,5 € | Gerçekçi sayı 30 nokta (1.4). Galvaniz rötuşu dahil yaklaşık 1,0 €/nokta. | 0 | +20 |
| Perforasyon | 0,6 €/m | 4 yüz, 25 mm adım: metrede 160 delik. CNC boru zımbası ya da çok zımbalı kalıpla 1,0–2,0 €/m. Tüp lazerle ≈ 5–6 €/m (TAHMİN, pahalı). 1,5 €/m alındı. V2'de 13,2 m, V3'te 14,3 m perfore boru var. | 0 | +11,9 / +12,9 |
| Montaj | 6 € | 21–27 pim ve kayışı, 2 AK1, etiket. Yaklaşık 20–25 dakika × 25 €/saat (Doğu AB) ya da 40 €/saat (Batı AB). | 0 | +4 / +5 |
| Perforasyon kütle hatası | `geometri.perf_orani` tüm gruplarda Ø10,5 deliği kullanıyor | Dikmede gerçek delik Ø14,5 → dikme kütlesi 0,68 kg (V2) / 0,74 kg (V3) fazla hesaplanmış. | −0,68 / −0,74 | 0 |

**Düzeltilmiş kaba toplam (TAHMİN):**

| | BOM kg | Düzeltilmiş kg | BOM €/ünite | Düzeltilmiş €/ünite | €/set | Önerilerle (1–5) €/set |
|---|---|---|---|---|---|---|
| V2 | 23,69 | **≈ 24,1** | 102 | **≈ 152** | **≈ 305** | ≈ 265 (24,9 kg) |
| V3 | 25,73 | **≈ 26,3** | 115 | **≈ 169** | **≈ 339** | ≈ 300 (27,2 kg) |

Sıralama değişmiyor: V3, V2'den ≈ +34 €/set ve +2,2 kg daha pahalı ve ağır. Farkın nedeni dikmede 1 kademe ve X'te 1 kademe fazla olması, ayrıca +6 pim ve kayış. Önerilerle kütle +0,7–0,9 kg artıyor: bunun 0,32 kg'ı güvenlik (öneri 1), 0,45–0,55 kg'ı X emniyet payı ve pim birliği (öneri 2). Maliyet ise ≈ −40 €/set düşüyor.

### 1.2 Birim fiyat varsayımlarının değerlendirmesi (tümü TAHMİN)

| Parametre | bom.py | Değerlendirme | Gerekçe |
|---|---|---|---|
| EUR_KG_BORU 1,6 €/kg | makul | aralık 1,3–2,0 | Önceden galvanizli bobin ≈ 0,8–1,0 €/kg + hassas boru imalatı. Yıllık ≈ 38 t, 8–10 ölçüye bölünce ölçü başına ≈ 4–5 t: küçük müşteri sayılır, üst banda yakın olur. |
| EUR_KG_BORU_S550 2,1 €/kg | makul | +%25–35 | S550GD hassas boruda stokta yoktur, fabrika siparişi gerekir. |
| EUR_M_PERFORASYON 0,6 €/m | **düşük** | 1,0–2,0 €/m | Bkz. 1.1. Bobini borudan önce delmek (ticari perfore boru yöntemi) 0,2–0,5 €/m'ye iner, ama ölçü başına onlarca ton asgari sipariş ister. |
| EUR_KESIM 0,4 €/parça | makul | 0,3–0,6 | Testere ya da tüp lazer ve çapak alma. |
| EUR_PIM 1,2 €/adet | düşük-makul | 1,1–1,6 + kayış 0,35 | Standart katalog parçası (ISO 2341-B + DIN 11023). |
| EUR_KG_SAC_PARCA 4,0 €/kg | makul | 3–6 €/kg | Lazer, büküm, kaynak ve sıcak daldırma galvaniz (küçük parça, parti işi). |
| EUR_KAYNAK 0,5 €/nokta | **düşük** | 0,8–1,2 (rötuş dahil) | Elle MIG, kısa dikiş, parça bağlama ve rötuş 1–2 dakika × 40 €/saat. |
| EUR_MONTAJ_UNITE 6 € | **düşük** | 10–15 € | Pim sayısıyla orantılı olmalı (≈ 0,3 € × pim + 4 € sabit). |
| EUR_ETIKET 1,5 € | düşük | 3 € | 9.4'teki içerik ve dayanıklılık şartı. |

### 1.3 Galvaniz seçimi: Sendzimir (önceden galvanizli) mi, sıcak daldırma mı?

| Ölçüt | M1: S350GD+Z275 (ya da +ZM) önceden galvanizli bobinden boru + rötuş | M2: siyah boru + parça sıcak daldırma (EN ISO 1461) |
|---|---|---|
| Kaplama kalınlığı | Z275 ≈ 20 µm/yüz (275 g/m² toplam / 7,14 g/m²·µm / 2). ZM120 ≈ 10 µm, ZM310 ≈ 25 µm | t 1,5–3 mm: ortalama ≥ 55 µm, yerel ≥ 45 µm; t < 1,5 mm: 45 / 35 µm (DOĞRULANMADI). Gerçekte 50–100 µm, akıntı ve damlalar dahil. |
| Teleskop boşluğu | Kaplama boru ölçüsünün içindedir, ek kalınlık yoktur | Çapta +0,22 mm (ortalama) ile +0,5 mm (akıntı) daralma. **t = 2,0 çiftinde sıkışır** (bkz. 3.2). |
| Pim delikleri | Zımbalanmış delik çıplak kalır. Kesik kenarı galvanik olarak korunur (t ≤ 2 mm'de etkili, ZM'de daha iyi, TAHMİN) | Ø10,5 ve Ø14,5 delikler ≈ 0,2 mm daralır, delikte çinko damlası kalır. Binlerce delik raybalanamaz. |
| Kaynak bölgesi | Kaynak çevresinde 5–10 mm çinko yanar → çinkoca zengin boya ile rötuş (≥ %90 Zn kuru film). Ya da MIG lehim (CuSi3): ısı girdisi düşüktür, çinko daha az yanar. Dayanımı kalite denetçi onaylamalı. | Kaynak sonrası parça galvanizlenir, en iyi koruma budur. |
| Çarpılma | Yok | 1,25–1,5 mm, 600–950 mm boylu borular 450 °C'de çarpılabilir (TAHMİN). Doğrultma maliyeti eklenir. |
| Ömür, C3 (0,7–2,1 µm/yıl, ISO 9223) | Z275: ≈ 10–28 yıl | ≈ 25–80 yıl |
| Ömür, C4 (2,1–4,2 µm/yıl: yol tuzu sıçraması, soğuk depo yoğuşması) | Z275: **≈ 5–10 yıl**. ZM310 ile 2–4 kat daha uzun (TAHMİN). | ≈ 13–26 yıl |
| Sürtünme ve aşınma | İnce kaplama kayma bölgesinde aşınır, beyaz pas çıkar. Kuru kaydırıcı ya da vaks önerilir (sartname 9.1'deki gres yasağıyla uyumlu). | Kalın kaplama sürtünmede pul pul dökülür. |
| Maliyet farkı | Siyah boruya göre +0,10–0,20 €/kg → ünite başına +2–4 €. Rötuş 0,2–0,4 €/kaynak. | Parti galvanizi 0,5–1,0 €/kg × 24 kg = 12–24 €/ünite. **M1'e göre ≈ +8–20 €/ünite.** |

**Öneri:** Tüm teleskop borular M1 olsun. Tercih **S350GD+ZM310** (ya da en az +Z275): kesik kenar ve delik koruması daha iyidir, kaplama ince kalır. Önceden galvanizli borunun iç kaynak dikişi kazınmış (scarfed) olmalı. Kaynaklı sac parçalar (L kılıf, başlıklar, AK1) M2'yle parça olarak galvanizlenir; bunlar teleskoplanmadığı için sorun yoktur. Pimler çinko lamel kaplama (ISO 10683 tipi) ya da elektro galvaniz. Kaynak sayısını azaltmak (öneri 4) rötuş ihtiyacını da ortadan kaldırır: M1'in tek zayıf noktası budur. Sartname 3.4'teki "kaynaklı bölgeler M2/M3" tavsiyesiyle uyum için kaynaklı kısım ayrı bir sac parçaya taşınır, boruya kaynak yapılmaz.

### 1.4 Kaynak noktası ve farklı parça çeşidi (V2 / V3, TAHMİN)

Topoloji aynı olduğundan kaynak sayısı V2 ve V3'te aynıdır. V3'teki ek dikme kademesi kaynak eklemez.

| Kaynak yeri (ünite başına) | Şu an | Öneri 4 ile |
|---|---|---|
| A dikmesi – L kılıf | 2 | 2 |
| Ayak plakası (A, B) | 2 | taban başlığında |
| AK1 mafsal kulağı | 2 | taban başlığında |
| X uç kulakları (2 × 2) | 4 | 0 (ezilmiş uç) |
| Dikmede X kulakları (alt + üst, A ve B) | 4 | başlıklarda |
| Kol uç kulakları | 2 | 0 (ezilmiş uç) |
| Dikme tepesinde kol kulakları | 2 | tepe başlığında |
| Bacak uç kulakları (2 × 2) | 4 | 0 (ezilmiş uç) |
| Dikme altında bacak kulakları | 2 | taban başlığında |
| Kol ortası bacak kulağı (6.3.5) | 1 | 1 |
| Durdurucu takoz × 2 | 2 | tepe başlığında |
| TK1 mafsal × 2 | 2 | tepe başlığında |
| B başlık menteşesi | 1 | tepe başlığında |
| Tepe başlığı × 2 + taban başlığı × 2 (her biri boruya tek kaynak; perçinlenirse 0) | — | 4 |
| **Toplam** | **30** (bom.py: 20) | **7** (perçinle 3) |

Notlar:
- Ezilmiş uç: 1,25 mm et ezilince 2,5 mm'lik bir dil olur. Bu dil çatala tek kesmeli girer. Ø10 için ezilme kapasitesi 1,5 × 350 × 10 × 2,5 = 13,1 kN; F_uç = 5,62 kN için SF 2,33. Ezme geçiş bölgesinde çatlak riski var: S350GD+Z ile prototip denenmeli. **S550GD ile uygulanmaz** (süneklik düşük, TAHMİN). V2'de kolun B ucundaki menteşe (6.3.6) tepe başlığına alınır.
- Tepe başlığı: köşe başlığı (6.3.1), durdurucu, kol kulağı, X üst kulağı ve TK1 mafsalı tek parçada toplanır: 3 mm lazer kesim ve büküm. Taban başlığı: ayak plakası, AK1 mafsalı, X alt kulağı ve bacak kulağı tek parçada toplanır. Bu işi cad-tasarimci modellemeli. Kütle yaklaşık değişmez (TAHMİN).

| Parça çeşidi (ünite başına) | V2 şu an | V2 öneri | V3 şu an | V3 öneri |
|---|---|---|---|---|
| Boru profili (□ b×t) | 8 | **5** (45×2, 40×2, 40/35/30×1,25) | 10 | **7** (45/40/35×2, 45/40/35/30×1,25) |
| Boru kesim boyu (profil + boy) | 10 | **5** (X = bacak = kol boyu 687) | 13 | **9** (X = bacak 571; kol 652 ayrı, çünkü 2 × 571 − 150 < 1155) |
| Sac parça | 14 | 10 | 14 | 10 |
| Pim (çap) | 4 | **2** | 4 | **2** |
| Kayış, tapa, etiket | 4 | 4 | 4 | 4 |
| **Toplam çeşit** | **≈ 32** | **≈ 21** | **≈ 35** | **≈ 25** |
| Fiziksel parça sayısı (bağlantı elemanı hariç) | ≈ 100 | ≈ 81 | ≈ 120 | ≈ 101 |

---

## 2. Pim çapı standardizasyonu (`analiz/pim_standart.py`)

### 2.1 Yöntem
- Formül `varyant_analiz.pim_kontrol` ile aynıdır: kesme = 2·(πd²/4)·fy_pim/√3 (fy_pim = 340), ezilme = 2·1,5·fy·d·t (fy = 350, iç borunun iki cidarı).
- CSV'lerde pim kuvveti yok, yalnız SF var. Kuvvet şu üst sınırla geri hesaplandı: F_g ≤ min(Kap_g,mevcut / SF_pim_kademe, fy·A_net,min / SF_g). SF_pim_kademe tüm grupların en küçüğü olduğundan bu sınır muhafazakârdır. Dikmede sınır gerçek değere eşit çıkıyor: LC1'de F = 29,4 kN / 16 = 1,84 kN = 750·9,81/4.
- H1750'de belirleyici kuvvetler: dikme ≤ 12,67 kN (LC6H y), uç pimi 5,62 kN, bacak ≤ 5,6 kN, X ≤ 4,5 kN (ezilme ile belirleniyor). Dikme çekmesi (ayak kalkması) 8,55 kN.
- Delik büyüyünce net kesit küçülür: σ_yeni ≤ σ_eski · max_k max(A_net,eski/A_net,yeni ; W_net,eski/W_net,yeni). Bu sınır her iki yönde de geçerlidir. Burkulma (brüt kesit) değişmez kabul edildi. Kesit büyütülünce burkulma iyileşir, bu hesaba katılmadı (muhafazakâr).
- Ek kontrol: EN 1993-1-8 Tablo 3.9 (A tipi). 1,5·fy·d·t ezilme formülü (Tablo 3.10) ancak a ≥ F/(2tfy) + 2d₀/3 ise geçerlidir. Düzgün perforasyonda yük yönündeki "kenar" komşu deliktir: a = p − d₀. Çekmede kritiktir (DOĞRULANMADI, formül genel bilgidir).

### 2.2 Sonuçlar (HEAD CSV'leri, H1750; H1000'de tüm şemalar UYGUN)

| Şema | Çapın grupları | Çeşit | V2 SF akma / pim / uç | V3 SF akma / pim / uç | Δkg V2 / V3 | Δ€ pim V2 / V3 | Sonuç |
|---|---|---|---|---|---|---|---|
| S0 mevcut | dikme 14, X 8, kol 8, bacak 10, uç 12 | 4 | 2,23 / 2,32 / 2,80 | 2,07 / 2,32 / 2,80 | 0 | 0 | UYGUN (Tablo 3.9 dikme ✗) |
| S1 | 14 + 10 (4 yüz) | 2 | **1,94** / 2,32 / 2,33 | **1,80** / 2,32 / 2,33 | −0,38 / −0,38 | −1,5 / −1,3 | YETMEZ (X net kesit) |
| S1b | 14 + 10, X/kol/bacak 2 yüz delik | 2 | 2,07 / 2,32 / 2,33 | **1,92** | +1,06 / +1,18 | −1,5 / −1,3 | V3 YETMEZ, kütle artar |
| S2 | tümü 12 | 1 | **1,65 / 1,99** / 2,80 | **1,53 / 1,99** | −0,24 / −0,20 | +1,7 / +2,1 | YETMEZ |
| S3 | 12 + 10 (2 yüz) | 2 | 2,07 / **1,99** | **1,92 / 1,99** | +1,22 / +1,31 | −2,1 / −2,5 | YETMEZ |
| S4 | 14 + 12 (2 yüz) | 2 | **1,88** | **1,74** | +1,12 / +1,31 | +2,3 / +3,3 | YETMEZ |
| S5 | 14 + 8 | 2 | 2,23 / **1,87 / 1,87** | 2,07 / **1,87 / 1,87** | −0,20 / −0,24 | −3,4 / −3,6 | YETMEZ (bacak ve uç ezilmesi) |
| **S6** | **14 + 10, X b₀ +5 mm** | **2** | **2,36 / 2,32 / 2,33** | **2,28 / 2,32 / 2,33** | **+0,45 / +0,55** | **−1,5 / −1,3** | **UYGUN (öneri)** |
| S7 | tümü 12, X b₀ +5 | 1 | 2,10 / **1,99** / 2,80 | 2,10 / **1,99** / 2,80 | +0,60 / +0,74 | +1,7 / +2,1 | S350'de YETMEZ; dikme S420GD+ ile UYGUN |
| S8 | 14 + 10 + 8 (X Ø8, uç 10) | 3 | 2,23 / 2,32 / 2,33 | 2,07 / 2,32 / 2,33 | −0,24 / −0,25 | −1,9 / −1,9 | UYGUN (kütleyi artırmayan alternatif) |

Güncel (değişmiş) V3_H1750.csv ile: S0 1,94 (YETMEZ), S6 **2,13 (UYGUN)**, S8 1,94 (YETMEZ). **S6 her iki veri setinde de geçen tek 2 çeşitli çözüm.**

Tablo 3.9 uç mesafesi a = p − d₀ ile gerekli değer karşılaştırıldı (mm). Dikmede çekme kuvveti 8,55 kN alındı.

| | 25 mm adım | 31,25 mm adım |
|---|---|---|
| Dikme Ø14 (d₀ 14,5) | **10,5 < 12,7 YETMEZ** | 16,8 ≥ 12,7 UYGUN |
| Dikme Ø12 (d₀ 12,5) | 12,5 ≥ 11,4 UYGUN | 18,8 UYGUN |
| X / kol / bacak Ø10 | 14,5 ≥ 9,6 / 8,4 / 10,2 UYGUN | — |

### 2.3 Karar önerisi
1. **S6 (Ø10 + Ø14) ve dikme adımı 31,25 mm.** Kütle +0,77 kg (V2) / +0,89 kg (V3). Kazançlar: pim çeşidi 4 → 2, X ile bacak aynı boru seti olur, kritik X elemanında emniyet payı artar (2,07 → ≥ 2,28). Hafiflik basitlikten önce gelir (CLAUDE.md), ama ek kütlenin büyük kısmı güvenlik payına gidiyor (öncelik 1).
2. Kütle kritikse: S8 (3 çeşit, −0,24 kg) ve 31,25 adım. X payı artmaz.
3. Sami S420GD ya da S550GD'yi seçerse (tarama: S550 −2,1 kg): **S7 tümü Ø12, 1 çeşit.** Poka-yoke için en iyisi budur, 25 mm adım korunur. S550'de dikme 45×1,5 olur, Ø12 ezilmesi 2·1,5·550·12·1,5 = 29,7 kN → SF 2,34. Teleskop boşluğu da 2,0 mm'ye çıkar (uyarı 1 çözülür).
- Poka-yoke notu (S6): Ø10 pim Ø14,5 dikme deliğine **girer**, yanlış pim riski var. Önlemler: kayış boyu pimi yalnız kendi deliğine ulaştıracak kadar kısa olsun; Ø14 pimin halkası farklı renkte ve büyük olsun. Tümü Ø12'de bu risk yok.
- **Analiz & Optimizasyon S6'yı tam modelle doğrulamalı** (`VARYANTLAR` içinde X b₀ +5 ve pim_d 10; uç pimi 10). Bu rapordaki değerler el hesabı üst sınırlarıdır.

---

## 3. Standart profil kontrolü

### 3.1 Ölçü serileri (TAHMİN / DOĞRULANMADI)

| Profil | EN 10219 (soğuk şekillendirilmiş yapı borusu, S235–S355, stok) | EN 10305-5 (hassas kaynaklı kare, önceden galvanizli bobinden) | Not |
|---|---|---|---|
| 45×45×2,0 | Yaygın değil (stok serisi 40, 50, 60…) | Yaygın | Dikme dış borusu |
| 40×40×2,0 | Yaygın | Yaygın | |
| 35×35×2,0 (V3) | Yaygın değil | Yaygın | |
| 45/40/35/30/25 × 1,25 | Et 1,25 stok yapı borusunda yok (en az ≈ 1,5–2,0) | Yaygın. Bazı kataloglarda 1,2 mm daha yaygın | 1,25 → 1,2 olursa kütle ve SF −%4: V3 X 2,07 → ≈ 1,99, **YETMEZ**. 1,25 tedarikçiden teyit edilmeli. |
| 30×30×1,5, 25×25×1,5 | Var | Yaygın | Öneri 5 ile kalkıyor |
| L 50×50×3 | EN 10056-1 sıcak haddelenmiş seride genelde 4 mm'den başlar | Soğuk büküm (EN 10162) ya da 3 mm sacdan büküm | Sacdan büküm önerilir |

**Sonuç:** Ölçüler hassas boru (EN 10305-5) dünyasına ait, EN 10219'a değil. Malzeme de EN 10346 (S350GD+Z / +ZM) bobinidir. Sipariş tanımı şöyle olmalı: "EN 10305-5 boyut toleranslı, EN 10346 S350GD+Z275 (ZM310) bobinden, iç dikişi kazınmış kare boru". S350GD, bu seride DX51D / S250GD / S280GD gibi stok kalite değildir. Ölçü başına yıllık 4–5 t ile fabrika siparişi gerekir. **Profil çeşidini azaltmak (öneri 5) bu yüzden önemlidir.**

### 3.2 Teleskop toleransı: 5 mm adım (çap boşluğu, mm)

Tolerans varsayımları: EN 10219 dış ölçü ±0,5 (b < 50 için ±%1, en az 0,5), et ±%10. EN 10305-5 dış ölçü ±0,25 (TAHMİN), et ±%10. Özel sipariş ±0,15, et +0/−%10. Sıcak daldırma çapta 0,22 ile 0,5 mm daraltır. "En küçük" sütunu en kötü durumdur; "δ en büyük" analiz kusuru için kullanılır.

| t | Nominal | EN 10219 en küçük | EN 10305-5 en küçük | + sıcak daldırma | Özel sipariş en küçük | δ en büyük (10305-5) |
|---|---|---|---|---|---|---|
| 1,25 | 2,50 | +1,25 | +1,75 | +1,25…+1,53 | +2,20 | 3,25 (+%30) |
| 1,50 | 2,00 | +0,70 | +1,20 | +0,70…+0,98 | +1,70 | 2,80 (+%40) |
| **2,00** | **1,00** | **−0,40 GİRMEZ** | **+0,10 SIKIŞMA RİSKİ** | **−0,12…−0,40 GİRMEZ** | +0,70 | 1,90 (+%90) |

Ek etkenler: kazınmamış iç dikiş 0,3–0,5 mm (TAHMİN) yüksekliğindedir, t = 2,0'da tek başına boşluğu yer bitirir. EN 10219 burulma toleransı (2 mm + 0,5 mm/m) 150 mm bindirme boyunca ≈ 0,4 mm köşe sapması verir. Köşe yarıçapı sorun değil: içteki borunun dış yarıçapı (1,6–2,4·t), dıştaki borunun iç yarıçapından büyüktür, köşeler değmez.

**Dikme t = 2,0 için seçenekler:**
- (a) Özel tolerans ile sipariş (±0,15, et +0/−%10, iç dikiş kazınmış, Sendzimir): +0,7 mm kalır. Fiyat +%5–10 (TAHMİN).
- (b) S550GD 45×1,5 / 40×1,5 (tarama): boşluk 2,0 mm, Ø12 pim yeter, −kg. En iyisi budur, ama karar Sami'nin (malzeme).
- (c) Adımı 6–7 mm'ye çıkarmak: 38, 39 gibi standart dışı ölçüler gerektirir. **Önerilmez.**

Diğer gruplar (t = 1,25 / 1,5) Sendzimir ile sorunsuz, sıcak daldırmayla da geçer, ama delikler yüzünden sıcak daldırma yine önerilmez.

**analiz-optimizasyon'a:** `kusurlu_gerilme` içinde δ = 5 − 2t nominal alınmış. Tolerans dahil δ_max ≈ 5 + 2·0,25 − 2t·0,9 olur, X için +%30. X SF'si kusurla belirlendiğinden bu düzeltme X'i 2,0'ın altına itebilir. **HESAP-BEKLİYOR.** S6'daki X büyütmesi bu riske karşı da pay bırakır.

### 3.3 Ticari perfore kare teleskop borular (yalnız genel bilgi, TAHMİN / DOĞRULANMADI)
- Örnek: Kuzey Amerika trafik levhası direk sistemleri. Dış ölçüler 1", 1¼", 1½", 1¾", 2", 2¼", 2½" (adım ¼" = 6,35 mm). Et 14 ga (≈ 1,9 mm) ya da 12 ga (≈ 2,7 mm). Delikler 7/16" (≈ 11,1 mm), 1" (25,4 mm) aralıkla dört yüzde. Hat içi galvanizli (önceden galvanizli bobin + dikiş rötuşu). Bobin borudan önce delinir.
- Bu sistemlerde teleskop çap boşluğu 14 ga ile ≈ 2,5 mm. Delik/ölçü oranı ≈ 0,22–0,44, köprü ≈ 14 mm. SmartDeck'in t = 1,25 ailesi bu uygulamaya benziyor. **t = 2,0 dikme (1,0 mm boşluk) ve Ø14,5 / 25 mm (10,5 mm köprü) ise ticari uygulamanın dışında.**
- Avrupa'da metrik muadiller (raf ve iskele dikmeleri, mobilya teleskopları) genelde 5 mm adım ve ≤ 1,5 mm et kullanır (TAHMİN). Bu da uyarı 1 ile tutarlı.

---

## 4. `analiz/bom.py` için değişiklik önerileri (UYGULANMADI, analiz-optimizasyon uygulasın)
1. `geometri.perf_orani` ve `kutle`: kütle hesabında her grubun kendi delik çapı (`tel["pim_d"] + 0,5`) kullanılsın, `P.PERF_D` değil. Etki: V2 −0,68 kg, V3 −0,74 kg.
2. `EUR_M_PERFORASYON` 0,6 → 1,5 €/m (4 yüz, 25 mm adım) ve yüz sayısı × (25 / adım) ile ölçeklensin.
3. `EUR_KAYNAK` 0,5 → 1,0 (rötuş dahil). Kaynak sayısı 1.4'teki listeden açık olarak gelsin (30). `EK_KUTLE_UNITE` satırı başına "2 kaynak" kabulü kaldırılsın.
4. Pim satırı çapa göre ayrılsın (`EUR_PIM = {8: 1,0, 10: 1,1, 12: 1,3, 14: 1,6}`). Kütle 0,05 sabiti yerine ρ·πd²/4·(b + 25) + 0,015 olsun. Ayrıca ayrı bir "kayış" satırı: 0,35 €, 0,01 kg × pim sayısı.
5. Yeni satırlar: B köşe başlığı ve menteşe (0,25 kg), TK1 × 2 (0,30 kg), tapa/kılavuz (4–6 × 0,25 €), AK1 alt parçaları (+3 €), etiket 3 €.
6. `EUR_MONTAJ_UNITE` = 4 + 0,3 × pim sayısı.
7. Çeşit sayısı yalnız profile göre değil, (profil, boy) ikilisine göre sayılsın. "parca" toplamı fiziksel adet olsun (kulaklar 19 adet, ek parçalar 1 değil).

## 5. Devir notları
- **analiz-optimizasyon:** (1) S6'yı tam modelle doğrula. (2) δ_max ile X kusur hesabını tekrar yap. (3) Dikme pim deliğinde Tablo 3.9 uç mesafesi (çekme, 25 mm adım) için CalculiX detayı aç. (4) V2/V3_H1750.csv üzerine yazılması (bkz. baştaki uyarı).
- **kalite-denetci:** ezilmiş uçla (1,25 mm S350GD+Z) çatal bağlantı. Kol 35×1,25'in forklift darbesi ve yerel ezilmesi: c/t ≈ 25, sınıf 1 sınırının (27, ε = 0,82) altında, el hesabı. 2,0 mm et için tolerans yığını.
- **cad-tasarimci:** tepe ve taban başlığı tek parça konsepti. X'in 45 mm'ye büyütülmesinin V3 katlanmış zarfına etkisi (V3'te bacak zaten dikmeden 5 mm taşıyor). Dikme delik adımı 31,25 mm.
- **Sami'ye karar maddeleri:** S6 (Ø10 + Ø14, +0,45 kg) mı, S8 (3 çeşit, −0,24 kg) mı; S420GD / S550GD ile tümü Ø12; ZM kaplama.
