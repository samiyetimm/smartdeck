# SmartDeck Teknik Şartname — v1

| Alan | Değer |
|---|---|
| Sürüm | v1 (taslak, ONAYSIZ) |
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

Not: Alt paletin üst tahtası ayak altında ezilmeye karşı kontrol edilmelidir. Ayak taban plakası köşe takozunun üstüne denk gelmelidir (köşe takozu yaklaşık 145×100 mm, DOĞRULANMADI). HESAP-BEKLİYOR: ayak taban basıncı ve ahşabın liflere dik basınç dayanımı.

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

### 6.3 Şart: pozitif kilit (form fit)
1. Her yatay kolun üstünde, üst paletin alt tahtalarının ya da takozlarının arasına giren **durdurucu takozlar** bulunur. Takozlar x ve y yönünde paleti hapseder. Tasarım kuvveti, her yatay yönde 0,8·m·g = 5,9 kN'dur ve tek bir durdurucu çiftine gelir (TAHMİN, muhafazakâr).
2. Palet ile durdurucu arasındaki boşluk ≤ 10 mm olmalıdır (TAHMİN). Boşluk, frenlemede darbeye (impact) yol açar.
3. **Kaldırmaya karşı tutma:** Üst palet aparata kayış ya da kanca ile bağlanır. Spanzet (kayış) noktaları dikme tepelerinde olmalıdır. Tasarım kuvveti: 0,3·m·g yukarı (TAHMİN, **[SAMİ KARARI]**). Alternatif: üst paletin takozunu kavrayan, kendinden kilitli tepe kancası.
4. Durdurucular, aparat katlanınca kol profilinin içine ya da yanına yatmalıdır. Katlanmış ölçüyü büyütmemelidir (çok işlevli parça).
5. EUR palet tahta ve takoz ölçüleri ±3 mm toleranslıdır (EPAL çizimindeki ±3 mm işaretleri; KAYNAK: EPAL veri sayfası, ancak hangi ölçüye ait olduğu net değil, DOĞRULANMADI). Durdurucu yerleşimi bu toleransı ve hasarlı paletleri tolere etmelidir.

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

## Değişiklik geçmişi
| Sürüm | Tarih | Değişiklik |
|---|---|---|
| v1 | 2026-11-29 | İlk sürüm: V1 topolojisi, yük durumları, tutma şartı, kamyon yüksekliği, katlanmış ölçü seçenekleri, kullanım koşulları |
