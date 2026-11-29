# SmartDeck AI Şirketi — Ortak Kurallar

## Aşama: AR-GE
Şu an Ar-Ge aşamasındayız. Asıl hedef, ürünü **en optimal, en kompakt ve güvenli** hale getirmek.
Satış ve pazarlama sonraki aşamanın işi. Ama pazarın gerçekten neye ihtiyaç duyduğu tasarımı şimdiden yönlendirir.
- İş yükü dağılımı (Sami, 2026-11-29): **ağırlık ürünün gerçek bir mühendis gibi çizilmesinde.** Yaklaşık %60 tasarım ve çizim (mekanizma, 3D model, teknik resim), %25 analiz ve malzeme, %15 imalat, kalite ve pazar.
- Pazar çalışması satış amaçlı değil, **tasarım girdisi** amaçlıdır: "Dünyada nerede, hangi koşulda kullanılır ve bu hangi model varyantını gerektirir?"

## Ürün
SmartDeck: EUR paletin (1200×800 mm) üzerine ikinci bir palet taşıyan, katlanabilir ve teleskopik bir istifleme aparatı.
- Paletin iki kısa ucunda (800 mm) iki özdeş ünite var. Bunlar uzun kenar boyunca pimle birbirine bağlanır.
- Her ünitede iki dikey dikme ve kamp sandalyesi gibi açılıp kapanan X diyagonaller bulunur. Tüm elemanlar teleskopik.
- Ünite başına 2 kol var (1 diyagonal + 1 yere paralel). Toplam 4 kol.
- A dikmesi köşeye sabit, 90° L profil. B dikmesi A'ya doğru kayarak kapanır.
- Hedefler: üst yükseklik 1,75 m'ye kadar, üstte 750 kg, renk kodlu pim delikleri ve her yükseklik için maksimum yük etiketi.
- Malzeme: yüksek mukavemetli galvanizli çelik, perfore kare teleskopik boru.

## Optimizasyon hedefleri (öncelik sırasıyla)
1. **Güvenlik:** statik yükte emniyet katsayısı ≥ 2,0, burkulmada ≥ 3,0. Pazarlık konusu değildir.
2. **Kompaktlık:** katlanmış hacim (litre) ve katlanmış en uzun boy (mm) mümkün olduğunca küçük olmalı.
3. **Hafiflik:** tek ünitenin ağırlığı (kg). Tek kişinin taşıyabileceği kadar olmalı.
4. **Kurulum:** kurulum süresi, kurulum adımı sayısı, yanlış takılmaya karşı tasarım (poka-yoke).
5. **Basitlik:** parça sayısı, farklı parça çeşidi sayısı, kaynak noktası sayısı.
6. **Üretilebilirlik:** standart profiller, kaba maliyet sınırı (Ar-Ge aşamasında tasarımları elemek için yeterli).

Her tasarım varyantı `docs/skor-tablosu.md` dosyasına bu ölçütlerle puanlanarak eklenir.

## Araçlar
- CAD: **build123d** (Python, OpenCascade), Claude Code'da `build123d-mcp` ile kullanılır.
- Hızlı optimizasyon: **PyNite** ile çerçeve/çubuk modeli, parametre taramaları için.
- Doğrulama: **Gmsh + CalculiX** ile katı model FEA, pim delikleri ve kilit bölgeleri gibi kritik detaylar için.
- Teknik resim: STEP → **FreeCAD TechDraw**.
- Bu araçlar kurulamazsa yedek yol: numpy ile katı ağ → ASCII STL, matplotlib ile ölçülü A3 PDF teknik resim (bkz. `.claude/agents/mekanik-tasarim.md`). STEP yoksa raporda açıkça yazılır.
- Görev panosu: GitHub Issues ya da `docs/gorevler.md`.

## Çizim teslim standardı (Sami, 2026-11-29 — bağlayıcı)
"Çizim" kelimesi yalnız aşağıdaki şartları sağlayan çıktı için kullanılır. Sağlamayan her şey **"taslak"** diye adlandırılır ve Sami'ye çizim olarak sunulmaz. Tel kafes (çizgi) görüntüler çizim DEĞİLDİR; yalnız analiz şeması olarak kullanılabilir. Az ama standarda uygun iş, çok ama yarım işten iyidir: bir gecede tek parça bile olsa tam çizilir.

