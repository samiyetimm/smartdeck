# Taşıma kapasitesi analizi — 2026-12-08 (Selin Aydın; Sami: "kapasite tamamen senin inisiyatifinde")

Soru: SmartDeck üst palet için hangi nominal yükle tasarlanmalı? Ana kullanım: standart tenteli dorsede 33 set / 66 palet (Sami 2026-12-08).

## 1. Kaynaklı veriler
| Veri | Değer | Kaynak |
|---|---|---|
| Standart dorse yük kapasitesi (yasal) | 24 t, 33 EUR palet | [Eurowag 2024](https://www.eurowag.com/blog/how-many-euro-pallets-can-be-loaded-onto-a-truck) |
| Dorse iç ölçü | 13,62 × 2,48 × 2,70 m (mega 2,94) | [DSV tenteli](https://www.dsv.com/en/our-solutions/modes-of-transport/road-transport/trailer-sizes/curtain-trailer), [DSV mega](https://www.dsv.com/en/our-solutions/modes-of-transport/road-transport/trailer-sizes/mega-trailer) (DSV tablosu 32,8 t yazıyor; bu römork teknik değeri, 40 t katar sınırıyla yasal yük ≈ 24 t) |
| EUR palet taşıma | 1500 kg eşit yayılı / 1000 kg eşit değilse; istifte 4000 kg; dara ≈ 25 kg | [Wikipedia EUR-pallet](https://en.wikipedia.org/wiki/EUR-pallet), [Emons 2026](https://www.emons.de/en/news/europalette-masse-gewicht-paletten-im-lkw) |
| Rakip: CTV FUTURO çift katlı dorse (66 palet, seri üretim 2027 Ç1) | Üst kat **350 kg/palet**, toplam 11 550 kg; kat başına ≈ 1250 mm yük | [trans.info 16.09.2026](https://trans.info/en/startup-doubles-pallet-space-502703) |
| Rakip: Koegel çift seviye (66–67 palet) | 2. seviye en çok 10 t (≈ 300 kg/palet) | [Logistics Business 2017](https://www.logisticsbusiness.com/?p=23344) |
| Çift katlı taşımanın pazarı | "hafif ama hacimli, istiflenemeyen yük"; hacim sınırlı hatlar (perakende, kargo, FMCG) | [trans.info 07.10.2026](https://trans.info/en/arrowxl-double-deck-trailers-507587), [Don-Bur 2025](https://www.trucklocator.co.uk/blog/truck-and-trailer-news/2025/08/don-bur-double-deck-trailers-the-low-hanging-carbon-win) |
| AB ağırlık-boyut direktifi revizyonu | Konsey pozisyonu 12-2025: sıfır emisyonlu araçlara aks sayısına göre ağırlık bonusu (IRU: 44 t); Parlamento ile müzakere — **güncel durum doğrulanmadı** | [trans.info 21.11.2025](https://trans.info/en/44-ton-zev-trucks-441288), [trans.info 04.12.2025](https://trans.info/en/truck-weight-rules-443800) |

## 2. Hesap: 66 paletli dorsede palet başına ortalama yük
- Yasal yük 24 000 kg − aparat 33 set × 2 × 59,6 kg = **3 934 kg** − 66 palet darası 1 650 kg = **18 416 kg mal**.
- **Ortalama 279 kg mal / palet (≈ 305 kg brüt).** 66 palet ancak hafif/hacimli yükte dolu taşınır; ağır yükte dorse ağırlıktan dolar, çift kata gerek kalmaz.
- Aparatın kendisi yasal yükün **%16'sını** yiyor: ünitede her −10 kg = dorse başına +660 kg mal. Ağırlık elle taşıma için şart değil (Sami 1), ama ticari bir ölçüt olarak skor tablosunda kalmalı.

## 3. Karar (Selin, Sami'nin yetkisiyle)
1. **Nominal üst yük: 750 kg / palet — düşürülmez, artırılmaz.**
   - Ortalama ihtiyacın (≈ 305 kg brüt) ≈ 2,5 katı. Rakip çift katlı dorsenin üst kat değerinin (350 kg) 2 katı. Dengesiz yüklemede tek ağır paleti (500–750 kg) karşılar.
   - Düşürmek kazanç getirmiyor: Deniz'in 12-08 koşusunda belirleyici yük durumları **forklift itmesi ve sürtme (LC-K4 / K1b)**, üst yükten bağımsız. H1750 250 kg'da bile S_b 2,65 (X) → RED. Yani 500 kg'a inmek ne H1750'yi açar ne de kayda değer hafifletir (TAHMİN; Deniz doğrulayacak: hangi üye üst yükle boyutlanıyor).
   - 1000 kg+ anlamsız: 66 paletli dorsede ağırlık sınırı buna izin vermez; ağır yük tek katta taşınır.
2. **Hedef yükseklik aralığı: bütün kademeler (H1000–H1750) 750 kg.** H1625–1750 sorunu yükten değil geometriden (teleskop boşluğu + forklift yükü). DD-L8 ince dış dikme konseptinde kaba hesap H1750'yi GEÇİYOR (S_b 3,74) → ikisi aynı çalışmada çözülür.
3. **Ticari ağırlık merkezi H1125–H1375:** standart 2700 mm dorsede 66 palette alt ve üst yük eşit yükseklikte ≈ 1100–1250 mm (şartname §7; CTV de 1250 mm/kat diyor). H1750 yalnız mega dorse (üst yük ≤ 852 mm) ve depo için. Bu yüzden v0 etiketi **H1000–H1500 750 kg** pazarın ana gövdesini zaten karşılıyor.
4. **Kullanım kılavuzu/etiket kuralı (öneri):** "Dorse toplam ağırlık sınırını aşmayın: 66 palette palet başına ortalama brüt ≈ 300 kg" — Ayşe/Zeynep etiket metnine.

## 4. Geleceğe bakış (TAHMİN, gerekçeli)
- **Çift katlı yük pazarı büyüyor:** 2026'da üreticiler 66 paletli çift katlı dorse çıkarıyor (CTV FUTURO 2027). Bu, talebi doğruluyor; ama yeni dorse alımı gerektiriyor. SmartDeck'in farkı: **mevcut her standart dorsede** ve depoda çalışır, kriz/esneklik aracı. Rakip değer 350 kg/palet → 750 kg bizim için açık bir üstünlük.
- **Elektrikli/sıfır emisyonlu çekiciler:** batarya darası yasal yükü azaltma eğiliminde; AB ağırlık bonusu bunu dengelemeyi amaçlıyor (durum doğrulanmadı). Her iki durumda palet başına ortalama yük ≈ 300 kg düzeyinde kalır → 750 kg nominal geleceğe dönük yeterli.
- **E-ticaret/kargo:** hacimli, hafif koliler → çift kat ihtiyacı artar, palet başına yük düşer. Nominal yükü artırmak için pazar sebebi görünmüyor.

## 5. Sonraki adımlar
- Deniz: üst yükün hangi üyeleri boyutladığını raporla (500 / 750 kg karşılaştırma koşusu, yalnız H1500 ve H1750, tam tarama değil).
- Can (ayda bir): sektör bazında palet ağırlık dağılımı (FMCG, içecek, ambalaj, e-ticaret) — bu analizin "ortalama 300 kg" varsayımını kaynakla güçlendirmek için.
- Hesaplar fiziksel testin yerini tutmaz.
