# SmartDeck Teknik Şartname — v1.1

| Alan | Değer |
|---|---|
| Sürüm | v1.1 (taslak, ONAYSIZ) |
| Tarih | 2026-11-29 |
| Hazırlayan | Baş Mühendis |
| Durum | Analiz & Optimizasyon ve Kalite Denetçi onayı bekleniyor (CLAUDE.md kural 2). Sami'nin kararını bekleyen maddeler **[SAMİ KARARI]** diye işaretlidir. |
| Kapsam | İlk model: kamyon içi çift katlı yükleme (karar 2026-11-28) |

Etiketler:
- **KAYNAK**: Bu çalışmada web üzerinden açılıp okunan kaynakla doğrulanmış değer. Link verilmiştir.
- **DOĞRULANMADI**: Kaynağı bilinen ama birincil metni okunamamış değer (standart metni ücretli ya da erişilemedi).
- **TAHMİN**: Mühendislik tahmini. Hesapla ya da testle doğrulanmalı.
- **HESAP-BEKLİYOR**: analiz-optimizasyon'a verilmiş, sonucu bekleniyor.

---

## 1. Amaç ve sınırlar

SmartDeck, bir EUR paletin (1200×800×144 mm) üzerine, alt paletin yüküne değmeden ikinci bir yüklü EUR palet taşımaya yarayan, katlanabilir ve teleskopik bir aparattır. İlk modelin kullanım yeri tenteli ve mega treylerlerdir. Bu nedenle tasarım yük durumları karayolu taşımacılığı ivmelerine göre belirlenir. Depo içi statik istifleme sonraki modelin işidir.

Pazarlık konusu olmayan şartlar (CLAUDE.md):
- Akmaya karşı statik emniyet katsayısı **S_y ≥ 2,0**, burkulmaya karşı **S_b ≥ 3,0**. Bu katsayılar, Bölüm 5'teki tasarım yüklerinin (ivmeler ve φ dahil) **üstüne** uygulanır.
- Tek ünite ≤ **12 kg** (karar 2026-11-28).

## 2. Koordinat sistemi ve referanslar

| Sembol | Tanım |
|---|---|
| x | Alt paletin uzun kenarı, 0 ile 1200 mm arası |
| y | Alt paletin kısa kenarı, 0 ile 800 mm arası |
| z | Yukarı. **z = 0, alt paletin üst tahta yüzeyidir.** Kamyon tabanı z = −144 mm'dedir. |
| H | Taşıma yüksekliği: z = 0'dan üst paletin alt yüzünün oturduğu seviyeye (yatay kol üst yüzü) kadar olan mesafe |