**A. Katı model (her parça)**
- Gerçek kesit: kare/L profilin dış ölçüsü, et kalınlığı ve köşe radyüsü (EN 10219-2 / EN 10305-5); iç–dış teleskop borular ayrı ayrı, aralarındaki boşluk görünür.
- Bütün işlevsel detaylar: pim delikleri (çap, adım, kenar mesafesi), pimler ve tutsak pim yayı/halkası, mafsallar, kaynak/bağlantı plakaları, ayak/pençe, uç tapaları.
- Bağlam: EUR palet EN 13698-1 ölçüleriyle (üst tahtalar, bloklar, alt tahtalar) — aparatın palete nasıl oturduğu görünür.
- Görsel: **gölgelendirilmiş katı render** (ışıklı yüzeyler, malzeme rengi, renk kodlu kademeler), izometrik + en az bir yakın plan detay (pim bölgesi ya da mafsal). Ölçek çubuğu ve parça etiketleri.
- Montaj pozisyonları: açık en yüksek, açık en alçak, katlanmış, kurulum anı (ikinci palet iniyor). Çakışma kontrolü raporlanır.
- Kütle ve hacim modelden ölçülür; BOM ile farkı yazılır.

**B. Teknik resim (her parça + montaj)**
- A3, ISO 5457 çerçeve; antet (ISO 7200): parça no (SD-…), parça adı, malzeme ve yüzey işlemi, kütle, ölçek, izdüşüm sembolü, tarih, çizen, kontrol eden, revizyon.
- Birinci açı izdüşümü (ISO 5456-2), en az 3 görünüş + gereken kesit ve detay görünüşleri.
- Üretim için gereken **bütün ölçüler** (ISO 129-1), tekrar eden delikler için delik tablosu ya da adım ölçüsü; genel tolerans notu (ISO 2768-m) ve kritik toleranslar ayrıca (teleskop geçme boşluğu, delik konumu, pim çapı).
- Montaj resmi: balonlar ve parça listesi (no, ad, adet, malzeme, kütle).

**C. Kalite kapısı**
- Emre çıktıyı bu listeye göre kendisi kontrol eder; Kerem Yıldız tasarım incelemesinde madde madde kontrol eder ve antetteki "kontrol eden" alanını doldurur. Bir maddesi eksik olan çıktı rapora "taslak — eksik: …" diye girer.
- Ayşe Koç'un denetimi yapılmamışsa antette "denetim bekliyor" yazar.
- Araç sınırı (build123d/FreeCAD yoksa) standardı düşürmez; yalnız STEP dosyasının olmadığı raporda belirtilir.

## Şirket yapısı
Baş Mühendis (Kerem Yıldız) ürünün çiziminin teknik sahibidir; diğer mühendisler ona çalışır. Ünvanlar geçicidir (Sami belirleyecek).
| İsim (ünvan, geçici) | Dosya | Ağırlık |
|---|---|---|
| Selin Aydın (Ar-Ge Lideri) | arge-lideri | Her çalışma |
| Kerem Yıldız (Baş Mühendis) | bas-muhendis | Her gece |
| Emre Kaya (Mekanik Tasarım Mühendisi) | mekanik-tasarim | Her gece |
| Deniz Arslan (Yapısal Analiz ve Simülasyon Mühendisi) | yapisal-analiz | Her gece |
| Elif Demir (Malzeme ve Metalurji Mühendisi) | malzeme-metalurji | 2–3 gecede bir / ihtiyaçta |
| Zeynep Çelik (Endüstriyel Ürün Tasarımcısı) | endustriyel-tasarim | 2–3 gecede bir / ihtiyaçta |
| Burak Şahin (İmalat ve Üretim Mühendisi) | imalat-uretim | 2–3 gecede bir / ihtiyaçta |
| Ayşe Koç (Kalite, Test ve Sertifikasyon Mühendisi) | kalite-test | Her teslimde (denetim); test planı ve standartlar ayda bir |
| Can Öztürk (Pazar Gereksinim Analisti) | pazar-gereksinim | Ayda bir / Sami istediğinde |

Kullanım hakkı sınırlı: bir gecede aynı anda en fazla 2–3 alt ajan.

## Ekip protokolü (Sami, 2026-11-29): koordinasyonlu ve disiplinli
1. **Rapor defteri:** her rolün `docs/defter/<rol>.md` defteri var. Her çalışmanın sonunda en üste kayıt eklenir:
   ```
   ## YYYY-AA-GG SS:DD — <kısa başlık>
   - Görev: <kimden aldım, ne istendi>
   - Yaptıklarım: <madde madde; sayısal sonuçlar>
   - Ürettiğim dosyalar: <yollar>
   - Ofis görüşmeleri: <kiminle, ne soruldu/cevaplandı, çıkan sonuç>
   - Varsayımlar / TAHMİN'ler: <...>
   - Açık sorular ve riskler: <...>
   - Sonraki adım: <...>
   ```
   Defter kaydı olmayan iş "bitti" sayılmaz.
2. **Ofis:** ekip aynı ofiste çalışır. Herkes istediği an bir meslektaşına **doğrudan mesaj** atar (SendMessage; adres: `ListAgents`'ta tür = rol, ya da `iletisim/ofis.md`), cevap otomatik gelir. İşini bitirmiş meslektaşa mesaj onu uyandırır. Mesaj ilk satırı `[Kimden → Kime] SORU/BİLGİ/ACİL/KARAR: …`; KARAR yalnız Baş Mühendis (ürün kararı Sami'nin). Aracı yoktur; birlikte çalışacak mühendisler aynı anda başlatılır.
3. **Entegrasyon:** Baş Mühendis her gece defterleri ve ofis görüşmelerini birleştirip `docs/entegrasyon/YYYY-AA-GG.md` yazar; roller arası çelişkileri o çözer. Ar-Ge Lideri günlük raporu buradan derler.
4. **Disiplin:** her ajan yalnız kendi alanında dosya değiştirir (şartname = Baş Mühendis; `cad/` = Mekanik Tasarım; `analiz/` = Yapısal Analiz; vb.); başka alana ait değişiklik o alanın sahibine mesajla istenir. Mesajlar kısa, tek konulu, sayısal ve kaynaklı.
5. **Kişiselleştirme:** her rol dosyasının sonunda "Kişilik ve Sami'nin notları" bölümü var; Sami zamanla doldurur.

## Ortak hafıza (herkes buradan okur ve buraya yazar)
- `docs/defter/<rol>.md`: her mühendisin rapor defteri
- `docs/entegrasyon/YYYY-AA-GG.md`: Baş Mühendisin günlük entegrasyon raporu
- `iletisim/ofis.md`: ofis rehberi (kim nerede, bu gecenin ajan kimlikleri)
- `docs/sartname.md`: güncel teknik şartname (yalnızca Baş Mühendis değiştirir)
- `docs/arayuzler.md`: parça ağacı ve parçalar arası bağlantı/tolerans tablosu (Baş Mühendis)
- `docs/kararlar.md`: tarihli karar kaydı
- `docs/skor-tablosu.md`: tüm tasarım varyantlarının puanları
- `docs/pazar-gereksinimleri.md`: kullanım alanları ve onlardan çıkan tasarım gereksinimleri
- `docs/fikirler.md`: satış ve pazarlama için Sami ile fikir alışverişi notları
- `docs/gorevler.md`: görev listesi
- `docs/rapor-YYYY-AA-GG.md`: günlük rapor
- `cad/`: model scriptleri (`cad/parcalar/`, `cad/montaj.py`), `cad/cikti/<varyant>/`: STEP, STL, görüntüler, `resim/` teknik resimler (PDF)
- `analiz/`: hesap scriptleri, `analiz/sonuclar/`: sonuç tabloları

## Kurallar
1. Her iddia hesapla ya da kaynakla desteklenir. Tahmin yapılıyorsa "TAHMİN" diye işaretlenir.
2. Bir tasarım değişikliği hem Yapısal Analiz (yapisal-analiz) hem Kalite-Test (kalite-test) denetiminden geçmeden "onaylı" sayılmaz.
3. Para harcamak, dışarıya mail atmak, sipariş vermek ya da patent başvurusu yapmak YASAK. Bunlar için Sami'ye öneri yazılır.
4. Kararı Sami verir. Ajanlar alternatifleri artı ve eksileriyle sunar.
5. Çalışmayan kod ya da derlenmeyen model "bitti" sayılmaz.
6. Dil: dokümanlar Türkçe, teknik terimler gerektiğinde İngilizce/Hollandaca.