EUR palet verileri:
| Büyüklük | Değer | Etiket |
|---|---|---|
| Ölçüler | 1200 × 800 × 144 mm | KAYNAK: [EPAL veri sayfası](https://cn.epal-pallets.org/fileadmin/user_upload/ntg_package/images/Produktdownloads/Produktdatenbla__tter/GB/EPAL-DS_Europalette_QR-Code_GB.pdf) |
| Kütle | yaklaşık 25 kg | KAYNAK: aynı veri sayfası |
| Güvenli çalışma yükü | 1500 kg | KAYNAK: aynı veri sayfası |
| Yapı | 11 tahta, 9 takoz (3×3), 78 çivi | KAYNAK: aynı veri sayfası |
| Üst tahta kalınlığı 22 mm, dış tahta genişliği 145 mm, alt tahtalar uzun kenar boyunca 3 adet | — | DOĞRULANMADI (EN 13698-1 metni okunamadı). CAD'de parametre olarak tutulmalı. |
| Tahta ve takoz ölçüleri (v1.1 araştırması) | Üst tahtalar 1200 × 145 × 22 ve 1200 × 100 × 22; enine (ara) tahtalar 3 × 800 × 145 × 22; takozlar 9 × 145 × 100 × 78; alt tahtalar 22 mm | İKİNCİL KAYNAK: [Mecalux parça tablosu](https://www.mecalux.com/warehouse-manual/pallet/euro-pallet). Tablo üst tahta adetlerinde kendi içinde tutarsız, bu nedenle DOĞRULANMADI. Aritmetik tutarlılık: 22 (üst) + 22 (enine) + 78 (takoz) + 22 (alt) = 144 mm = toplam yükseklik. |
| Çizimdeki ölçü işaretleri | 145 ±3, 100 ±3, 287 ±3, açıklık yüksekliği 100 (+5/−0), alt kenar pahı 17 × 45° | KAYNAK: [EPAL 1 veri sayfası (Qimarox kopyası)](https://www.qimarox.com/wp-content/uploads/2020/12/EPAL1_Produktdatenblatt_GB.pdf). Hangi ölçünün hangi parçaya ait olduğu metinden okunamadı (DOĞRULANMADI). |
| Üst tahtalar arası boşluk | Yaklaşık 35–45 mm. 5 üst tahta (3 × 145 + 2 × 100 = 635 mm) varsayımıyla (800 − 635)/4 ≈ 41 mm | TAHMİN (türetilmiş). Tahta dizilimi DOĞRULANMADI. |
| Takoz malzemesi | Masif ahşap ya da yonga (woodchip) takoz | KAYNAK: EPAL 1 veri sayfası ("9 blocks (woodchip or solid wood)"). **Yonga takozda vida tutması zayıftır (Bölüm 6A, AK4).** |

## 3. V1 konsepti (Ar-Ge Lideri topolojisi, 2026-11-29)

### 3.1 Yerleşim
| Eleman | Ünite 1 (x = 0 ucu) | Ünite 2 (x = 1200 ucu, ünite 1'in z ekseni etrafında 180° döndürülmüşü) |
|---|---|---|
| A dikmesi | (x=0, y=0) köşesi. 90° L profil kılıf, içinde teleskopik kare boru | (x=1200, y=800) köşesi |
| B dikmesi | (x=0, y=800). Kare teleskopik boru. y boyunca A'ya doğru kayarak kapanır | (x=1200, y=0) |
| X çaprazlar | x = 0 düzleminde (y–z düzlemi) 2 teleskopik çapraz. Uçları pimli | x = 1200 düzleminde |
| Yatay üst kol | y = 0 uzun kenarı boyunca, A1 tepesinden B2 tepesine, z = H | y = 800 uzun kenarı boyunca, A2 tepesinden B1 tepesine |
| Diyagonal kol | y = 0 kenarında, A1 alt bölgesinden B2 tepesine | y = 800 kenarında, A2 alt bölgesinden B1 tepesine |

Sonuç: Her uzun kenarda, bir ünitenin A dikmesinden diğer ünitenin B dikmesine giden 2 kol bulunur (1 yatay + 1 diyagonal). Kollar karşı dikmeye pimle bağlanır. Üniteler özdeştir, yani **farklı parça çeşidi sayısı tek ünite kadardır**.

### 3.2 Yük yolu
Üst palet (palet + yük = 750 kg, TAHMİN: 750 kg palet dahil kabul edildi, **[SAMİ KARARI]**) → üst paletin uzun kenar alt tahtaları → iki yatay kol ve dört dikme tepesi → dikmeler (düşey), X çaprazlar (y yönü yatay), diyagonal kollar (x yönü yatay) → dikme ayakları → alt paletin köşe takozları → kamyon tabanı.

Not: Alt paletin üst tahtası ayak altında ezilmeye karşı kontrol edilmelidir. Ayak taban plakası köşe takozunun üstüne denk gelmelidir (köşe takozu yaklaşık 145×100 mm, DOĞRULANMADI). HESAP-BEKLİYOR: ayak taban basıncı ve ahşabın liflere dik basınç dayanımı. v1.1: Ayakta kalkma ve yatay kuvvet çıktı, ankraj şart (Bölüm 6A). Uzun kenar topolojisi için Bölüm 12'ye bakınız.

### 3.3 Yükseklik kademeleri
| Kademe | H (mm) | Renk (öneri, TAHMİN) |
|---|---|---|
| 1 | 1000 | Beyaz RAL 9016 |
| 2 | 1125 | Sarı RAL 1023 |
| 3 | 1250 | Turuncu RAL 2004 |
| 4 | 1375 | Kırmızı RAL 3020 |
| 5 | 1500 | Mavi RAL 5015 |
| 6 | 1625 | Yeşil RAL 6024 |
| 7 | 1750 | Siyah RAL 9005 |

Renk seçimi kırmızı-yeşil renk körlüğüne karşı tek başına yeterli değildir. Her deliğin yanına kademe numarası (1–7) kabartma ya da lazerle yazılmalıdır (bkz. Bölüm 9). Her kademenin izinli maksimum yükü etikette yazılır. Değerler HESAP-BEKLİYOR.

### 3.4 Malzeme önerisi
| Seçenek | Norm | Akma R_eH min | Çekme R_m | Soğuk tokluk | Kaplama | Not |
|---|---|---|---|---|---|---|
| M1: S350GD+Z275 rulo saçtan şekillendirilmiş/kaynaklı boru | EN 10346 | 350 MPa | ≥ 420 MPa, A80 ≥ %16 | Norm darbe değeri garanti etmez | Z275 (her iki yüz toplam 275 g/m²) | KAYNAK: [Salzgitter StronSal tablosu](https://salzgitter-flachstahl.de/en/products/stronsal-galvanized-products/steel-grades/stronsalsupsup-coated-structural-steels.html). Teleskop boşlukları için ince ve düzgün kaplama avantajlıdır. |
| M2: S355J2H soğuk şekillendirilmiş boru + sıcak daldırma galvaniz | EN 10219 + EN ISO 1461 | 355 MPa (t ≤ 16) | 510–680 MPa (t < 3 mm) | 27 J, −20 °C | Parça galvanizi | KAYNAK: [Tata Steel S355J2H](https://products.tatasteelnederland.com/product-ranges/tubes/structural-tubes/s355j2h). Galvaniz kalınlığı ve damlaları teleskop boşluğunu bozabilir. |
| M3: S355NLH / S355MLH | EN 10219 | 355 MPa | — | −50 °C (DOĞRULANMADI) | Parça galvanizi | −25 °C soğuk depo için en güvenli seçenek. Ancak ince etlerde (t < 6 mm) Charpy deneyi zaten yapılamaz (DOĞRULANMADI). Tedarik zorluğu var (TAHMİN). |

Öneri (TAHMİN): Teleskop borularda M1 (S350GD+Z275) kullanılması, kesme ve delme kenarlarına çinko bakımlı boya ya da çinko sprey uygulanması. −25 °C için ince et (≤ 2 mm) ve kaynaksız, pimli birleşimler kırılgan kırılma riskini azaltır. Yine de çentik etkisi yaratan kaynaklı bölgeler (ayak plakası, L kılıf bağlantısı) için M2 ya da M3 değerlendirilmelidir. Hesaplarda E = 210 GPa, ν = 0,3, ρ = 7850 kg/m³ alınır (genel kabul).

### 3.5 Teleskop kesitleri (başlangıç önerisi, TAHMİN)
| Kademe | Kesit | t (mm) | İç ölçü (mm) | Bir sonraki boruyla çap boşluğu (mm, tek taraf) | Kütle (kg/m), hesap |
|---|---|---|---|---|---|
| Dış | 40×40 | 2,0 | 36 | 0,5 (35 boruya) | 2,39 |
| Orta | 35×35 | 2,0 | 31 | 0,5 (30 boruya) | 2,07 |
| İç | 30×30 | 2,0 | 26 | — | 1,76 |
| (alternatif) | 40/35/30 | 1,5 | 37/32/27 | 1,0 | 1,81 / 1,58 / 1,34 |

Kütle = (b² − (b−2t)²)·ρ, köşe radyüsleri ihmal edildi. Perforasyon kütleyi %10–15 azaltır (TAHMİN).
- Tek taraf 0,5 mm boşluk, köşe radyüsü ve kaynak dikişi çıkıntısı nedeniyle sıkışabilir. İç kaynak dikişi kazınmış (scarfed) boru şartı konmalıdır (TAHMİN). HESAP-BEKLİYOR: boşluktan kaynaklanan eğiklik (imperfection) burkulma hesabına başlangıç kusuru olarak girilmelidir.
- Minimum bindirme boyu: 1,5 × dış boru genişliği, en az 150 mm (TAHMİN, analiz doğrulayacak).

### 3.6 Pimler (başlangıç önerisi, TAHMİN)
| Konum | Pim | Delik | Not |
|---|---|---|---|
| Teleskop kademe pimleri | Ø10 mm, yaylı kilit (R klips ya da yaylı bilyalı pim), kayışla üniteye bağlı (kaybolmaz) | Ø10,5 mm (+0,5) | HESAP-BEKLİYOR: çift kesme, ezilme (bearing), delik kenar mesafesi ≥ 2·d |
| Kol–dikme bağlantı pimleri | Ø12 mm | Ø12,5 mm | Asimetrik (bkz. Bölüm 9) |
| Pim malzemesi | C45 ıslah ya da 42CrMo4, elektro galvaniz ya da Dacromet benzeri kaplama (TAHMİN) | — | −25 °C'de yay çeliği klipsler test edilmeli |

Perfore boruda delik sırası, pim deliklerinin yük taşıyan kesiti azaltmasıyla birlikte kontrol edilmelidir (net kesit). Kritik detay olduğu için CalculiX doğrulaması gerekir (CLAUDE.md araçları).

## 4. İlk ağırlık kontrolü — KIRMIZI BAYRAK

Kaba boru boyu hesabı (H = 1750, bindirme 150 mm, CAD kontrolüne kadar TAHMİN):

| Eleman | Açık boy (mm) | Katlanmış ≤ 1000 → kademe sayısı / toplam boru (mm) | Katlanmış ≤ 800 → kademe / toplam boru (mm) |
|---|---|---|---|
| Dikme (×2) | 1750 | 2 / 1920 | 3 / 2280 |
| X çapraz (×2), √(800² + 1750²) | 1924 | 3 / 2880 | 3 / 2280 |
| Yatay kol (×1) | 1200 | 2 / 1920 | 2 / 1520 |
| Diyagonal kol (×1), √(1200² + 1650²) | 2040 | 3 / 2880 | 4 / 3040 |
| **Ünite toplam boru** | — | **≈ 14,4 m** | **≈ 13,7 m** |

t = 1,5 mm ve ortalama 1,58 kg/m ile yalnızca boruların kütlesi ünite başına **≈ 22 kg** olur. Buna L kılıf, ayaklar, pimler ve kilitler dahil değildir. Bu değer 12 kg hedefinin yaklaşık 2 katıdır (TAHMİN, el hesabı). **Mevcut topoloji 12 kg şartını karşılamıyor görünüyor.** Kompaktlık ve hafiflik alternatifleri:

| Alt. | Fikir | Kütle etkisi (TAHMİN) | Eksi |
|---|---|---|---|
| K1 | X çaprazları ve diyagonal kolları yalnız çekme çalışan elemanlara çevirmek: çelik şerit, zincir ya da gergili halat. Her yönde biri çeker, diğeri gevşer. | Çapraz kütlesi %70–80 azalır. Ünite yaklaşık 12–14 kg olur. | Gerdirme gerekir. Gevşek eleman titreşimde çarpar. Basınç alamaz. |
| K2 | Üst paletin kendisini diyafram olarak kullanmak: üst palet dikme tepelerine pozitif kilitlenince kısa uç X'leri tek çapraza inebilir. | Ünite başına 1 çapraz azalır (yaklaşık −4 kg) | Üst palet yapının parçası olur. Hasarlı palette risk vardır. |
| K3 | Çaprazları tam boy yerine alt üçgen dikme–taban destekleri (knee brace) olarak kullanmak | Boy yarıya iner | Dikmede eğilme artar. Daha kalın dikme gerekir. |
| K4 | Yatay kol ile diyagonal kolu tek bir teleskopik kafes elemanında birleştirmek | Bağlantı ve pim sayısı azalır | Katlanmış boy artar |
| K5 | Dikme dış kademesini L kılıfın kendisi yapmak (ayrı kare dış boru yok) | Ünite başına yaklaşık −2 kg | L kesit açık profildir. Burulmalı burkulma kontrolü gerekir. |

HESAP-BEKLİYOR: analiz-optimizasyon K1–K5 için PyNite modeliyle S_y, S_b ve kütleyi hesaplamalı, sonuç skor tablosuna girmelidir. **[SAMİ KARARI]**: 12 kg hedefi korunacak mı, yoksa topoloji (K1/K2) mi değişecek?

## 5. Yük durumları

### 5.1 Karayolu ivme katsayıları
| Yön | Katsayı | Kullanım | Etiket |
|---|---|---|---|
| İleri (frenleme) | c_x = 0,8 | Kayma ve devrilme | KAYNAK: EN 12195-1:2010. [HSA / AB En İyi Uygulama Kılavuzu 2014, s. 12 ve 16](https://www.HSA.ie/eng/Vehicles_at_Work/Load_Securing/Guidance_and_Publications/2014_European_Best_Practice.pdf): "0,8 of the cargo weight forwards". Ayrıca [TIS-GDV](https://tis-gdv.de/?p=39087) |
| Geri | c_x = 0,5 | Kayma ve devrilme | KAYNAK: aynı kaynaklar |
| Yanal (kayma) | c_y = 0,5 | Kayma | KAYNAK: aynı kaynaklar |
| Yanal (devrilme riski olan yük) | c_y = 0,6 | Devrilme riski olan yük, bağlama kuvvetleri | KAYNAK: HSA kılavuzu s. 12: "0,6 of the cargo weight sideways if there is risk of the load tipping". [TIS-GDV ?p=41253](https://tis-gdv.de/?p=41253): devrilme stabilite kontrolü c_y = 0,5 ve c_z = 1 ile yapılır, c_y = 0,6 ise bağlama (lashing) hesabında kullanılır |
| Düşey (statik) | c_z = 1,0 | Tüm durumlar | KAYNAK: [TIS-GDV](https://tis-gdv.de/?p=39087): "is taken as 1.0 g" |
| Duyarlılık: ileri 1,0 g | — | Bazı Avrupa ülkeleri ve eski CTU kılavuzu ileri yönde 1,0 g kullanır | KAYNAK: [TIS-GDV ?p=39087](https://tis-gdv.de/?p=39087), [TIS-GDV ?p=26301](https://www.tis-gdv.de/?p=26301) |
| CTU Code 2014 Bölüm 5 tablosu | — | — | DOĞRULANMADI. Kod metni bu çalışmada okunamadı. Eski CTU kılavuzu tablosu (TIS-GDV ?p=26301) karayolu için düşey dalgalanma değeri vermiyor. |
| EN 12195-1 normunun kendisi | — | — | Ücretli. Değerler ikincil kaynaklardan doğrulandı. Katalog sayfası: [BSI Knowledge](https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces/standard) |

**Yön uyarısı:** EUR paletler treylere iki şekilde yüklenir. 800 mm kenar enine gelirse 3 palet yan yana sığar (3×800 = 2400 mm). 1200 mm kenar enine gelirse 2 palet yan yana sığar (2400 mm). Treyler iç genişliği 2,48 m'dir (KAYNAK: [DSV tenteli treyler](https://www.dsv.com/road-transport/trailer-types-and-dimensions/curtain-trailers)). Bu nedenle **0,8 g ileri yükü hem x hem y yönünde ayrı ayrı uygulanmalıdır.** Aparatın hangi yönde yüklendiği bilinemez.

### 5.2 Düşey dinamik katsayı φ
| Kaynak | Bulgu | Etiket |
|---|---|---|
| Ahlbeck, D. R., *Study to Define the Shock and Vibration Environment During Truck Transport of Shipping Containers*, Battelle Columbus, 1971 | Hava süspansiyonlu van, 40 mph'te 3,5 inç tümsek: ±1,0 g. Çelik yaylı van: ±1,75 g. Hava süspansiyonlu van tabanında 3σ düşey seviye < 1,05 g. Yaprak yaylı treyler, bozuk yol: yaklaşık 3,3–3,4 g tepe. Tasarım için 3σ ve %99,9 tepe zarfları önerilmiş. | KAYNAK: [OSTI 6780870](https://www.osti.gov/servlets/purl/6780870). Taranmış tablolarda bazı rakamlar okunaksız, orijinalden teyit edilmeli. |
| ASTM D4169-16 kamyon rastgele titreşim profili | Düşük / Orta / Yüksek seviye: 0,40 / 0,54 / 0,70 Grms, 1–200 Hz. (D4169-14: 0,73 / 0,52 / 0,37 Grms) | KAYNAK: [Lansmont, D4169 kamyon profili güncelleme gerekçesi](https://www.lansmont.com/wp-content/uploads/2016/06/ASTM-D4169-Truck-Profile-Update-Rationale-Rev.-3-9-22-16.pdf). Not: Bu profiller hızlandırılmış laboratuvar testi içindir. 3σ tepe = 3 × 0,70 = 2,1 g artış olur ve bu statik tasarım için aşırı muhafazakârdır. Yorulma ve pim aşınması testinde kullanılmalıdır. |

**Seçim:**
- **φ = 2,0** (düşey toplam = 1,0 g + 1,0 g dinamik artış). Gerekçe: Ahlbeck'in hava süspansiyonlu araç tümsek değeri (±1,0 g) ve 3σ seviyesi (< 1,05 g) ile uyumludur. Güncel AB yarı römorklarının büyük çoğunluğu hava süspansiyonludur (TAHMİN). φ = 2,0 bunun üstüne S_y ≥ 2,0 ile birleşince statik yükün 4 katına karşı akma kontrolü anlamına gelir.
- **Duyarlılık φ = 2,75** (yaprak yaylı araç, ±1,75 g): Hesaplanmalı ve sonucu raporlanmalıdır. Yaprak yaylı araçta kullanım izni etikete yazılsın mı? **[SAMİ KARARI]**
- **Yukarı yönde geri tepme:** Dinamik artış −1,0 g olduğunda üst paletin net ağırlığı yaklaşık sıfıra iner. Bu anda sürtünme kaybolur ve palet zıplayabilir. Bölüm 6'daki pozitif kilit ve kaldırmaya karşı tutma şartının ana gerekçesi budur.
- **Rezonans:** Üst palet + aparat sistemi kendi doğal frekansında büyütme yapabilir. HESAP-BEKLİYOR: yüklü aparatın ilk düşey ve sallanma (sway) doğal frekansları. Hedef: f₁ ≥ 2 × araç gövde frekansı (gövde frekansı yaklaşık 1–3 Hz, TAHMİN; DOĞRULANMADI).

### 5.3 Yükün etki noktası
- Üst yükün ağırlık merkezi: **z_G = H + 144 + h_G**. Burada 144, üst palet yüksekliğidir.
- **h_G = max(500 mm; h_üst/2)** (TAHMİN). h_üst, Bölüm 7'deki kalan yüksekliktir. Gerekçe: 500 mm tipik kutulu yük için alt sınırdır. Mega treylerde düşük H kademesinde üst yük 1,5 m'yi aşabilir, bu durumda h_G büyür.
- Üst paletin kendi ağırlık merkezi yaklaşık z = H + 72 (TAHMİN). Kolaylık için 750 kg'nin tamamı z_G'de kabul edilir (muhafazakâr).
- Yatay ivme kuvveti z_G'de etkir. Kollara ve dikme tepelerine yatay kuvvet + devirme momenti (tepe bağlantılarında düşey kuvvet çifti) olarak aktarılır.

### 5.4 Yük kombinasyonları
m = 750 kg (TAHMİN: palet dahil), g = 9,81 m/s². Tüm durumlarda S_y ≥ 2,0 ve S_b ≥ 3,0 aranır.

| LC | Tanım | Düşey | Yatay | Etki noktası | Not |
|---|---|---|---|---|---|
| LC1 | Statik düşey | 1,0 g | — | Merkezde | Depo ve yükleme anı |
| LC2 | Düşey dinamik | φ·g = 2,0 g | — | Merkezde | Duyarlılık: 2,75 g |
| LC2u | Geri tepme | 0 g (net) | — | — | Kaldırmaya karşı tutma ve kilit açılmama kontrolü |
| LC3x / LC3y | İleri frenleme | 1,0 g | 0,8 g (+x, −x, +y, −y ayrı ayrı) | z_G | Yön uyarısı: Bölüm 5.1 |
| LC4x / LC4y | Geri ivmelenme | 1,0 g | 0,5 g | z_G | LC3 genelde baskındır, yine de raporlanır |
| LC5 | Yanal | 1,0 g | 0,5 g (kayma); 0,6 g (devrilme riski olan yük) | z_G | Devrilme kontrolü: Bölüm 5.5 |
| LC6 | Eksantrik yük | 1,0 g | — | e_x = ±200 mm, e_y = ±133 mm, aynı anda (4 köşe kombinasyonu) | TAHMİN: e = kenar/6 (çekirdek sınırı) |
| LC6D | Eksantrik + dinamik | 2,0 g | — | LC6 noktaları | Tek dikmenin en ağır yüklendiği durum. Burkulma için büyük olasılıkla baskın durumdur (TAHMİN). |
| LC6H | Eksantrik + frenleme | 1,0 g | 0,8 g | LC6 noktaları + z_G | — |
| LC7a | Forklift hafif darbesi | 1,0 g (yüklü) | Tek dikmeye, z = 100 mm'de 2 kN yatay statik eşdeğer (TAHMİN) | Dikme alt bölgesi | Kabul ölçütü: göçme yok, kalıcı şekil değiştirme kabul edilebilir ancak pimler sökülebilir kalmalı. **[SAMİ KARARI]** |
| LC7b | Kurulum / montaj | Boş aparat + 1 kişi yaslanması: üst kola 1,0 kN düşey (TAHMİN), yarım kurulu ünite kendi ağırlığı | — | En kötü ara konum | Tek kişiyle kurulum sırasında devrilmeme |
| LC7c | Üst paletin forkliftle konması | 1,5 g düşey darbe, yük bir uzun kenara kaymış: e_y = ±200 mm (TAHMİN) | Konma sırasında 0,1 g yatay sürtünme (TAHMİN) | — | Forklift operatörü paleti düz bırakmaz |
| LC8 | Üstten bağlama (tie-down lashing) ön gerilmesi | 1,0 g + ΣF_T | — | Üst palet köşeleri | Tie-down kayışı yükü aparatın üstüne bastırır. Örnek: 2 kayış × 2 kol × 5 kN (STF 500 daN, DOĞRULANMADI) yaklaşık 20 kN ek düşey kuvvet yapar, bu da 750 kg yükün yaklaşık 2,7 katıdır. **Etikette ya izinli maksimum toplam ön gerilme yazılmalı ya da tie-down yasaklanıp form kapalı yükleme veya direkt bağlama (direct lashing) istenmelidir.** **[SAMİ KARARI]** |

### 5.5 Devrilme (bütün istif)
Rijit cisim devrilme şartı (EN 12195-1 yaklaşımı, KAYNAK: [TIS-GDV ?p=41253](https://tis-gdv.de/?p=41253)): b/h ≥ c_y/c_z ise istif kendi kendine stabildir. Burada b, devrilme kenarına yatay mesafe, h ise ağırlık merkezinin kamyon tabanından yüksekliğidir.

En kötü durum: alt palet boş, H = 1750, h_G = 500. Bu durumda h = 144 + 1750 + 144 + 500 = 2538 mm olur.
- 800 mm kenar boyunca: b = 400 → b/h = 0,16 < 0,5. **Stabil değil.**
- 1200 mm kenar boyunca: b = 600 → b/h = 0,24 < 0,8. **Stabil değil.**

Sonuç: Çift katlı istif hiçbir H kademesinde kendi başına devrilmeye karşı güvenli değildir (H = 1000 için de b/h = 400/1788 = 0,22). **Araç üzerinde form kapalı yükleme (komşu paletlere ve duvarlara dayama) ya da bağlama şarttır.** Bu, operatör sorumluluğudur ve kullanım kılavuzuna ve etikete yazılmalıdır. Aparatın kendisi ise bu dayama veya bağlama kuvvetlerini (LC3–LC5 ve LC8) taşıyabilmelidir.

## 6. Üst palet ile aparat arasındaki tutma

### 6.1 Sürtünme
EN 12195-1:2010 Ek B, sürtünme katsayıları (KAYNAK: [HSA kılavuzu, Ek 3, s. 89](https://www.HSA.ie/eng/Vehicles_at_Work/Load_Securing/Guidance_and_Publications/2014_European_Best_Practice.pdf)):
| Temas | μ |
|---|---|
| Kesilmiş ahşap – paslanmaz çelik sac | 0,30 |
| Planyalı ahşap – paslanmaz çelik sac | 0,20 |
| Kesilmiş ahşap – oluklu alüminyum | 0,40 |
| Kauçuk kaydırmaz ped | 0,60 |
| Yüzey temiz değilse, buzlu ya da karlıysa | μ > 0,20 kullanılmaz |

**Galvanizli çelik – ahşap çifti tabloda yoktur.** Tablonun notuna göre diğer malzemeler için sertifikalı μ gerekir. Tasarım değeri **μ = 0,20** alınır (TAHMİN: paslanmaz sac en kötü değeri ve buz sınırı; −25 °C soğuk depoda buzlanma beklenir).

### 6.2 Yeterlilik kontrolü
Kaymama şartı μ·c_z ≥ c_x'tir.
- İleri: gereken μ = 0,8, mevcut μ = 0,20. **Yetmez.**
- Yanal ve geri: gereken μ = 0,5. **Yetmez.**
- LC2u geri tepmede c_z yaklaşık 0 olur, sürtünme hiç yoktur.

Kauçuk ped (μ = 0,6) bile ileri yönde yetmez.

### 6.3 Şart: pozitif kilit (form fit) — v1.1, chevron topolojisine göre

**Geometrik kısıt.** Üst paletin uzun kenar alt tahtaları (1200 × 100 × 22) yatay kolun üstüne oturur ve x boyunca **kesintisizdir**. Bu nedenle kol üstüne, tahtalar arasına giren bir durdurucu konamaz. Chevron topolojisinde (Bölüm 12) kolun ortasındaki düğüm (x = 600) bacak bağlantısıyla doludur ve üst paletin orta takozu tam bu düğümün üstüne gelir. Durdurucular bu yüzden yalnızca **dikme tepelerinde, palet izinin dışında** olabilir.

| No | Şart | Değer | Etiket |
|---|---|---|---|
| 6.3.1 | **Köşe başlığı (corner cap):** 4 dikme tepesinin her birinde, üst paletin köşe takozunu dışarıdan x ve y yönünde saran bir L başlık. A dikmesinde bu başlık, A'nın 90° L kılıfının kol üst yüzünden yukarı uzatılmasıyla elde edilir (çok işlevli parça, ayrı parça gerekmez). B tepesinde ayrı bir L başlık kullanılır. | Başlık yüksekliği kol üst yüzünden itibaren 60 mm, takozun 78 mm'lik yüksekliği içinde kalır | TAHMİN |
| 6.3.2 | Giriş pahı (huni): Forkliftle bırakılan paleti merkeze toplamak için başlık üst kenarı dışa açık olmalı | 30° pah, 20 mm | TAHMİN |
| 6.3.3 | Boşluk: palet ile karşı başlıklar arasındaki toplam boşluk | x yönünde 1200 + 2 × 3 (tolerans) + 4 ≤ iç ölçü ≤ 1200 + 10. y yönünde 800 için aynı kural geçerli | TAHMİN. ±3 mm: EPAL veri sayfası işaretleri |
| 6.3.4 | Yük paylaşımı: her yatay yönde 0,8·m·g = 5,9 kN, aynı kenardaki **2 başlığa** gelir. Başlık başına tasarım kuvveti, emniyet dahil 2 × 5,9 / 2 = 5,9 kN. Başlık ahşap takozun yan yüzüne basar. | Temas alanı ≥ 5,9 kN / f_c,90 ≈ 2400 mm² (60 × 40 mm), f_c,90,k ≈ 2,5 MPa (C24, EN 338, DOĞRULANMADI) | HESAP-BEKLİYOR |
| 6.3.5 | Kol ortası düğümü: bacak pimi yatay (y ekseninde) olmalı ve kol üst yüzünün **altında**, kola kaynaklı ya da perçinli bir kulakta durmalıdır. Kol üstünde çıkıntı olmamalıdır, yoksa üst palet orta takoz üzerinde sallanır. | Kol üst yüzünden çıkıntı 0 mm | Tasarım şartı |
| 6.3.6 | Katlanma: B başlığı kola menteşeli olur ve katlanınca kol ekseni doğrultusunda yatar. A başlığı zaten L kılıfın parçasıdır. | Katlanmış zarfa ek ≤ 0 mm | TAHMİN |

**Kaldırmaya karşı tutma: tepe kancası (TK) konsepti**

Kalkma kuvvetinin iki kaynağı vardır. Birincisi geri tepmedir (LC2u, net 0 g). İkincisi, üst paletin kendi kenarı etrafında devrilmesidir. El hesabıyla (TAHMİN, analiz doğrulayacak):
- Üst palet tek başına, y yönünde b = 400 mm, devrilme kolu h = 144 + h_G.
- h_G = 500 için: 0,8 × 0,644 − 0,4 = 0,115 m → 750 × 9,81 × 0,115 / 0,8 m ≈ **1,1 kN** kalkan kenarda.
- h_G = 800 için (H = 1000, mega treyler): 0,8 × 0,944 − 0,4 = 0,355 m → **≈ 3,3 kN** kalkan kenarda.
- Tasarım (emniyet 2 ile): kanca başına **3,3 kN** (kenarda 2 kanca, 3,3 × 2 / 2). Mevcut 0,3·m·g = 2,2 kN kabulünden büyüktür, bu nedenle kabul değiştirilmiştir. **[SAMİ KARARI]**: h_G üst sınırı etikete yazılsın mı?

| Konsept | Çalışma | Artı | Eksi |
|---|---|---|---|
| TK1 (öneri): Yerçekimli dil, kendinden kilitli | Köşe başlığına mafsallı, ağırlık merkezi kaçık bir dil. Palet inerken dil rampa yüzeyinden itilir ve geri açılır. Palet oturunca dil, üst paletin çatal açıklığına girer (köşe takozunun yanına, en çok 30 mm derinlik) ve enine tahtanın alt yüzüne bakar. Açmak için eldivenle çekilen kol (halka iç çapı ≥ 30 mm) kullanılır. | Operatör adımı yok, poka-yoke: dil kilitliyken başlık üstünde yeşil bayrak görünür. Kütle ≈ 0,15 kg/kanca (TAHMİN) | Çatal açıklığına girdiği için forklift çatalıyla çarpışma riski vardır (30 mm derinlik, TAHMİN olarak güvenli). Buzlanmada mafsal sıkışabilir (−25 °C testi gerekir). |
| TK2: Kayış (mevcut) | Dikme tepesindeki halkadan üst palete kayış | Ucuz, standart | Operatör unutabilir. Kayış ön gerilmesi LC8 yükünü getirir. |
| TK3: Döner kam | Başlıkta elle 90° çevrilen kam, tahtanın üstüne basar | Basit | Elle yapılan ek bir adımdır, unutulabilir. Kam yükün altında kalabilir. |

## 6A. Ayak ile alt palet arasındaki bağlantı (v1.1)

### 6A.1 Tasarım kuvvetleri (V1, `analiz/sonuclar/V1_H1750.csv`)
| Büyüklük | Analiz değeri (ayak başına) | Tasarım değeri (× 2,0) | Kritik LC |
|---|---|---|---|
| Kalkma (çekme) F_z,up | 8,5 kN (H = 1750); 5,6 kN (H = 1000) | **17 kN** | LC6H, eksantrik + 0,8 g yanal |
| Yatay F_h | 2,9 kN | **5,8 kN**, her iki yönde (x ve y) | LC3x |
| Basınç | HESAP-BEKLİYOR (CSV'den alınacak) | — | LC6D |

Kontrol: Kısa uçtaki devirme momenti ≈ 750 × 9,81 × 0,8 × (1,75 + 0,144 + 0,5) ≈ 14,1 kNm'dir. Bu moment 0,8 m kolla kuvvet çiftine dönüşür: 17,6 kN, yani bir kenardaki 2 ayak için ayak başına ≈ 8,8 kN. Ölü yük düşüldüğünde çözücü sonucu (8,5 kN) ile uyumludur (el hesabı).

**Uyarı (sistem düzeyi):** Ayak ankrajı kalkma kuvvetini yok etmez, yalnızca alt palete aktarır. Alt paletin bunu karşılayabilmesi için ya kendi yükünün ağırlığı ya da araçta form kapalı yükleme veya bağlama gerekir (Bölüm 5.5). Alt paletin boş olduğu durumda (25 kg) bu kuvveti yalnızca çiviler taşır. Alt paletin yükü üst tahtayı aşağı bastırıyorsa, kanca kuvveti önce bu yükü kaldırmak zorundadır ve çivi yükü azalır.

### 6A.2 Alt paletin yükü ile çakışma (yeni şart)
EUR paletlerde yük genelde kenarlara kadar dizilir. V1'deki ayak taban plakası z = 0'da, üst tahtanın üstünde durur. Bu durumda **yük köşede ayak izi kadar yer bırakmak zorundadır.** Seçenekler:
- (a) Etiket ve kılavuz şartı: "Alt yük, her köşede 60 × 60 mm boş alan bırakmalı" (TAHMİN ölçü). Kullanıcıya yük getirir.
- (b) Ayak üst tahtaya hiç basmaz. Düşey yük, paletin yan yüzündeki çatal açıklığından alt tahtaya ya da kamyon tabanına iner. Ayak paletin dış yüzünü saran bir "etek" olur (AK5).
**[SAMİ KARARI]** (a) mı (b) mi? Bu karar ayak konseptini belirler. Pazar girdisi gerekir: sahada yükler köşeye kadar mı dizilir?

### 6A.3 Konseptler
Ortak ahşap kontrolleri:
- Liflere dik basınç: f_c,90,k ≈ 2,5 MPa (C24, DOĞRULANMADI). 17 kN için gereken pençe temas alanı ≈ 6800 mm² (ör. 145 × 47 mm, tahtanın tüm genişliği).
- Çivi çekme: Kalkma, üst tahta ve enine tahtayı takozdan ayırmaya çalışır. Takoz başına çivi sayısı ve çivi çekme dayanımı DOĞRULANMADI. TAHMİN olarak takoz başına 3–5 çivi ve çivi başına 1–2 kN, yani boş palette 3–10 kN. Bu değer **17 kN'un altındadır.** Boş ya da hafif alt palet durumunda çivi sökülmesi gerçek bir risktir. **TEST-BEKLİYOR:** kullanılmış EPAL köşesinde çekme deneyi (palet temini için Sami'ye öneri, CLAUDE.md kural 3).

| Kod | Konsept | Kalkma yük yolu | Yatay kilit |
|---|---|---|---|
| AK1 | **Pençe (kanca):** Ayak plakası köşe takozunun üstünde durur. Mafsallı pençe paletin 800 mm'lik dış yüzünden aşağı iner, köşe takozunun hemen yanındaki çatal açıklığına girer ve enine tahtanın alt yüzüne oturur (kavrama: 22 + 22 = 44 mm, ±3). Kam kolu ile sıkılır. Pençenin ucu tahtanın iç kenarına bakar. | Pençe → enine tahta → çiviler → takoz (boş palette). Yüklü palette yük kendisi karşı ağırlıktır. | Pençenin gövdesi dış yüze dayanır (x), ucu tahtanın iç kenarına basar (x ters yön). L flanşı uzun yüze dayanır (y), pençe yan yüzü takozun yan yüzüne basar (y ters yön). |
| AK2 | **U kelepçe + kama:** Köşeye yatay yönde sürülen U pabuç (alt çene enine tahtanın altında). Kama, elle ya da çekiçle çakılarak sıkılır. | AK1 ile aynı | U'nun gövdesi ve çene kenarları |
| AK3 | **Dil + yaylı kilit:** Ayaktan aşağı inen dil, üst tahtalar arasındaki yaklaşık 41 mm boşluğa girer. Altta yaylı ve döner bir "T" kilit açılır. | Tek üst tahta, 382 mm açıklıkta eğilmeye çalışır, ardından çiviler. **En zayıf yük yolu.** | Dil, tahta kenarlarına basar. |
| AK4 | **Cıvata/vida:** Ayak plakasından köşe takozuna 4 × Ø8 ahşap vidası | Vida dişi → takoz. Masif takozda güçlüdür, **yonga takozda zayıftır** (EPAL yonga takoza izin verir). | Vida kesmesi |
| AK5 | **Etek + pençe (6A.2-b ile):** A dikmesinin L kılıfı paletin dış yüzlerinden aşağı, z ≈ −60'a kadar uzar (etek). Pençe bu eteğin alt ucundan çatal açıklığına girer. Düşey basınç ayak plakası yerine, açıklık içinde alt tahtaya oturan bir pabuçla iner. | AK1 ile aynı. Etek ek olarak takozun yan yüzüne basar. | Etek, iki dış yüzü form kapalı sarar. |

### 6A.4 Değerlendirme (CLAUDE.md ölçütleri; + iyi, 0 nötr, − kötü; tüm puanlar TAHMİN)
| Ölçüt | AK1 Pençe | AK2 U + kama | AK3 Dil + yay | AK4 Vida | AK5 Etek + pençe |
|---|---|---|---|---|---|
| 1. Güvenlik (17 kN kalkma, 5,8 kN yatay) | + (geniş pençe alanı; çivi riski ortak) | + (AK1 ile aynı) / − (kama titreşimde gevşer) | − (tek tahta + çivi, 17 kN taşımaz) | + masif takozda / − yonga takozda | + (en iyi yatay kilit) |
| 2. Kompaktlık | + (pençe ayağa katlanır) | 0 (ayrı parça) | + | + | 0 (etek 60 mm ek boy) |
| 3. Hafiflik, ünite başına ek kütle | ≈ 1,5 kg | ≈ 1,8 kg | ≈ 0,6 kg | ≈ 0,4 kg | ≈ 2,0 kg |
| 4. Kurulum / poka-yoke | + (tek kam hareketi, kilitli konum görülür) | − (çekiç gerekir, sıkılık operatöre bağlıdır) | 0 (boşluk yerini bulmak zordur, hasarlı palette sorun çıkar) | − (alet gerekir, eldivenle yavaş, en az 4 vida × 4 ayak) | + |
| 5. Basitlik | 0 (pençe + kam + pim: 3 parça) | + (2 parça) | − (yay + mafsal) | + | 0 |
| 6. Üretilebilirlik | + (lazer kesim sac) | + | 0 | + | 0 (L kılıf uzar, kaynak gerekebilir) |
| Alt yükle çakışma (6A.2) | Köşe boşluğu gerekir | Köşe boşluğu gerekir | Boşluk yükün altındadır, **erişim yoktur** | Köşe boşluğu gerekir | **Çakışma yok** |
| Palet hasarı (havuz paleti) | Yok | Kama ezer | Az | **Vida deliği açar** (EPAL onarım kurallarına aykırı olabilir, DOĞRULANMADI) | Yok |
| −25 °C | Kam ve pim test edilmeli | Kama buzda kayar | Yay testi gerekir | İyi | Kam test edilmeli |

Pençe boyut kontrolü (el hesabı, TAHMİN): 17 kN, 20 mm moment kolu → M = 340 Nm. 6 × 60 mm sacda σ ≈ 940 MPa çıkar ve **yetmez**. 10 × 80 mm sacda σ ≈ 255 MPa < 355 MPa olur ve yeter. Ahşap alanı şartı (6800 mm²) ile birlikte pençe ≈ 145 × 50 × 8–10 mm olur, kütlesi ≈ 0,5–0,6 kg. Kam ve pimle birlikte ayak başına ≈ 0,75 kg, ünite başına (2 ayak) **≈ 1,5 kg** (TAHMİN). HESAP-BEKLİYOR: CalculiX ile pençe kökü ve kam pimi.

### 6A.5 Öneri
**AK1 (pençe + kam), alt yük köşede boşluk bırakmıyorsa AK5'e (etek) geçilebilecek şekilde tasarlansın.** Gerekçeler: hızlıdır (tek hareket), alet gerekmez, paleti delmez, kilitli konumu görsel olarak denetlenir ve yatay kilidi her iki yönde verir. AK3 güvenlik ölçütünde elenir. AK4 hız, poka-yoke ve yonga takoz nedeniyle elenir. Ek kütle ünite başına yaklaşık 1,5 kg (TAHMİN) ve 12 kg bütçesine eklenmelidir. Bu, kalkma kuvvetini azaltan topoloji arayışını (A9) değerli kılar.

## 7. Kamyon iç yüksekliği ve kalan yük yüksekliği

| Araç | İç yükseklik H_iç | Etiket |
|---|---|---|
| Standart tenteli treyler | 2700 mm (13,62 × 2,48 m) | KAYNAK: [DSV tenteli treyler](https://www.dsv.com/road-transport/trailer-types-and-dimensions/curtain-trailers) |
| Mega treyler | 2940 mm (13,62 × 2,48 m) | KAYNAK: [DSV mega treyler](https://www.dsv.com/en/our-solutions/modes-of-transport/road-transport/trailer-sizes/mega-trailer). Not: Sayfa yükseklik ölçüsünün iç ölçü olduğunu açıkça yazmıyor. Üreticiye ve yıla göre değişir. |

Formül (s: forklift ile yerleştirme ve tavan payı, TAHMİN 50 mm):

**h_üst = H_iç − 144 (alt palet) − H − 144 (üst palet) − s**

Alt palet yükü için kalan yükseklik ≤ H − (kol/durdurucu alt boşluğu, TAHMİN 20 mm) olur.

| Kademe | H | h_üst tenteli (2700) | h_üst mega (2940) |
|---|---|---|---|
| 1 | 1000 | 1362 | 1602 |
| 2 | 1125 | 1237 | 1477 |
| 3 | 1250 | 1112 | 1352 |
| 4 | 1375 | 987 | 1227 |
| 5 | 1500 | 862 | 1102 |
| 6 | 1625 | 737 | 977 |
| 7 | 1750 | 612 | 852 |

Bu tablo kademeli etikete basılmalıdır: "Bu delikte üst yük en çok X mm (tenteli) / Y mm (mega)". H = 1750, tenteli treylerde üst yükü 612 mm ile sınırlar. Tenteli treyler için en verimli kademeler yaklaşık H = 1125–1250 aralığıdır (alt ve üst yük eşit yükseklikte olur, TAHMİN).

## 8. Katlanmış ölçü hedefi — **[SAMİ KARARI]**

| Ölçüt | Seçenek A: en uzun boy ≤ 1000 mm | Seçenek B: en uzun boy ≤ 800 mm | Seçenek C (referans): ≤ 1200 mm |
|---|---|---|---|
| Kademe sayısı (dikme / X / yatay kol / diyagonal kol) | 2 / 3 / 2 / 3 | 3 / 3 / 2 / 4 | 2 / 2 / 1 / 2 (TAHMİN) |
| Ünite toplam boru (Bölüm 4) | ≈ 14,4 m | ≈ 13,7 m | ≈ 12 m (TAHMİN) |
| Pim ve kilit sayısı | Orta | En yüksek (her kademe için bir kilit, kurulum adımı artar) | En düşük |
| Rijitlik | İyi | En düşük (en çok bindirme boşluğu birikir, burkulmada kusur büyür) | En iyi |
| EUR palet üzerinde dönüş taşıması | 1000 < 1200, palet boyuna yatar | 800, palet enine de boyuna da yatar, 2 yönde dizilebilir | 1200, palet boyuna tam oturur |
| Elle taşıma | Kolay | En kolay | Hantal (kol boyu kadar) |
| Katlanmış hacim, ünite (TAHMİN) | yaklaşık 1000 × 250 × 120 = 30 L | yaklaşık 800 × 280 × 140 = 31 L | yaklaşık 1200 × 220 × 100 = 26 L |

Not: Toplam boru boyu B'de daha kısa görünse de bunun nedeni dikme ve X için aynı kademe sayısının kullanılmasıdır. Diyagonal kol B'de 4 kademeye çıkar. Bu, en zayıf ve en çok boşluk biriktiren eleman olur.

**Öneri (TAHMİN): Seçenek A (≤ 1000 mm)** baz hedef olsun. Gerekçeler:
1. Diyagonal kolda 4 kademe gerektirmez.
2. Dönüş taşımasında EUR palet boyuna sığar. Bir palete katlanmış üniteler 3 sıra enine ve birkaç kat olarak dizilebilir. HESAP-BEKLİYOR: palet başına ünite sayısı (CAD).
3. B'nin tek ek kazancı olan "palet enine sığma", dönüş taşımasında zorunlu değildir.

Diyagonal kol ilk modelde katlanmış boyu belirleyen elemandır. K1 alternatifi (çekme elemanı, şerit ya da zincir) seçilirse en uzun boy dikme ile sınırlanır ve B kolaylaşır.

## 9. Kullanım koşulları ve ergonomi

### 9.1 Soğuk depo (−25 °C)
- Malzeme: Bölüm 3.4. Kaynaklı, çentik etkili bölgeler M2 ya da M3 olmalıdır.
- Yaylı pim ve klipsler −25 °C'de işlev testinden geçmelidir (TAHMİN: yay çeliği uygundur, plastik tutamaklar risklidir).
- Plastik parçalar: PA6 soğukta kırılganlaşır. POM, PA12 ya da TPU tercih edilmelidir (TAHMİN, DOĞRULANMADI).
- Teleskoplarda buzlanma: perforasyon, su tahliyesine ve buzun kırılmasına yardım eder. Gres kullanılmamalı (soğukta katılaşır), kuru kaydırıcı tercih edilmelidir (TAHMİN).
- Çıplak elle metale temas yaygın bir soğuk depo sorunudur. Tutamak bölgeleri plastik kaplı olmalıdır (TAHMİN).
- Sürtünme: μ ≤ 0,20 (Bölüm 6.1).

### 9.2 Eldivenle kullanım (TAHMİN, standartla doğrulanacak)
- Pim halkası iç çapı ≥ 30 mm. Tek elle, kalın kış eldiveniyle çekilebilmeli.
- Pim çekme kuvveti 20–50 N aralığında olmalı. Titreşimde kendiliğinden çıkmamalı (yaylı kilit ya da 90° çevirmeli bayonet).
- Kilit ve tutamak çevresinde ≥ 25 mm parmak boşluğu bulunmalı. Sıkıştırma (pinch) noktaları kapatılmalı.

### 9.3 Poka-yoke
| Risk | Önlem |
|---|---|
| Ünite 1 ve 2'nin karıştırılması | Üniteler özdeş ve 180° döndürülmüştür, karıştırma mümkün değildir (tasarım gereği). |
| Kolun yanlış dikmeye takılması | Kol–dikme pimi asimetrik: kol ucu Ø12, ancak dikme tepesi tarafında tek yönlü kılavuz (D kesitli pim ya da çıkıntılı kulak). Kol ters takılamaz. |
| Dikmelerin farklı kademelerde bırakılması | Her deliğin yanında renk + numara. Tüm dikme ve kollarda aynı numaranın görülmesi kural olur. Üst kol, iki dikme aynı kademede değilse geometrik olarak takılamaz (yatay kol eğilir, durdurucu oturmaz; tasarım hedefi, TAHMİN). |
| Pimin tam oturmaması | Kilit pimi tam oturduğunda renkli bant görünür, oturmadığında görünmez (görsel kontrol). |
| Kayıp pim | Tüm pimler kablo ya da zincirle üniteye bağlıdır. |
| Kademeden fazla yükleme | Her kademede "max. kg" etiketi bulunur (HESAP-BEKLİYOR). |

### 9.4 Etiket (her ünitede, darbeye ve soğuğa dayanıklı)
1. Kademe tablosu: numara, renk, H, max. yük (kg), tenteli ve mega için max. üst yük yüksekliği (Bölüm 7).
2. "Üst palet durdurucu takozlara oturtulmalı ve kayışla bağlanmalıdır."
3. "İstif tek başına devrilmeye karşı güvenli değildir. Araçta form kapalı yükleme ya da bağlama zorunludur."
4. Tie-down bağlama sınırı ya da yasağı (LC8, **[SAMİ KARARI]**).
5. Kullanım sıcaklığı: −25 °C ile +50 °C (+50 °C TAHMİN).
6. Seri no, üretim yılı, kontrol aralığı.

### 9.5 Diğer senaryolar (sonraki revizyonda ayrıntılandırılacak)
- Eğimli zemin: Rampada yükleme %3 eğimde (yaklaşık 1,7°, TAHMİN), LC1'e eğimden gelen yatay bileşen (0,03 g) eklenir. Karayolu durumlarının yanında küçük kalır.
- Streç film olmadan: Üst yük, üst palette bağlanmamışsa yükün kendi devrilmesi aparatın kapsamı dışında kalır. Ancak h_G büyüdükçe LC3 momenti artar. Kullanım kılavuzunda belirtilmelidir.
- Tek kişiyle kurulum: Ünite ≤ 12 kg olmalı. Kurulum sırasında ünite kendi ayakları üzerinde durabilmeli (LC7b).

## 10. Açık noktalar ve görev önerileri
| No | Konu | Sorumlu |
|---|---|---|
| A1 | 12 kg hedefi mevcut topolojiyle tutmuyor (Bölüm 4). K1–K5 alternatiflerinin kütle ve emniyet taraması | analiz-optimizasyon |
| A2 | LC1–LC8 için PyNite modeli. Baskın LC'nin, S_y ve S_b değerlerinin bulunması. Pim hesabı | analiz-optimizasyon |
| A3 | Doğal frekans (Bölüm 5.2) | analiz-optimizasyon |
| A4 | Alt palet üst tahtasında ayak ezilmesi | analiz-optimizasyon |
| A5 | 750 kg'nin palet dahil olup olmadığı. LC7a kabul ölçütü. LC8 bağlama politikası. Yaprak yaylı araç izni. Katlanmış ölçü A/B/C seçimi | Sami |
| A6 | EN 12195-1, EN 13698-1 ve CTU Code 2014 birincil metinlerinin edinilmesi (ücretli olabilir, satın alma için Sami'ye öneri) | Sami |
| A7 | L kılıf içindeki kare borunun nasıl tutulacağı (L açık kesittir, boruyu sarmaz): kılavuz şerit, perçinli kapak ya da K5 | cad-tasarimci + bas-muhendis |
| A8 | Galvaniz kalınlığının teleskop boşluğuna etkisi, M1 ve M2 karşılaştırması | uretilebilirlik |
| A9 | Chevron (V2/S1) ve tek bacak (S2) topolojilerinde ayak kalkma ve yatay kuvvetleri, bacak burkulması | analiz-optimizasyon |
| A10 | AK1 pençe kökü, kam pimi ve ahşap temas basıncının CalculiX ile kontrolü | analiz-optimizasyon |
| A11 | V4: yalnız çekme çalışan halat X için çözücüye "çekme-only" iterasyonu, gereken ön gerilme, üst başlık burkulması | analiz-optimizasyon |
| A12 | EPAL köşesinde çivi çekme deneyi (boş palet). Kullanılmış palet temini için Sami'ye öneri | Sami |
| A13 | Alt yük köşeye kadar mı dizilir? (6A.2) Pazar girdisi | pazar-gereksinim |
| A14 | Köşe başlığı ve tepe kancası (TK1) CAD modeli. Forklift çatalıyla çarpışma kontrolü | cad-tasarimci |

## 11. Kısa uç üst başlık — V4 fikri (zincir/halat X'i mümkün kılmak için)

**Sorun:** Kısa uçta (x = 0 düzlemi) A tepesi ile B tepesi arasında y yönünde bir eleman yoktur. Yalnız çekme çalışan iki çapraz (zincir ya da halat), üst başlık olmadan bir **mekanizma** oluşturur: dikme tepeleri birbirine yaklaşabilir, ön gerilme verilemez. Ön gerilmeyi taşıyacak bir basınç elemanı (üst başlık) ve bir alt başlık gerekir. Alt başlık görevini, AK1 pençeleriyle alt palete kilitli ayaklar ve alt palet üstlenir (Bölüm 6A). Alt yükle çakışma nedeniyle (6A.2) z = 0'da y yönünde bir taban rayı kullanılamaz.

| Kod | Üst başlık seçeneği | Kütle (TAHMİN) | Artı | Eksi |
|---|---|---|---|---|
| ÜB1 (öneri) | **Diz mafsallı katlanır çubuk** (merdiven açacağı, ladder spreader tipi): A tepesi ile B tepesi arasında 2 × 400 mm, ortada diz mafsalı, ölü noktayı geçen (over-center) dayamalı kilit. Kesit 40 × 20 × 1,5 dikdörtgen boru. | 0,8 m × 1,34 kg/m + mafsal 0,25 ≈ **1,3 kg** | B, A'ya kayarken diz kendiliğinden aşağı katlanır ve dikmeye paralel yatar (katlanmış zarf büyümez, 400 < 990). Kurulumda ünite açılınca diz kendiliğinden kilitlenir (ek adım yok). | Diz kilidi, ön gerilmede basınç ölü noktadan **kilide doğru** itecek şekilde tasarlanmalıdır. Aksi halde mekanizma açılır. Burkulma, mafsal sabit kabulüyle L = 800 için P_cr ≈ 37 kN (el hesabı, zayıf eksen I ≈ 11 500 mm⁴). HESAP-BEKLİYOR. |
| ÜB2 | Teleskopik başlık, 2 kademe, pimli | ≈ 1,2 kg | Rijit | 420 mm'lik katlanmış parça y yönünde kalır ve zarfı büyütür. Ek pim adımı gerekir. |
| ÜB3 | Üst paletin kendisi başlık olarak (K2) | 0 kg | Parça yok | Ön gerilme, palet yerleşmeden verilemez. Köşe başlığı boşluğu (≤ 10 mm, 6.3.3) gerginliği boşaltır. Kurulum sırasında ünite stabil değildir (LC7b). **Elenir.** |
| ÜB4 | Kısa uç yatay taşıyıcı kol: y yönünde, üst paletin 3 alt tahtasının altından geçen, eğilmeye çalışan kol | ≈ 2,0 kg | Çok işlevli: üst paletin orta alt tahtasını da taşır, uzun kenar kollarının yükünü azaltır | Eğilme nedeniyle kesit büyür. Katlanma ÜB1 ile aynı diz mafsalı ister. |

Çapraz eleman seçenekleri (her kısa uçta 2 adet, L ≈ √(800² + 1750²) ≈ 1924 mm):
| Eleman | Kütle, 2 adet + 2 gergi (TAHMİN) | Not |
|---|---|---|
| Çelik halat Ø6 (yaklaşık 0,13 kg/m), gergi (turnbuckle) ya da kamlı gergi | ≈ 0,9 kg | Önerilen. Minimum kopma kuvveti ≈ 20 kN (TAHMİN, katalogdan doğrulanacak). |
| Zincir 6 mm (yaklaşık 0,8 kg/m) | ≈ 3,5 kg | Ağır. Titreşimde çarpar ve ses yapar. |
| Polyester kayış | ≈ 0,4 kg | Uzama (creep) ön gerilmeyi düşürür. −25 °C'de kilidin işlevi test edilmelidir. |

Kuvvet tahmini (el hesabı, TAHMİN): Kısa uç başına yanal kuvvet ≈ 0,8 × 750 × 9,81 / 2 ≈ 2,9 kN. Çapraz açısı cos θ = 800/1924 = 0,42, dolayısıyla çapraz kuvveti ≈ 7,1 kN, emniyetle 14 kN. İki çaprazın da gergin kalması için ön gerilme T₀ ≥ F/2 ≈ 3,5 kN gerekir (TAHMİN kuralı). Ön gerilme, başlığa ≈ 2 × 3,5 × 0,42 ≈ 2,9 kN basınç verir. HESAP-BEKLİYOR (A11).

**V4 kütle dengesi (Bölüm 4 tabanına göre, TAHMİN):** X boruları (5,76 m × 1,58 kg/m ≈ 9,1 kg) çıkarılır, ÜB1 (1,3 kg) ve halat X (0,9 kg) eklenir. **Net ≈ −6,9 kg/ünite.** Zincirle net ≈ −4,3 kg. V4, 12 kg hedefine ulaşmak için şu ana kadarki en büyük kazançtır ve skor tablosuna aday olarak girmelidir (puanlama A11'den sonra).

## 12. Chevron topolojisi ve kol sayısı — [SAMİ KARARI]

**Analiz bulgusu (2026-11-29, numpy çerçeve çözücü):** Uzun kenarda ters V (chevron) kullanılırsa yatay kolun orta açıklık eğilmesi ortadan kalkar ve yatay kolda SF 0,87'den 22'ye çıkar. Önerilen düzende her ünite A ve B dikmesinin altından (z = 150) birer bacak çıkarır. Bacaklar yatay kolun ortasında (x = 600) birleşir. Bu durumda **ünite başına kol sayısı 2'den 3'e çıkar** (1 yatay + 2 bacak).

Sami'nin konsepti (CLAUDE.md): "Ünite başına 2 kol (1 diyagonal + 1 yere paralel), toplam 4 kol."

| Seçenek | Ünite başına kol | Tanım | Kol eğilmesi | Bacak boyu (H = 1750) / katlanmış kademe | Kol borusu, V1'e göre Δ kütle (TAHMİN) | Ek pim / kurulum adımı | Konsepte etkisi |
|---|---|---|---|---|---|---|---|
| S0 (V1) | 2 | 1 yatay + 1 diyagonal (A alt → karşı B tepe) | **Baskın, SF 0,87** | 2040 mm / 3 kademe | 0 | 0 | Konsept korunur, ama **RED** |
| S1 (chevron, analiz önerisi) | 3 | 1 yatay + 2 bacak (A alt ve B alt → kendi kenarındaki kol ortası) | Yok (SF 22) | 1709 mm / 2 kademe (930 mm ≤ 1000) | +0,84 m ≈ **+1,3 kg** | Ünite başına +1 bacak, +2 pim (≈ +2 adım) | "2 kol" sayısı değişir. Simetri ve özdeş ünite korunur. |
| S2 (yarım chevron) — **RED (A9, 2026-11-29)** | 2 | 1 yatay + 1 bacak (A alt → kol ortası), her uzun kenarda tek bacak | **Azalmaz**, LC1 kol SF'si V1 ile aynı | 1709 mm / 2 kademe | −1,6 kg (anlamsız, RED) | 0 | Mekanizma riski var, aşağıya bakınız |
| S3 | 2 | 1 yatay (dikdörtgen 50 × 30 dik yönlü) + 1 diyagonal, orta destek yok | Azalır, kalkmaz | 2040 / 3 | Yatay kol ağırlaşır (HESAP-BEKLİYOR) | 0 | Konsept korunur, kütle artar |

**A9 sonucu, S2 RED** (analiz-optimizasyon, `analiz/cerceve.py`, T-K2 tek bacak denemesi, 2026-11-29 00:45): A dikmesi, kolun A yarısı ve bacak rijit bir üçgen oluşturur. Ancak bu üçgen yalnız mafsallı A ayağına ve kolun ikinci yarısı üzerinden karşı B tepesine bağlıdır. B tepesinin x yönünde başka tutucusu olmadığından üçgen A ayağı etrafında dönebilir ve bu modu yalnız kolun ikinci yarısının eğilme rijitliği tutar. Kol ortasına 1 kN düşey yük verildiğinde bacak eksenel kuvveti ≈ 0 çıkar ve kol ortası x yönünde 7,5 mm kayar. LC1'de yatay kol SF'si V1 ile aynıdır. Sistem burkulma katsayısı λ = 1,69'dur (< 3,0). Sonuç: S2 ne kolu rahatlatır ne de x rijitliği verir. S1'de ise (iki bacak) kol SF'si 0,87'den 22,7'ye çıkar. S1'de λ X çaprazla sınırlıdır (tarama sürüyor).

**[SAMİ KARARI] K-12:** Uzun kenar kol topolojisi hangisi olsun?
- **S1**: Analiz önerisi. En yüksek emniyet, +1 parça/ünite, "2 kol" yerine "3 kol".
- ~~S2~~: A9 ile RED (yukarıya bakınız).
- **S3**: V1 topolojisi korunur, yatay kol daha ağır kesitle yapılır. "2 kol" konsepti değişmez, kütle artar (HESAP-BEKLİYOR).

Baş Mühendis önerisi (A9 sonrası): **S1 (3 kol/ünite) tek geçerli chevron seçeneğidir. S3, V1 topolojisinin daha ağır kesitle yapılmış halidir.** Sami'ye sunulan karar S1 ile S3 arasındadır: "2 kol" konseptinden vazgeçip ünite başına +1 bacak ve ≈ +1,3 kg eklemek mi, yoksa konsepti koruyup kol kesitini (ve kütleyi) büyütmek mi. Her iki seçenekte de kol ortası düğümü üst yüzde çıkıntısız olmalıdır (6.3.5). Bölüm 11 notu analizle teyit edildi: halat ya da zincir X için üst başlık şarttır.

## Kaynaklar (bu çalışmada açılıp okunanlar)
1. Health and Safety Authority (IE) / Avrupa Komisyonu, *European Best Practice Guidelines on Cargo Securing for Road Transport*, 2014. EN 12195-1 ivmeleri (s. 12, 16–17) ve Ek 3 sürtünme tablosu (s. 89). https://www.HSA.ie/eng/Vehicles_at_Work/Load_Securing/Guidance_and_Publications/2014_European_Best_Practice.pdf
2. TIS-GDV, karayolu ivmeleri. https://tis-gdv.de/?p=39087
3. TIS-GDV, DIN EN 12195-1:2011 devrilme katsayıları. https://tis-gdv.de/?p=41253
4. TIS-GDV, CTU Packing Guidelines yük tablosu. https://www.tis-gdv.de/?p=26301
5. Ahlbeck, D. R., Battelle Columbus Laboratories, 1971. https://www.osti.gov/servlets/purl/6780870
6. Lansmont, ASTM D4169 Truck Profile Update Rationale, Rev. 3, 2016. https://www.lansmont.com/wp-content/uploads/2016/06/ASTM-D4169-Truck-Profile-Update-Rationale-Rev.-3-9-22-16.pdf
7. DSV, Curtain trailers. https://www.dsv.com/road-transport/trailer-types-and-dimensions/curtain-trailers
8. DSV, Mega trailer. https://www.dsv.com/en/our-solutions/modes-of-transport/road-transport/trailer-sizes/mega-trailer
9. EPAL, Euro palet veri sayfası. https://cn.epal-pallets.org/fileadmin/user_upload/ntg_package/images/Produktdownloads/Produktdatenbla__tter/GB/EPAL-DS_Europalette_QR-Code_GB.pdf
10. Salzgitter Flachstahl, StronSal kaplı yapı çelikleri (EN 10346). https://salzgitter-flachstahl.de/en/products/stronsal-galvanized-products/steel-grades/stronsalsupsup-coated-structural-steels.html
11. Tata Steel Nederland, S355J2H (EN 10219). https://products.tatasteelnederland.com/product-ranges/tubes/structural-tubes/s355j2h
12. BSI Knowledge, EN 12195-1:2010 katalog sayfası (yalnızca künye). https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces/standard
13. Mecalux, Euro pallets EPAL (parça ölçü tablosu, ikincil kaynak). https://www.mecalux.com/warehouse-manual/pallet/euro-pallet
14. EPAL 1 ürün veri sayfası (Qimarox kopyası). https://www.qimarox.com/wp-content/uploads/2020/12/EPAL1_Produktdatenblatt_GB.pdf
15. Wikipedia, EUR-pallet (yalnızca genel ölçüler ve en az 78 çivi; parça ölçüsü vermiyor). https://en.wikipedia.org/wiki/EUR-pallet

## Değişiklik geçmişi
| Sürüm | Tarih | Değişiklik |
|---|---|---|
| v1 | 2026-11-29 | İlk sürüm: V1 topolojisi, yük durumları, tutma şartı, kamyon yüksekliği, katlanmış ölçü seçenekleri, kullanım koşulları |
| v1.1 | 2026-11-29 | V1 analiz bulguları işlendi. EPAL parça ölçüleri (Bölüm 2, kısmen doğrulandı). 6.3 chevron topolojisine göre somutlaştırıldı: köşe başlığı ve tepe kancası (TK1); kalkma kuvveti kabulü 0,3·m·g yerine kanca başına 3,3 kN (el hesabı). Yeni Bölüm 6A: ayak ile alt palet arasındaki bağlantı (AK1–AK5, öneri AK1, alt yükle çakışma şartı). Yeni Bölüm 11: kısa uç üst başlık ve halat X, V4 fikri (≈ −6,9 kg/ünite, TAHMİN). Yeni Bölüm 12: chevron ve kol sayısı, [SAMİ KARARI] K-12 (S1/S2/S3). Açık noktalar A9–A14 eklendi. A9 sonucu: S2 RED, öneri S1 ya da S3. |
