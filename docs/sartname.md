# SmartDeck Teknik Şartname — v1.14

| Alan | Değer |
|---|---|
| Sürüm | **v1.14** (TASLAK, ONAYSIZ; 2026-12-12): §23.9 SK-a İÇ kesinleştirme (K-82, K-83), Sami onayı bekliyor. Önceki **v1.13** (TASLAK, ONAYSIZ; 2026-12-11): §23 — Sami 2026-12-10 senkron teleskop / ünite ≤ 25 kg / tık kilit / sık kademe; konsept ölçütleri; çelişki §23.8 [SAMİ KARARI]. Önceki: **v1.12** (taslak, ONAYSIZ; 2026-12-10): §22.8 — Sami'nin rapor-2026-12-09 kararları cevapsız, Baş Mühendis önerileri VARSAYILAN (teleskop yok, 4 kademe lama H1000/1250/1500/1750, katlı en uzun ≤ 1150), Sami onayı bekliyor (K-64). Önceki: **v1.11** (taslak, ONAYSIZ; 2026-12-09): Bölüm 22 — Sami kararları S-a/S-b/S-c (elle taşınan parça ≤ 25 kg, dorse zarfı 19/13 mm mutlak · 14/9 tasarım, yük zarfı tam ayak izi, nominal 750 kg), DD-L8 ince dış dikme tanımı, teleskop sapması [SAMİ KARARI]. Çelişkide sıra: 22 > 21 > 20 > 19. Önceki: **v1.10a** (taslak, ONAYSIZ; 2026-12-08): §21.5 Sami cevabı (alt yük kenara kadar) ve dikme konumu karar maddesi, §21.6 kurulum anı zarfı ve kurulum sırası (K-49…K-52). Önceki: **v1.10** (taslak, ONAYSIZ; 2026-12-07 gündüz): Bölüm 21 (palet ayak izi kuralı bağlayıcı, dış dikme kapalı, alt palet yük zarfı hedefi, ince köşe kavrama fizibilitesi; Sami kararı 2026-12-07). Çelişkide sıra: 21 > 20 > 19 > 18. Önceki: **v1.9** (taslak, ONAYSIZ; 2026-12-07): Bölüm 20 (v0 şartlı dondurma, teleskop boşluğu, geçici etiket). Çelişkide sıra: 20 > 19 > 18. Önceki: **v1.8** (taslak, ONAYSIZ; 2026-12-06): Bölüm 19 (paket B kesitleri, yük etiketi tablosu, hesap kuralları). Çelişkide sıra: Bölüm 19 > 18 > 17 > 16. Önceki: **v1.7** (2026-12-05): Bölüm 18. Önceki: **v1.6** (taslak, ONAYSIZ; 2026-12-04): Bölüm 17. Önceki: **v1.5** (taslak, ONAYSIZ; 2026-12-03): Bölüm 16 (pençe şartı ≥ 19,2 kN, test 6 kapsamı, pençe çekme testi). Çelişkide sıra: Bölüm 16 > 15 > 14 > 13. Önceki: **v1.4** (2026-12-02): Bölüm 15 (dikme 70/65 bazı, T-14.1 yeni tanım, T-14.6 oturtma/düşürme testi, R-8 kullanım kısıtı, Ø16 dikme pimi). Çelişkide sıra: Bölüm 15 > 14 > 13 > eski bölümler. Önceki: v1.3 (taslak, ONAYSIZ). v1.3'ün yeniliği Bölüm 14 (form kilitli taşıma, son sıra, kullanım koşulu, kurulum/forklift hatası LC-K). Bölüm 13 analiz yöntemi bağlayıcı kalır. Çelişkide sıra: Bölüm 14 > Bölüm 13 > eski bölümler. |
| Tarih | 2026-12-07 (v1.10); 2026-12-02 (v1.4); 2026-11-30 (v1.3) |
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
- Akmaya karşı statik emniyet katsayısı **S_y ≥ 2,0**, burkulmaya karşı **S_b ≥ 3,0**. Bu katsayılar, Bölüm 5'teki tasarım yüklerinin (ivmeler ve φ dahil) **üstüne** uygulanır. v1.2: Her iki katsayı da **yük çarpanı** olarak tanımlanır. S_b, kusursuz sistemin elastik özdeğeri değildir; kusurlu ve 2. mertebe bir kontroldür (tanım: Bölüm 13.2).
- ~~Tek ünite ≤ **12 kg** (karar 2026-11-28).~~ **v1.11 (S-a): kalktı → elle taşınan her parça ≤ 25 kg (§22.3).** Dış taşma ve yük zarfı: §22.2.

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
| **v1.2 güncel (Bölüm 13.3–13.4 bu tablonun yerini alır)** | Dikme kademe pimi **Ø14**, delik Ø14,5, **yalnız H kademe delikleri (adım 125 mm)**. X, kol, bacak ve uç pimleri **Ø10**, delik Ø10,5 (S6, 2 çeşit). Tüm pimler **tutsak pim**dir (kendi yuvasından tamamen çıkmaz). | — | Ø12 kol pimi kaldırıldı |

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
1. Kademe tablosu: numara, renk, H, max. yük (kg), tenteli ve mega için max. üst yük yüksekliği (Bölüm 7). **Güncel max. yük değerleri: §19.2 (v1.8, geçici).**
2. "Üst palet durdurucu takozlara oturtulmalı ve kayışla bağlanmalıdır."
3. "İstif tek başına devrilmeye karşı güvenli değildir. Araçta form kapalı yükleme ya da bağlama zorunludur."
4. Tie-down bağlama sınırı ya da yasağı (LC8, **[SAMİ KARARI]**).
5. Kullanım sıcaklığı: −25 °C ile +50 °C (+50 °C TAHMİN).
6. Seri no, üretim yılı, kontrol aralığı.

### 9.5 Diğer senaryolar (sonraki revizyonda ayrıntılandırılacak)
- Eğimli zemin: Rampada yükleme %3 eğimde (yaklaşık 1,7°, TAHMİN), LC1'e eğimden gelen yatay bileşen (0,03 g) eklenir. Karayolu durumlarının yanında küçük kalır.
- Streç film olmadan: Üst yük, üst palette bağlanmamışsa yükün kendi devrilmesi aparatın kapsamı dışında kalır. Ancak h_G büyüdükçe LC3 momenti artar. Kullanım kılavuzunda belirtilmelidir.
- Tek kişiyle kurulum: ~~Ünite ≤ 12 kg olmalı.~~ (v1.11: elle taşınan her parça ≤ 25 kg, §22.3). Kurulum sırasında ünite kendi ayakları üzerinde durabilmeli (LC7b).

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

## 13. § Analiz yöntemi (v1.2) — bağlayıcı

Hazırlayan: Baş Mühendis (öneri, 2026-11-29). Girdi: `docs/denetim-2026-11-29.md` (B1, B2, B3, B5, B6, B7, B8, B9, Y3, Y5, T1, C2), `docs/uretilebilirlik-2026-11-29.md`, `docs/devrilme-duyarlilik.md`. Bu bölüm analiz-optimizasyon için **tek yöntem** tanımlar. Kalite Denetçi bu bölüme göre denetler. Onay kuralı değişmez (CLAUDE.md kural 2).

Norm atıfları EN 1993-1-1:2005, EN 1993-1-3:2006 ve EN 1993-1-8:2005 metinlerine yapılmıştır. Bu çalışmada norm metinleri açılıp okunamadı (ücretli). Madde ve tablo numaraları hafızadan yazılmıştır. Emin olunmayanlar **(doğrulanmalı)** diye işaretlidir. Genel olarak tüm atıflar DOĞRULANMADI sayılır, A6 (norm edinimi) kapanana kadar.

### 13.0 Genel kurallar
| No | Kural | Gerekçe |
|---|---|---|
| G1 | Tüm dayanımlar **karakteristik** değerle alınır: γM0 = γM1 = 1,0. Emniyet, yüklere **yük çarpanı α** olarak uygulanır: S = α_göçme (ilk akma ya da kapasite). | CLAUDE.md emniyet katsayısı tanımı global. Kısmi katsayılarla karıştırılmaz. |
| G2 | **f_u tabanlı** (gevrek ya da yırtılma türü) kontroller, yani ezilme (Tablo 3.4), net kesit kopması, blok yırtılmasının çekme kısmı ve pim kesmesi, dayanımları **1/1,25** ile azaltılarak yapılır (γM2/γM0 = 1,25 oranı korunur). Bu, f_u tabanlı modlarda fiilen S ≥ 2,5 demektir. | Eurocode'un akma ve kopma modları arasındaki güvenilirlik farkını korumak. EN 1993-1-1 §6.1 Not 2B (γM0 = 1,0, γM2 = 1,25 önerilen değerler, doğrulanmalı). |
| G3 | 2. mertebe etkileri doğrusal değildir. **SF, gerilme oranı olarak (fy/σ) raporlanmaz.** α, yükler α ile çarpılarak çözülür ve kapasiteye ulaşılan α aranır (kapalı form ya da bisection, 13.1.4). | Denetim B3: doğrusal ölçekleme muhafazakâr değil. |
| G4 | Tasarım kalınlığı **t = t_nom − 0,04 mm** (Z275 kaplama payı). Tüm kesit, delik ve pim hesaplarında kullanılır. | EN 1993-1-3 §3.2.4(3) (doğrulanmalı). Denetim B7. |
| G5 | Kesit sınıfı, kare boruda c = b − 3t (Tablo 5.2 notu) ile hesaplanır. Basınçtaki iç parça için sınıf 3 sınırı **c/t ≤ 42ε**, ε = √(235/fy). Kodda sabit 34 değeri kaldırılır. Sınıf 4 kesitlerde etkin kesit EN 1993-1-3 §5.5 ve EN 1993-1-5 §4.4 ile alınır (doğrulanmalı). | EN 1993-1-1 Tablo 5.2. Denetim T1. S350: 42ε = 34,4. S550: 27,5. |
| G6 | Kesme ve burulma gerilmesi çerçeve elemanlarında ihmal edilebilir. Pençe, kol kulağı ve kanca detaylarında ihmal edilmez (von Mises). | Denetim C3. |
| G7 | Duyarlılık koşuları paylaşılan `analiz/sonuclar/<V>_H<H>.csv` dosyalarına yazmaz (`yaz=False`). | Denetim §1 notu. |

### 13.1 Eleman kontrol yöntemi (Madde 1)

**Karar: BİRİNCİL yöntem (a), 2. mertebe elastik analiz ve eşdeğer kusurlar artı teleskop eklem kırıkları. (b) χ yöntemi duyarlılık olarak raporlanır.**

Gerekçe:
1. (a), EN 1993-1-1 §5.2.2(3)a ve (7)a'nın (doğrulanmalı) izin verdiği yoldur: tüm kusurlar analize girerse ayrıca eleman stabilite kontrolü gerekmez, kesit kontrolü yeterlidir.
2. SmartDeck'in asıl zayıflığı teleskop boşluğundan gelen **eklem kırıklarıdır**. Bu bir geometrik kusurdur ve χ eğrilerinin kalibrasyonunda yoktur (χ, düz ve sürekli çubuk için yay + artık gerilme kapsar). (a) bu kırığı fiziksel konumuyla doğrudan modele alır. (b)'de ise kırık yalnızca "ek moment" olarak yapay şekilde eklenebilir.
3. Kademeli (değişken kesitli) elemanda χ için tek bir A, I ve λ̄ tanımı belirsizdir. (a)'da her kesit kendi N + M değeriyle kontrol edilir.
4. Mevcut kod (`kusurlu_gerilme`) zaten (a) yapısındadır. Değişiklik katsayı ve kusur tabanı düzeltmesiyle sınırlı kalır, bu da hızlı uygulanabilir demektir.

#### 13.1.1 Kusurlar
| Kusur | Değer | Kaynak |
|---|---|---|
| Eleman yayı (bow) e0 | **e0 = L/200** (soğuk şekillendirilmiş boru, eğri c, elastik analiz). L: eleman mafsal–mafsal boyu, en büyük H'de. | EN 1993-1-1 §5.3.2(3)b, Tablo 5.1 (eğri c, elastik: e0/L = 1/200) |
| Teleskop eklem kırığı | n kademeli elemanda **n − 1 eklem**. Eklem j'de kırık açısı **θ_j = δ_max,j / L_ov,j**. δ_max tolerans dahil en büyük çap boşluğudur (13.8). L_ov,j o eklemin en büyük H'deki (en kısa) bindirme boyudur. Bütün kırıklar **aynı yöne** bakar (en kötü durum). Kırıklı çizginin kirişe göre en büyük sapması: **e_k = max_x |w(x)|**. w, uçları sabit ve eklemlerde θ_j kadar kırılan çokgen çizgidir. Gerçek eklem konumlarıyla hesaplanır. Kontrol değerleri (H1750): e_k / (θ·L) = 0,248 (n = 2), 0,357 (n = 3), 0,515 (n = 4). | Denetim B2. Geometri, TAHMİN değil. |
| Toplam eleman kusuru | **e_tot = e0 + e_k**. Aynı yönde, en büyük sapma noktasında toplanır. Kırık ile yay ayrı fiziksel nedenlerdir, çift sayım değildir. | Muhafazakâr toplama, Baş Mühendis kararı |
| Global yatıklık (sway) | φ = φ0·αh·αm. φ0 = 1/200, αh = 2/√h (2/3 ≤ αh ≤ 1, h metre), αm = √(0,5·(1 + 1/m)), m = düzlemde dikme sayısı (2). H1750 için φ ≈ 1/231. Dikme tepelerine **H_φ = φ·N_dikme** eşdeğer yatay kuvvet olarak uygulanır. Yalnız düşey LC'lerde (LC1, LC2, LC6, LC6D, LC7c) uygulanır. Yatay ivmeli LC'lerde H_Ed ≥ 0,15·V_Ed olduğu için ihmal edilir. | EN 1993-1-1 §5.3.2(3)a, denk. 5.5 ve §5.3.2(4) (doğrulanmalı) |

#### 13.1.2 Ncr (büyütme için)
- X, bacak ve kollar (uçları pimli): **Ncr,el = kademeli elemanın tek başına, iki ucu mafsallı özdeğer analizi**. Her kademe kendi kesitiyle, bindirme bölgesi iki borunun EI toplamıyla modellenir. Mevcut "en ince kesit bütün boyda" kabulü kaldırılır (aşırı muhafazakâr: V2 X için 7,5 kN, özdeğerle ≈ 12,7 kN).
- Dikmeler (yatıklık modu): **Ncr,el = λ_cr,sis · N_Ed,el**. λ_cr,sis, ilgili LC'nin sistem özdeğeridir (en düşük mod).
- Her durumda ayrıca **λ_cr,sis ≥ 3,0** sağlanmalıdır (13.2'nin gerekli ama yeterli olmayan koşulu).

#### 13.1.3 Kesit kontrolü
Her basınç elemanında, en kritik kesitte (net kesit, perfore):

σ(α) = α·N/A_net + [α·M_I + α·N·e_tot] / (1 − α·N/Ncr,el) / W_net,el ≤ fy

Burada M_I çerçeveden gelen 1. mertebe momenttir (Cm = 1 alınır, muhafazakâr). A_net ve W_net, 13.0-G4'teki t ile ve gerçek delik çapıyla (Ø10,5 / Ø14,5) hesaplanır. Sınıf 4 ise A_eff ve W_eff kullanılır (G5).

#### 13.1.4 α'nın kapalı formu
a = N/A_net, m = (M_I + N·e_tot)/W_net, r = N/Ncr,el ile:

**α = [(a + m + fy·r) − √((a + m + fy·r)² − 4·a·r·fy)] / (2·a·r)** (küçük kök)

Kural: α < 1/r = λ_cr olmalıdır. Kod bunu ayrıca kontrol eder. Çekme elemanlarında α = fy/σ (doğrusal) geçerlidir.

#### 13.1.5 Duyarlılık: (b) χ yöntemi (her koşuda raporlanır, onay kapısı değildir)
- λ̄ = √(A_net·fy / Ncr,el), Φ = 0,5·[1 + α_imp·(λ̄ − 0,2) + λ̄²], χ = 1 / (Φ + √(Φ² − λ̄²)) ≤ 1. EN 1993-1-1 §6.3.1.2, denk. 6.49; Tablo 6.1: eğri c için α_imp = 0,49.
- A olarak A_net alınır. EN 1993-1-1 §6.3.1.1(4), yalnızca uçlardaki bağlantı deliklerinin ihmaline izin verir (doğrulanmalı). Boy boyu perforasyon bu kapsamda değildir.
- Teleskop kırığı ek moment olarak eklenir: N_Ed/(χ·A_net·fy) + [(M_I + N_Ed·e_k) / (1 − N_Ed/Ncr,el)] / (W_net·fy) ≤ 1/S_b,χ. Buradan S_b,χ raporlanır.
- (a) ile (b) arasında %15'ten büyük fark çıkarsa Kalite Denetçi'ye not düşülür.

#### 13.1.6 Burkulma eğrisi seçimi
**Eğri c.** Malzeme, EN 10346 S350GD+Z bobinden soğuk şekillendirilmiş, boyuna kaynaklı kare borudur.
- EN 1993-1-1 Tablo 6.2: soğuk şekillendirilmiş boru kesitler için eğri c.
- EN 1993-1-3 Tablo 6.3 (§6.2.2, doğrulanmalı): kapalı (hollow) kesitler için f_yb kullanıldığında eğri b, f_ya (ortalama artırılmış akma) kullanıldığında eğri c verir (doğrulanmalı). Bu çalışmada soğuk şekillendirme artışı (f_ya) **kullanılmaz** (perforasyon ve delikler f_ya'nın koşulu olan tam etkin kesiti bozar). Bu nedenle 1-3'e göre eğri b de savunulabilir. Yine de **eğri c seçilir**. Gerekçe: EN 1993-1-1 Tablo 6.2 ile tutarlıdır, denetimle aynı tabandır, kademeli ve delikli elemanda ek muhafazakârlık sağlar. Fark (λ̄ ≈ 1,8'de χ_b ≈ 0,25 ve χ_c ≈ 0,23) %10'un altındadır (TAHMİN, el hesabı).
- Eşdeğer kusur da aynı eğriye göre alınır: Tablo 5.1, eğri c → L/200.

### 13.2 Burkulma emniyeti S_b ≥ 3,0'ın tanımı (Madde 2)

**Karar: S_b, kusurlu 2. mertebe göçme yük çarpanıdır. Her basınç elemanı için S_b = α (13.1.4 formülü, e_tot ile) ≥ 3,0. Ek olarak λ_cr,sis ≥ 3,0 (gerekli koşul). Kusursuz sistem özdeğeri λ_cr tek başına S_b SAYILMAZ.**

| Tanım | Ne ölçer | V2 X (H1750, mevcut kesit) | Hüküm |
|---|---|---|---|
| T-a: λ_cr,sis ≥ 3,0 (kusursuz, elastik) | Çatallanma. Kusur ve teleskop boşluğu yok. | 3,37 (geçer) | **Tek başına RED.** Kusura en duyarlı ürün özelliğini (boşluklu teleskop) görmez. λ̄ ≈ 1,8 olan narin elemanda gerçek göçme payı λ_cr'nin ≈ %70–76'sıdır (χ/χ_Euler, eğri c). |
| T-b: χ tabanlı, χ·N_Rk/N_Ed ≥ 3,0 | Kusurlu düz çubukta gerçek göçme | ≈ 2,3–2,6 (denetim; kırık hariç) | Duyarlılık olarak tutulur (13.1.5) |
| **T-c (seçilen): kusurlu 2. mertebe ilk akma, α ≥ 3,0** (e0 = L/200 + n−1 eklem kırığı, δ_max) | Kusurlu ve boşluklu teleskopta gerçek göçme | Henüz hesaplanmadı. Kırık düzeltmesi ve L/200 ile S = 2'de bile 1,30 çıkmış (denetim B5). **Mevcut X kesiti yetmez.** | **BİRİNCİL** |

Gerekçe:
1. CLAUDE.md burkulma için akmadan (2,0) **daha yüksek** bir katsayı (3,0) istiyor. Bunun mühendislik anlamı, ani ve sünek olmayan, kusura duyarlı göçmeye ek pay verilmesidir. λ_cr ≥ 3,0 tanımı, kusur ve boşluk sıfır kabul edildiği için bu niyeti karşılamaz. Bu üründe kusurun ana kaynağı boşluklu teleskoptur.
2. T-c, EN 1993-1-1'in eşdeğer kusur yaklaşımıyla χ yöntemine eşdeğerdir (Tablo 5.1'deki e0 değerleri χ eğrilerinden kalibre edilmiştir). Ayrıca teleskop kırığını fiziksel olarak içerir.
3. Basınç elemanlarında S_b ≥ 3,0, S_y ≥ 2,0'ı otomatik olarak sağlar. Çekme elemanları, pimler ve bağlantılar S_y ≥ 2,0 (f_u modlarında 13.0-G2) ile kontrol edilir.

Sonuç (öngörü, TAHMİN): V2, V3 ve V4'ün basınç çalışan X ve bacak kesitleri büyüyecek, ünite kütlesi artacak. Kütle ile güvenlik çatışmasında güvenlik önceliklidir (CLAUDE.md öncelik 1). **[SAMİ KARARI] K-13.2:** T-c'nin onaylanması. Sami T-a'yı seçerse kural şu olur: λ_cr,sis ≥ 3,0 **ve** T-c kontrolünde α ≥ 2,0. Analiz her iki değeri de her koşuda raporlar, böylece karar sonuç beklemeden verilebilir.

### 13.3 Dikme pim delik düzeni ve pim kontrolleri (Madde 3)

**Karar: Dikmede yalnız H kademe delikleri açılır, adım p1 = 125 mm (iç borular). Dış boruda kademe pimi yuvası 1 adet (çift duvar). 31,25 mm adım RED. 25 mm adım RED.**

| Seçenek | p1/d0 (d0 = 14,5) | EN 1993-1-8 Tablo 3.3, p1 ≥ 2,2·d0 = 31,9 mm | αb (iç delik) = p1/(3d0) − 1/4 | Tablo 3.9, a ≥ 18,7 mm (V2 H1750) | Poka-yoke | Hüküm |
|---|---|---|---|---|---|---|
| 25 mm (mevcut) | 1,72 | **sağlamıyor** | 0,32 | köprü 10,5: sağlamıyor | Yanlış deliğe takılabilir | RED (denetim B1) |
| 31,25 mm (üretilebilirlik önerisi) | 2,16 | **sağlamıyor** (31,25 < 31,9) | 0,47 | köprü 16,8: sağlamıyor (a, delik kenarından ölçülür: 16,8 < 18,7) | 4 delikten 3'ü yanlış | **RED** |
| 62,5 mm | 4,31 | sağlar | 1,0 | 48 sağlar | 2 delikten 1'i yanlış | Yedek (yalnız 3 kademeli dikmede, kinematik gerektirirse) |
| **125 mm (seçilen)** | 8,6 | sağlar | 1,0 | 110,5 sağlar | Her delik bir kademedir | **SEÇİLDİ** |

Gerekçe: Tek seçenek, Tablo 3.3 ve 3.9 şartlarını pay ile sağlar. Kontrol formüllerini (αb = 1) en basit hale getirir. Yanlış ara deliğe takmayı geometrik olarak imkânsız kılar (poka-yoke). Delik sayısını azaltır (zımba maliyeti düşer). Kütle farkı, modelin nominal Ø10,5 delik kabulüne göre +0,67 kg/ünite; gerçek Ø14,5 deliğe göre net etkisi ≈ 0 (devrilme-duyarlilik Ek, TAHMİN). CLAUDE.md "perfore kare boru" ifadesi dikmede "kademe delikli" olarak yorumlanır. X, kol ve bacak gibi Ø10 gruplarında sürekli perforasyon (25 mm adım, p1/d0 = 2,38 ≥ 2,2) korunabilir, ama aşağıdaki kontrollerden geçmek şartıyla (αb = 0,54).

**Uç mesafesi (yeni şart):** Her teleskop borusunun ucu ile o uca en yakın pim deliği merkezi arasında **e1 ≥ max(3·d0; a_gerekli + d0/2)**. Dikmede (d0 = 14,5) bu **e1 ≥ 45 mm** demektir. İç borunun alt ucu ve dış borunun üst ucu için geçerlidir. Ø10 gruplarında e1 ≥ 32 mm. Yan mesafe: delik kare borunun yüz ortasındadır, e2 = b/2.

**pim_kontrol'e eklenecek kontroller** (duvar başına, F_w = eleman kuvveti / 2, pim çift kesmeli; t: G4'e göre; tüm kuvvetler LC değeri, S yük çarpanı):
| No | Kontrol | Formül (karakteristik) | Şart | Kaynak |
|---|---|---|---|---|
| P1 | Pim kesmesi | F_v,Rk = 0,6·A_pim·f_up / 1,25 (C45: f_up ≥ 600, TAHMİN). Mevcut 2·A·fy_p/√3 kalır, ikisinden küçük olan alınır. | F_v,Rk / F_kesme ≥ 2,0 | EN 1993-1-8 Tablo 3.10 |
| P2 | Duvar ezilmesi, pim tipi | F_b,Rk = 1,5·t·d·fy (mevcut). **Yalnız P5 sağlanırsa geçerlidir.** | ≥ 2,0 | Tablo 3.10 |
| P3 | Duvar ezilmesi, delik dizisi (cıvata tipi) | F_b,Rk = k1·αb·fu·d·t / 1,25. αb = min(e1/(3d0); p1/(3d0) − 1/4; f_up/fu; 1,0). k1 = min(2,8·e2/d0 − 1,7; 2,5). | ≥ 2,0 | Tablo 3.4 |
| P4 | Uç ve köprü yırtılması | F_to,Rk = 2·t·(min(e1; p1) − d0/2)·fy/√3 | ≥ 2,0 | §3.10.2 blok yırtılma, kesme düzlemleri (doğrulanmalı) |
| P5 | Pim plakası geometrisi | a ≥ S·F_w/(2·t·fy) + 2·d0/3 ve c ≥ S·F_w/(2·t·fy) + d0/3. a: delik kenarından yük yönündeki uca (ya da komşu deliğe) mesafe. c: delik kenarından yan kenara mesafe, c = (b − d0)/2 − t. S = 2,0. | Geometrik, evet/hayır | Tablo 3.9, tip A |
| P6 | Pim eğilmesi | M_Rk = 1,5·W_el,p·f_yp. Teleskopta 4 duvar dizilimi: M_Ed = (F/2)·((t_dış + t_iç)/2 + g), g = δ_max/2. Tablo 3.10'daki çatal formülü (F/8)(b + 4c + 2a) bu geometriye uymaz. Eşdeğer kol TAHMİN, CalculiX ile doğrulanacak (A15). | ≥ 2,0 | Tablo 3.10 |
| P7 | Kesme + eğilme | (M_Ed·S / M_Rk)² + (F_v·S / F_v,Rk)² ≤ 1 | — | Tablo 3.10 |
| P8 | Sökülebilir pim, servis ezilmesi | F_b,Ed,ser ≤ 0,6·t·d·fy / γM6,ser (γM6,ser = 1,0) | Servis yükünde, S uygulanmaz | Tablo 3.10, §3.13.2(2) (doğrulanmalı) |
| P9 | Sökülebilir pim, servis eğilmesi | M_Ed,ser ≤ 0,8·W_el,p·f_yp | Servis yükünde | Tablo 3.10 |
| P10 | Sökülebilir pim, temas gerilmesi | σ_h,Ed = 0,591·√(E·F_ser·(d0 − d) / (d²·t)) ≤ 2,5·fy / γM6,ser | Servis yükünde | §3.13.2, denk. 3.14 (doğrulanmalı) |

- **Servis yükü tanımı (P8–P10):** Karakteristik zarf (LC1, LC6, LC4 0,5 g), katsayısız. Gerekçe: §3.13 sökülebilir pim şartı aşınma ve sökülebilirlik içindir. Pim sık takılıp çıkarılır ve normal kullanım yükü altında aşınır. LC3 (0,8 g), LC2 (φ = 2) ve LC6H nadir tepe değerleridir, ULS'de kalır. Denetim B8'deki "LC6H'de aşılıyor" bulgusu bu tanıma göre yeniden değerlendirilir. LC6 statik dikme kuvveti ≈ 3,1 kN, duvar başına ≈ 1,6 kN < 5,9 kN (TAHMİN, el hesabı).
- Ezilme kontrolü hem iç hem dış boru duvarında yapılır (iki farklı t).
- Kritik eleman raporunda pim için grup adı ayrıca yazılır (denetim B10).

### 13.4 Pim çeşidi ve poka-yoke (Madde 4)

**Karar: S6 = Ø10 + Ø14 (2 çeşit). Dikme kademe pimi Ø14. X, kol, bacak ve uç pimleri Ø10. X teleskobu bir kademe büyür (bacakla aynı boru seti). S8 (3 çeşit) RED.**

| Ölçüt | S6: Ø10 + Ø14 | S8: Ø8 + Ø10 + Ø14 | S7: tümü Ø12 (yalnız S550 ile) |
|---|---|---|---|
| 1. Güvenlik | + X payı artar (2,07 → ≥ 2,28, el hesabı). 13.2'deki sıkı tanımda bu pay zaten gerekli. | − X payı artmaz, X zaten kritik | + (pim olarak); S550 sünekliği ve sınıf 4 riski (T1) |
| Poka-yoke | 0 (Ø10, Ø14,5 deliğe girer; aşağıdaki önlemlerle çözülür) | − (Ø8 her deliğe girer, en kötüsü) | + (tek çap, risk yok) |
| 3. Hafiflik | − (+0,45 / +0,55 kg) | + (−0,24 kg) | + (−2,1 kg, S550 taraması geçersiz, T1) |
| 5. Basitlik | + (2 çeşit; boru çeşidi −1) | − (3 çeşit) | + (1 çeşit) |
| 6. Üretilebilirlik | + (stok kalite S350GD) | + | − (S550GD hassas boruda stokta yok) |
| Hüküm | **SEÇİLDİ** | RED | S550 kararına bağlı, ayrı varyant ([SAMİ KARARI], malzeme) |

**Poka-yoke önlemleri (zorunlu, birlikte uygulanır):**
1. **Tutsak pim (birincil önlem):** Ø14 dikme pimi, dış borunun kademe yuvasına kaynaklı ya da perçinli bir kılavuz burçta durur. Yaylı geri çekmelidir. Bir durdurma pimi pimin burçtan tamamen çıkmasını önler. Geri çekilmiş konumda pimin ucu dış borunun yakın duvarında kalır. **Böylece dikme deliği hiçbir zaman boş kalmaz ve Ø10 pim takılamaz.** Takılı konumda pim dört duvardan geçer, çift kesme korunur. Ø10 pimler de kendi eleman ucundaki kulakta aynı şekilde tutsak olur. Bu önlem "kayıp pim" riskini de kaldırır (Bölüm 9.3). Ek kütle ≈ 0,1 kg/yuva (TAHMİN). Bilyalı hızlı pim kullanılmaz (−25 °C buzlanma, üretilebilirlik). −25 °C'de yay testi gerekir.
2. **Boy kodlaması (ikincil):** Ø10 pimin boyu, Ø14 yuvasının boyundan (dikme b + burç) kısadır. Ø10 pim dikmeye takılsa bile kilit halkası ya da klips takılamaz ve yanlış takma açıkça görünür.
3. Renk ve halka: Ø14 pimin halkası farklı renkte ve büyüktür (iç çap ≥ 30 mm, Bölüm 9.2). Renk tek başına önlem sayılmaz (denetim B9).

### 13.5 Yük ağırlık merkezi h_G (Madde 5)

**Karar: Korunuyor ve kodda uygulanacak. h_G(H) = max(500; (2940 − 144 − H − 144)/2) mm. H_iç = 2940 (mega treyler, en kötü durum). Forklift payı s = 0 alınır (muhafazakâr, Bölüm 7'deki s = 50 yalnız etiket için).**

| H | 1000 | 1125 | 1250 | 1375 | 1500 | 1625 | 1750 |
|---|---|---|---|---|---|---|---|
| h_G (mm) | 826 | 764 | 701 | 639 | 576 | 514 | 500 |

Gerekçe: Bölüm 5.3'teki şart. Denetim Y3: sabit 500 mm, düşük H kademelerinde muhafazakâr değil (V2 H1000 SF_y 2,80 → 2,47, ayak kalkması 5,63 → 6,90 kN). Uygulama: `analiz/yukler.py` içinde `hG(H)` fonksiyonu yazılır ve `yuk_durumu`'na parametre olarak geçirilir. Yük tablosu, devrilme tablosu, kanca kuvveti (6.3) ve AK1 tasarım çekmesi (6A.1) bu değerle yeniden hesaplanır.

### 13.6 Yük durumları: bu turun kapsamı ve taşıma koşulu (Madde 6)

**Taşıma koşulu, geçici varsayım [SAMİ KARARI] K-13.6:** Taşımada istif **form kilitli** (araç duvarına ya da komşu yüke dayalı, EN 12195-1 form kilidi) ya da **araca doğrudan bağlı** olur (döngü ya da çapraz bağlama, kayış araç bağlama noktasına gider). **Üstten bastırmalı bağlama (top-over tie-down), istifin devrilme güvenliği için yöntem olarak YASAKTIR.** Etikete yazılır: "Üstten bastırmalı bağlama yapmayın. İstif bir bütün olarak forkliftle taşınmaz."

Gerekçe: İstif yanal 0,12–0,17 g'da devriliyor (devrilme-duyarlilik §1). Top-over ile önlemek için gereken düşey kuvvet 16–47 kN. Bu, LC2'deki φ = 2 düşey yükten (14,7 kN) büyüktür ve aparatın tasarım yükünü 2–3 katına çıkarır. Bu nedenle kompaktlık ve hafiflik hedefiyle uyumsuzdur. Form kilidi ve doğrudan bağlama yatay kuvvetleri doğrudan alır. Aparat bunları LC3–LC5 ile zaten taşıyor.

| LC | Bu tur? | Tanım (v1.2) | Kabul ölçütü |
|---|---|---|---|
| **LC2u** | **EVET** | Net düşey 0 g (c_z = 1 − 1) ve aynı anda yanal 0,5 g, sürtünme yok. Yatay kuvvet yalnız köşe başlıklarından (6.3.1) dikme tepelerine verilir. Kalkma, tepe kancalarına (TK1) verilir: kanca kuvveti = 6.3'teki el hesabının h_G(H) ile yeniden yapılmış hali. | Çerçevede S_y ≥ 2,0. Kanca ve başlık kuvvetleri raporlanır (CAD girdisi). Pim kilidi yük altında açılmaz (P8 servis zarfına dahil değil). |
| **LC7b** | **EVET** | Boş ve tam kurulu ünite (ankrajsız ve ankrajlı iki koşu). Üst kol ortasına 1,0 kN düşey ve dikme tepesine 0,3 kN yatay (yaslanma, TAHMİN). Yarım kurulu ara konumlar CAD gelince eklenir (A14). | Ankrajsız durumda devrilme yok (rijit cisim). S_y ≥ 2,0. |
| **LC8** | **EVET (parametrik)** | LC1 + üst palet köşelerinden ΣF_T düşey. ΣF_T bisection ile, tüm SF şartları sağlanacak şekilde en büyük değer olarak bulunur (ΣF_T,izin). Ayrıca bilgi için ΣF_T = 20 kN (4 × 500 daN) koşulur. | Sonuç etikete "üstten bağlama yasak; zorunluysa ΣF_T ≤ X kN" olarak yazılır. LC8, "yasak olan ama yapılabilecek kötüye kullanım" kontrolüdür. |
| LC7c | HAYIR | LC6D zarfında kalıyor (denetim Y5: 1,35 > 1,15). | — |
| LC7a | mevcut | Değişiklik yok | — |
| Düşey dinamik + yatay birlikte | HAYIR | EN 12195-1 bu iki etkiyi birleştirmez. Kalite Denetçi'ye açık soru olarak kalır. | — |

### 13.7 Etiket (izinli yük) tablosu ve malzeme (Madde 7)

**Karar:**
1. **m_etiket(H) = min(750; ⌊m*(H)/25⌋·25) kg.** m*(H), her H kademesinde kütle üzerinde **bisection** ile bulunur: tüm LC'ler gerçek kütleyle yeniden çözülür ve S_y ≥ 2,0, S_b ≥ 3,0 (13.2), P1–P7 ≥ 2,0, P8–P10 (servis) şartlarının hepsinin sağlandığı en büyük m alınır. Tolerans 5 kg. Doğrusal ölçekleme yasaktır (denetim B3). `yuk_durumu`'nun `m` varsayılanının import anında bağlanmasına dikkat edilir: m açıkça geçirilir. Ayak ankrajı doğrulanmadan (B4) etiket "geçici" damgalıdır.
2. **Malzeme: S350GD+Z275 (alternatif +ZM310), EN 10346 bobin, boyut toleransı EN 10305-5, iç kaynak dikişi kazınmış kare boru.** Hesap değerleri: f_yb = 350, f_u = 420 MPa (EN 1993-1-3 Tablo 3.1a, doğrulanmalı), E = 210 GPa.
3. **Galvaniz: Sendzimir (önceden galvanizli bobin). Parça sıcak daldırma galvanizi (EN ISO 1461) teleskop borularda yasaktır.** Kesme ve kaynak yerleri çinkoca zengin boyayla rötuşlanır. Gerekçe: Sıcak daldırma t = 2,0 dikme çiftinde −0,1 ile −0,4 mm girişim yaratır (teleskop sıkışır), delikleri ≈ 0,2 mm daraltır ve damla bırakır. Maliyeti de 8–20 €/ünite yüksektir (üretilebilirlik §1.3). Bölüm 3.4'teki M1 önerisi kesinleşir. Kaynaklı ayak ve L kılıf bölgeleri için −25 °C tokluk sorusu (M2/M3) açık kalır.
4. **S550GD senaryoları geçersizdir ve yeniden hesaplanır.** Sınıf sınırı 42ε ile alınır (G5; S550 için 27,5, yani 45×1,25 ve 40×1,25 sınıf 4 → etkin kesit). Gergi SF'si `P.FY_BORU` ile hesaplanır (denetim C2). Ezilmiş uç detayı S550'de uygulanmaz. Skor tablosundaki 18,7 / 18,3 kg değerleri "geçersiz, yeniden hesaplanacak" diye işaretlenir.

### 13.8 Teleskop boşluğu (Madde 8)

**Karar: Kusur (eklem kırığı, 13.1.1) ve pim eğilmesi (P6) hesaplarında tolerans dahil EN BÜYÜK boşluk kullanılır. Rijitlik ve özdeğer modelinde nominal geometri kullanılır.**

δ_max = (b_dış − b_iç) + 2·Δb − 2·0,9·t_dış

Burada b_dış − b_iç nominal ölçü farkıdır (5 mm adım), Δb = 0,25 mm dış ölçü toleransı (EN 10305-5, TAHMİN, ölçü bazında doğrulanmalı) ve 0,9·t_dış et kalınlığı alt sınırıdır (−%10, TAHMİN). 5 mm adımda bu δ_max = 5,5 − 1,8·t_dış olur: t = 1,25 → 3,25 mm (nominal 2,5); t = 1,5 → 2,8 mm (nominal 2,0); t = 2,0 → 1,9 mm (nominal 1,0).

Gerekçe: Kırık açısı θ = δ/L_ov doğrudan boşlukla orantılıdır ve X kusurla kritik hale gelen elemandır. Nominal boşluk, toleransın üst sınırında üretilen bir partide emniyeti %30–90 oranında abartır. Güvenlik şartı her üretilen parça için geçerli olmalıdır. Kaplama payı Sendzimir'de ihmal edilebilir. Aşınma payı bu turda eklenmez (TAHMİN: yorulma ve aşınma testi sonrası değerlendirilir). Alt sınır (sıkışma) riski ayrıca vardır: t = 2,0 çiftinde en kötü durumda +0,1 mm kalıyor (üretilebilirlik §3.2). Bu bir montaj sorunudur, emniyet hesabına girmez, ama özel tolerans siparişi (±0,15) gerektirir.

### 13.9 Analiz ajanına iş listesi (bu tur, öncelik sırasıyla)
1. G4 (t − 0,04), G5 (42ε) ve 13.8 (δ_max) parametrelerini `cad/parametreler.py` ya da `analiz/` içine ekle.
2. `kusurlu_gerilme`: e_tot = L/200 + e_k (gerçek eklem konumları), Ncr,el (13.1.2), α kapalı formu (13.1.4). Çıktılar: S_y, S_b (T-c), λ_cr,sis, S_b,χ (duyarlılık).
3. `pim_kontrol`: P1–P10. Dikme delik adımı 125 mm, e1 ≥ 45 mm.
4. `yukler.py`: hG(H) (13.5), sway kuvveti H_φ, LC2u, LC7b ve LC8 (parametrik).
5. S6 varyantlarını (X bir kademe büyük, pim Ø10/Ø14) V2, V3 ve V4 için yeniden tara. Kesit, T-c ile S_b ≥ 3,0 sağlanana kadar büyütülür.
6. Etiket tablosu bisection ile (13.7). `onay` = tüm SF şartları ∧ katlanma uyumu ∧ (ankraj doğrulandı ∨ kalkma yok).
7. A15 (yeni): Dikme pim bölgesinin CalculiX modeli (4 duvar, boşluklu temas): P4, P5 ve P6'nın doğrulanması.

## 14. § v1.3 — Form kilitli taşıma, son sıra, kullanım koşulu ve kurulum/forklift hatası yük durumları (2026-11-30)

Girdi: Sami kararları 2026-11-29 (`docs/kararlar.md` son satırlar, `docs/pazar-gereksinimleri.md`). Bu bölüm Bölüm 5.4 ve 13.6 ile çelişirse **Bölüm 14 geçerlidir**. Yöntem (Bölüm 13) aynen kalır. Durum: ONAYSIZ, yapisal-analiz ve kalite-test denetimi bekliyor; bu gece ikisi de çalışmadı.

### 14.1 Taşıma: form kilidi ve aparatın payı
Form kilidi (blocking), EN 12195-1'in tanıdığı yük emniyeti yöntemidir: yatay atalet kuvveti temas yoluyla komşu yüke ve araç ön/yan duvarına aktarılır (KAYNAK: HSA / AB En İyi Uygulama Kılavuzu 2014, kaynak 1; ilkesel). Boşluklar küçük tutulmalıdır; kılavuzdaki sayısal boşluk sınırı (yatay yönde toplam boşluk ≈ 15 cm civarı) bu çalışmada yeniden okunamadı → **DOĞRULANMADI**. Araç duvar dayanımı EN 12642 (L/XL) sınıfına bağlıdır, **DOĞRULANMADI**.

İstifte iki temas seviyesi vardır: alt palet (alt komşulara) ve üst palet (üst komşulara / duvara). Üst paletin atalet kuvveti üst temas yolundan gider; aparattan geçen kısım yalnız **seviyeler arası fark** kadardır (yükseklik eşleşmemesi, temas yükseklik farkı, rijitlik farkı, boşluk kapanması sırasında). Bu payın değeri literatürde bulunmadı → TAHMİN ile tanımlanır, testle doğrulanır.

| LC | Tanım | Düşey | Yatay (üst yük, z_G'de) | Eksantrik | Kabul |
|---|---|---|---|---|---|
| **LC-F1** (yeni, ana) | Form kilitli taşıma, aparatın payı | 1,0 g | **a_F = 0,25 g** (TAHMİN; 0,8 g'ın ≈ %30'u), x ve y ayrı ayrı, + ve − | e_x = ±200, e_y = ±133 (LC6 gibi) + sway H_φ | S_y ≥ 2,0, S_b ≥ 3,0, P1–P10 |
| LC-F1s | Duyarlılık | 1,0 g | a_F = 0,40 g | aynı | Raporlanır, kapı değil |
| **LC-F2** | Boşluk kapanması (temas öncesi kayma) | 1,0 g | Aparat, üst palet ile komşusu arasındaki ≤ 13 mm boşluk (2480 − 3×800 = 80 mm / 6 yüz, Zeynep 2026-11-30) kapanana kadar yükü tek başına taşır: tepe ötelemesi 13 mm'ye ulaşana kadarki yatay kuvvet, en çok 0,8 g | — | S_y ≥ 2,0. Not: v1.2 rijitliğiyle 0,8 g'da tepe ötelemesi 13 mm'yi aşıyorsa LC-F2 ≡ eski LC6H olur (TAHMİN, yapisal-analiz koşacak) |
| LC2, LC2u, LC6, LC6D | Değişmez | — | — | — | Bölüm 5.4, 13.6 |
| LC3, LC4, LC5, LC6H | **Kaldırıldı** (aparat 0,8 / 0,5 g'ı serbest kule olarak taşımaz) | | | | Sami kararı 2026-11-29; LC-F1 ve LC-F2 yerini alır |
| LC8 | Üstten bağlama yasak (13.6), parametrik kontrol kalır | | | | |

**Streç film yapısal kabul edilmez** (hesapta katkısı 0). Gerekçe: sarım sayısı, gerilme ve film tipi operatöre bağlıdır, sıcaklık ve sürünmeyle gevşer. Katkısı ancak yük birimi testiyle (ör. EUMOS 40509 eğik düzlem / ivme testi; DOĞRULANMADI) belgelenirse ileride değerlendirilebilir.

Beklenen etki (TAHMİN): v1.2'de dikmeyi belirleyen LC6H kalkınca belirleyici durum LC6D, LC-F2 ya da LC-K olur; ünite kütlesi −%20…−35 (V2 ≈ 23–27 kg). 12 kg hedefine çelikte bu yolla ulaşılması beklenmez (TAHMİN). LC-F2 sonucu kritik: aparat yumuşaksa kazanç azalır.

### 14.2 Son sıra (kapı tarafı)
- Son sıra, dorsenin taban–tavan sıkıştırmalı **destek direkleriyle** (yük kilit direği) desteklenir (Sami). Aparat son sırada tek başına 0,8 g / 0,5 g taşımak üzere boyutlandırılmaz.
- **LC-F3 (direk teması):** Direk üst palete ya da yüküne dayanmalıdır. Direk yanlışlıkla bir dikmeye dayanırsa: dikmede herhangi bir yükseklikte tek yatay kuvvet **F_D = 0,5·m_üst·g / 2 = 1,84 kN** (geri 0,5 g, iki direk, TAHMİN). Kabul: S_y ≥ 2,0, pim kilidi açılmaz.
- Direk kapasitesi üretici verisine bağlıdır, DOĞRULANMADI; aparatın işi değildir, kullanım koşuluna yazılır.

### 14.3 Kullanım koşulu (kısmi form kilidi, Sami seçeneği (a))
Aparat "üst kat komşusuz" durumu için boyutlandırılmaz. Bunun yerine aşağıdaki kurallar kullanım koşuludur (kılavuz + etiket):
1. Dorsede **en az 6** taban–tavan destek direği bulunur; son sıra direkle kapatılır.
2. Çift katlı istif, **kendisinden yüksek ya da eşit** bir paletin / istifin yanına konur; üst palet her yatay yönde komşuya ya da duvara temas eder.
3. Tek tip üründe palet yükseklikleri **eşleştirilir** (komşu üst yüzler arasında ≤ 100 mm fark, TAHMİN).
4. Üst palet ile komşusu arasındaki boşluk yatay yönde toplam ≤ 80 mm (dorse genişliği 2480 − 2400; TAHMİN, EN 12195-1 kılavuz sınırı DOĞRULANMADI).
5. Üstten bastırmalı bağlama yapılmaz (13.6).
6. Etiketteki yükseklik–yük tablosu aşılmaz; H kademesi dorseye girmeden ayarlanır.
7. Aparatın dış yüzünden çıkıntı (pim halkası, başlık pahı) ≤ 8 mm (komşuya kalan boşluk ≈ 13 mm/yüz; Zeynep 2026-11-30). Bu bir tasarım şartıdır (Emre).
8. (v1.4, §15.4) **Alt paletin yükü, iki kısa uçta palet ucundan ≥ 120 mm geride durur** (X çaprazının iki kol düzlemi). Etikete madde 7 olarak eklenir.

**Etiket metni (taslak, TR; NL/EN/DE çevirisi sonra):**
> SMARTDECK — yalnız FORM KİLİTLİ dorse yüklemesi için.
> 1. Dorsede en az 6 destek direği. Son sırayı direkle kapatın.
> 2. Çift katlı istifi yalnız EŞİT YA DA DAHA YÜKSEK bir paletin yanına koyun. Üst palet her yönde komşuya ya da duvara değmeli.
> 3. Palet yüksekliklerini eşleştirin.
> 4. Üstten bastırarak bağlamayın. Streç film emniyet sağlamaz.
> 5. Yükseklik kademesi ve izinli yük: tabloya bakın. Aşmayın.
> 6. Önce iki pençeyi kilitleyin, sonra dikmeleri açın. İkinci paleti düz ve ortalı indirin; bırakmayın, itmeyin.

### 14.4 Kurulum ve forklift kullanıcı hatası yük durumları (LC-K)
Kurulum anında komşu palet yoktur, form kilidi yardım etmez (Sami). Değerler, aksi yazılmadıkça TAHMİN; kaynak olarak raf standardı EN 15512 / EN 15635'in raf dikmesi kaza darbesi değerleri (aşağı koridor 2,5 kN, çapraz koridor 1,25 kN, döşemeden ≤ 0,4 m) yakın emsal olarak alındı — **DOĞRULANMADI** (metin okunmadı). Forklift hata girdileri: Zeynep Çelik 2026-11-30 (K1–K7, `docs/kurulum-senaryosu.md` §4, hepsi TAHMİN); aşağıdaki tablo bunlarla birleştirildi (Kerem KARAR 01:20).

| LC | Hata | Tanım (statik eşdeğer) | Konum | Sınıf | Kabul |
|---|---|---|---|---|---|
| **LC-K1a** | Çatalla çarpma (alt) | **2,5 kN** yatay, her yönde (LC7a 2 kN'un yerine; Zeynep K7 2 kN önerdi, raf emsali daha büyük olduğu için 2,5 kN KARAR) | Herhangi bir dikme, z ≤ 400 | Olası (normal) | Boş ve yüklü ünitede S_y ≥ 2,0; devrilme yok (pençeli); pimler sökülebilir |
| LC-K1b | Çatalla itme (üst) | **1,0 kN** yatay | Yatay kol ya da dikme tepesi, z = H | Olası | S_y ≥ 2,0 |
| LC-K1c | Sert çarpma (kaza) | Forklift 4–5 t, 0,3 m/s: E = ½·m·v² ≈ 180–225 J (Zeynep K7); boyutlandırılamaz, enerji aparat + ahşap tarafından yutulur | z ≤ 400 | Kaza | Göçme yok, üst palet düşmez; kalıcı şekil değiştirme kabul, ünite servis dışı + etiket "darbe sonrası kontrol" |
| **LC-K2** | Eksantrik / eğik bırakma | Üst palet önce bir uzun kenara oturur: yükün **%100'ü tek yatay kolda**, darbe katsayısı 1,5 (LC7c) → 750·9,81·1,5 = **11,0 kN** tek kol boyunca yayılı; aynı anda **0,1 g** yatay sürtünme | Bir uzun kenar | Olası | S_y ≥ 2,0; S_b ≥ 3,0 |
| LC-K2c | Eğik bırakma (direk öne 3°) | İlk temas tek kısa uçta: **bir ünite W'nin tamamını** taşır × 1,5 = 11,0 kN (iki dikme tepesi) + yatay W·sin 3° = 0,39 kN; yanal eğiklik ±1,5° (Zeynep K5) | Bir ünite | Olası | S_y ≥ 2,0; S_b ≥ 3,0 |
| LC-K2b | Köşeye bırakma | Yükün %60'ı tek dikme tepesinde (TAHMİN), × 1,5 → 6,6 kN | Bir köşe | Olası | S_y ≥ 2,0, S_b ≥ 3,0 |
| **LC-K3a** | Durmadan oturtma | İniş hızı 0,45–0,55 m/s (karşı ağırlıklı forklift, TAHMİN) → h_eş = v²/2g = **15 mm**, E = 750·9,81·0,015 = 110 J. φ_K = 1 + √(1 + 2·h/δ_st); δ_st (aparat + iki palet ahşabı) = 5 mm TAHMİN → φ_K = 3,6 | Merkezde ve LC6 eksantrikliğinde | Olası | S_y ≥ 2,0 (φ_K ile), S_b ≥ 3,0. δ_st yapisal-analiz hesaplar (yalnız çelik δ_st ile φ aşırı büyür) |
| **LC-K3b** | Tek kenar düşmesi | Eğik palet çatal ucundan kayar, bir kenar **h = 50 mm** düşer (duyarlılık 100 mm); kenar kütlesi ≈ m/2 → E ≈ 184 J (Zeynep K4) | Bir uzun ya da kısa kenar | Kaza | Göçme yok, üst palet düşmez, S ≥ 1,0 plastik; pimler sökülebilir |
| **LC-K4** | Merkezleme ve sürtme (zarf) | Palet köşe başlığına değerek iner ya da çatal yeterince indirilmeden çekilir: yatay **μ·W = 0,5·7,36 = 3,7 kN** (μ 0,3–0,5, TAHMİN; EN 12195-1 Ek B ile doğrulanmalı), **tek köşe başlığına**, x ya da y (Zeynep K1 2,2–3,7 kN; K2 ≤ 2,9 kN → zarf 3,7 kN) | z = H + 60 (başlık üstü) | Olası | S_y ≥ 2,0; başlık ve pimi kopmaz; devrilme yok (pençeli) |
| **LC-K5** | Kurulumda devrilme | Boş ünite, her ara konumda (pençe takılı / takılı değil), tepede **0,3 kN** yatay + üst kolda 1,0 kN düşey (LC7b) | En kötü ara konum | Olası | Pençesiz konumda M_stab/M_dev ≥ 1,5 (TAHMİN); v1.2'de ankrajsız 0,40–0,56 → sağlanmıyor. **Şart: pençe (AK1) kilitlenmeden dikme açılamaz** (mekanik sıra kilidi, poka-yoke). Pençeli konumda pençe çekme dayanımı ≥ 2 × kalkma |
| LC-T | (koşullu) İstifin forkliftle bütün taşınması | 0,3 g yatay (fren/viraj, TAHMİN), 1,0 g düşey | z_G | Yalnız Sami R akışını seçerse | Serbest istif 0,12–0,17 g'da devrilir (devrilme-duyarlilik §1) → **bu ivmede istif devrilir**; R akışı aparatla çözülmez, taşıma prosedürü gerekir. Bkz. Sami kararı |

**"Alt yapı bozulmaz" kriterleri (tüm "olası" LC-K için):**
1. Yatay kol ve bacak, alt palet yük yüzeyine değmez: deformasyonlu durumda kol alt yüzü ile H − 20 düzlemi arasında ≥ 10 mm (TAHMİN; Bölüm 7'deki 20 mm payın içinde).
2. Alt palet üst tahtasında taban plakası basıncı ≤ f_c,90,k / 2 = 1,25 MPa (C24, DOĞRULANMADI).
3. Pim kilitleri açılmaz, kalıcı ötelenme ≤ H/500 (TAHMİN).
4. Pençe ve çivi bölgesinde kalkma kuvveti pençe kapasitesinin ≤ 1/2'si (çivi çekme testi bekliyor, 6A.3).

**Sınıf tanımı (öneri, [SAMİ KARARI]):** "Olası" hatalar normal tasarım durumu sayılır (S_y ≥ 2,0, S_b ≥ 3,0, CLAUDE.md). "Kaza" durumları (LC-K1c, LC-K3) yalnız göçmeme ve düşmeme ile kontrol edilir (S ≥ 1,0 plastik). Gerekçe: CLAUDE.md'nin ≥ 2,0 / ≥ 3,0 şartı statik yük içindir; kaza darbesini bu katsayılarla almak kütleyi büyük ölçüde artırır (TAHMİN). Alternatif: LC-K3'ü de S_y ≥ 2,0 ile almak (en güvenli, en ağır).

### 14.5 Tasarım şartları (LC-K'dan çıkan, Emre ve Zeynep'e)
- T-14.1 ~~Pençe–dikme sıra kilidi: pençe kilitli değilken B dikmesi açık konuma pimlenemez (LC-K5).~~ **v1.4'te §15.2 ile değiştirildi.**
- T-14.2 Köşe başlığı: rijit yakalama **±15 mm** (x, y) ve dönme ±1,2° (dışa çıkıntı ≤ 10 mm bütçesiyle sınırlı; 13 mm/yüz komşu boşluğu); ağız (rim) 45°, R ≥ 3, palet ağız üstünde duramaz, kayarak oturur (tan 45° = 1 > μ 0,5) (Zeynep K6). Geniş yakalama (±50 mm) için yaylı katlanır kılavuz kanat alternatifi (+4 parça/ünite, TAHMİN) → [SAMİ KARARI].
- T-14.3 Dikme pimi (v1.4: **Ø16**, §15.1) ekseni x, halka kısa uç dış yüzünde, gömme/katlanır, çıkıntı ≤ 8 mm (Zeynep, KARAR Kerem 2026-11-30).
- T-14.5 Tepe kancası TK1 (Zeynep K3): forklift üst paleti kancalı haldeyken kaldırırsa kanca kuvveti forklift kapasitesine kadar çıkar → yük durumu değil, tasarım kuralı: (a) TK1 elle, forklift çekildikten sonra devreye alınır, sökümde önce açılır (etiket adımı); (b) TK1 dili yukarı çekmede **≈ 6 kN**'da (2 × v1.2 kanca kuvveti 3,09 kN, LC2u S_y ≥ 2,0'ı korur) sıyrılır/ayrılır, aparat ve alt palet çatalla kalkmaz. (b)'nin ≤ 1,5 kN seçeneği LC2u şartını sağlamadığı için RED.
- T-14.4 Dikme alt bölgesi (z ≤ 400) çarpma bölgesidir: kulak ve pim burcu dış yüzde değil, mümkünse iç yüzde (LC-K1a).

## 15. § v1.4 — Dikme 70/65 bazı, sıra kilidi, oturtma/düşürme testi, R-8 (2026-12-02)
Kaynak: `analiz/sonuclar/v13_ozet.md` (Deniz, v1.3), `docs/arayuzler.md` a1.6–a1.7, `docs/kararlar.md` 2026-12-01/02. Durum ONAYSIZ (yapisal-analiz + kalite-test).

### 15.1 Dikme bazı (v1.3 sonucunun şartnameye işlenmesi)
| Madde | v1.4 değeri | Not |
|---|---|---|
| Dış boru SD-DK-01 | □70×70×2,0, L 950, S350GD+Z275 | LC-F3 1,155, LC-K4 1,270 (H1750). §3.5 ve arayüzler §3 (□60/□55) rev A'dır |
| İç boru SD-DK-02 | □65×65×2,0, L 997 | Boşluk 0,5/taraf (I-01) |
| Dikme pimi SD-PM-01 | **Ø16 h11**, delik Ø16,5 (+0,2/0); konumlar 92 + k·125, yuva z 908 | P8 servis 0,998 → ≈ 1,14 (TAHMİN, Deniz doğrulaması bekliyor). §13.3 delik kuralları Ø16,5 ile: e1 ≥ 1,2·d0 = 19,8, p1 ≥ 2,2·d0 = 36,3 sağlanır |
| X alt kulağı / üst bağlantı | z 50 / tepe − 30 | a1.5 |
| Kulak bağlantısı | 3 mm manşon halkası (L 73×73×3, z 10–190) üzerinde; doğrudan 2 mm boru yüzüne kulak kaynağı YASAK | SD-BK-02 boru yüzü 0,94 / 1,33 → RED (a1.7 M-1…M-8) |
| X kol-2 | Krank YASAK (α 1,36); kaçıklık dikmeye bağlı kaçık kutu çatalla (SD-BK-05, SD-DK-03) | a1.7 K-1…K-3 |
| Kaynak | Boru (t 2) dikişleri a 1,5; t 3 manşon a 2 | I-04/05 |

### 15.2 T-14.1 Sıra kilidi — yeni tanım (bağlayıcı)
**"Ünitenin pençesi (SD-AY-00) alt palete kilitli değilken, iç boru H1000 konumundan kaldırılamaz: dikme pimi hiçbir kademe deliğine giremez."**
- Gerekçe: LC-K5 — pençesiz her ara konum devriliyor (M_stab/M_dev 0,03–0,64); pençe ancak B köşeye geldikten sonra kilitlenebildiği için eski tanım ("B açık konuma pimlenemez") uygulanamaz.
- Kabul: (a) mekanik — kilit açıkken pim yuvası fiziksel olarak kapalı (sürgü/kam), insan dikkatine bağlı değil; (b) her iki dikme (A ve B) için ayrı ayrı; (c) H1000 (katlı/kurulum) konumunda pimsiz bekleme güvenli (iç boru sert dayamada); (d) kilit eldivenle (§9.2) ve −25 °C'de çalışır; (e) T-14.6 test 4 ile doğrulanır.
- Mekanizma: Emre + Zeynep (açık). Bölge: taban plakası + dış boru z 0–190 (manşon) ve yuva z 908 bağlantısı; −x dış yüz çıkıntı bütçesi ≤ 8 mm.

### 15.3 T-14.6 Oturtma / düşürme testi (prototip; onay şartı)
Amaç: LC-K3a tasarım bazı φ_K = 3,65 (δ_eş 5 mm; hesapla rijit çelik + ahşap φ_K ≈ 10,5, fiziksel değil) ve LC-K3b kaza davranışını doğrulamak. Plan kalite-test'in (Ayşe Koç, `docs/denetim-2026-12-02.md` bulgu 1); değerler TAHMİN.
| Test | Düzen | Ölçüt |
|---|---|---|
| 1. Serbest düşürme | 2 H (1000 / 1750) × 2 yük (rijit blok 750 kg + tipik koli yükü 750 kg) × düşüş 5 / 10 / 15 mm × 3 tekrar; ayrıca e_x = 200 mm eksantrik 3 tekrar | φ_ölçülen (ort + 2σ) ≤ 3,65 |
| 2. Forklift oturtma | Gerçek forklift, 10 tekrar, iniş hızı videoyla ölçülür (hedef 0,45–0,55 m/s) | Aynı ölçüt; v ile φ ilişkisi raporlanır |
| 3. Kenar düşmesi (K3b, kaza) | Ayrı numune, bir uzun kenar h = 50 mm | Göçme yok, üst palet düşmez; hasar kabul (servis dışı) |
| 4. Sıra kilidi (T-14.1) | Pençe açıkken iç boruyu kaldırma/pimleme: eldivenli 5 kişi × 3 deneme, −25 °C koşullandırılmış numune dahil | 0 başarı |
| 5. Teleskop kayma | Yeni ve 3 kez test edilmiş numunede H1000 ↔ H1750 elle kaydırma, −25 °C dahil | Sıkışma yok; itme kuvveti ≤ 200 N (TAHMİN) |
| 6. Kulak (manşon) | SD-BK-03/05 1:1 çekme-basma, □70×2 boru + 3 mm manşon | Göçme ≥ 2 × 9,75 kN (X), ≥ 2 × 6,96 kN (bacak). Gerekçe: EN 1993-1-8 Tablo 7.13 b0/t0 = 35 ve kesit sınıfı 3 → formül geçerlilik sınırında (Ayşe bulgu 4) |
- Ölçüm: 4 ayakta yük hücresi, dikmede şekil değiştirme ölçer, ivmeölçer. Ortak kabul: kalıcı ötelenme ≤ H/500, dikme pimi ≤ 200 N ile sökülür (TAHMİN), çatlak yok. φ aşılırsa elastomer pedle (Deniz seçenek B) tekrar, −25 °C dahil.
- Testler yapılmadan LC-K3a ve manşonlu kulak "onaylı" sayılmaz; etiket "son 50 mm'de yavaş indir" kalır. Test/satın alma Sami kararıdır (CLAUDE.md kural 3).

### 15.5 v1.3 metin düzeltmeleri (Ayşe denetimi bulgu 2, 5)
1. LC-K3a eşdeğer düşüş yüksekliği **h_eş = 15 mm**'dir; v1.3 değişiklik geçmişindeki "30 mm düşürme" hatalıdır.
2. LC-K4 kabulüne eklenir: "dikme pimi sökülebilir kalır" (P8 servis zarfı, a1.7 Ø16).
3. LC-F2 ve LC-F3 kabulü: S_y ≥ 2,0 **ve S_b ≥ 3,0** (analiz kodu zaten uyguluyor).
4. LC-K4 3,7 kN = μ·W yalnız paletin başlıkta kaydığı durum için üst sınırdır; forkliftin aparatı doğrudan itmesi (çatal sürüş kuvveti) μ·W ile sınırlı değildir. Bu durum LC-K1a/K1c (çarpma/kaza) ile kapsanır. Şart: μ saha ölçümü (Zeynep/Ayşe) ve başlıkta kontrollü sıyrılma seçeneği (Emre, sonraki gece) değerlendirilir.

### 15.4 R-8 — Alt yük kısa uç geri çekilmesi (kullanım kısıtı)
X çaprazının iki kolu kesişmek için iki x düzleminde durur (kol-1 x 10–60, kol-2 x 62–112, kaçık çatal x_max ≈ 117). Bu nedenle **alt paletin yükü iki kısa uçta palet ucundan ≥ 120 mm geride olmalıdır** (y 60–740 bandında). **Köşe istisnası:** y ≤ 60 ve y ≥ 740 bantlarında dikme, yay gövdesi (Ø32) ve pim halkası için **x ≤ 230** boş kalır (Ayşe bulgu 11; Emre SD-DA-00 rev B: yay gövdesi x_max 173, halka 227).
- Kullanım koşulu §14.3-8 ve etiket maddesi: "Alt paletin yükü kısa uçlarda en az 12 cm içeride olmalı."
- Kapsam etkisi: kısa uca kadar dizilmiş alt yüklerde ürün kullanılamaz → [SAMİ KARARI 3] (konsept: K0 sürer mi, K4 tablalı alternatif paralel mi).
- Tasarım şartı: hiçbir X/kol parçası katlı ya da açık konumda x > 117'ye çıkamaz; Emre modelden x_max raporlar.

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

## 16. § v1.5 — Rev B doğrulaması sonrası şartlar (2026-12-03)
Kaynak: Deniz Arslan `analiz/sonuclar/revB_detay.md` (el hesabı + çerçeve modeli, e_x 52 dahil; formül biçimleri DOĞRULANMADI). Arayüz: `docs/arayuzler.md` a1.8 §5.5.

### 16.1 Pençe (SD-AY-02) çekme şartı
- Tasarım çekme kuvveti **≥ 19,2 kN** pençe başına (= 2 × 9,58 kN; LC-K4 boş ünite, H1750, X kol-2 kaçıklığı dahil, tutucu). §14 / AK1'deki 17 kN ve a1.6 P-3'teki 18,1/18,3 kN değerleri iptal.
- §14.5-4 (kalkma ≤ pençe kapasitesinin 1/2'si) geçerli: pençe + palet bağlantısı (çivi/blok) kapasitesi ≥ 38,4 kN hedef; palet tarafı (çivi sökülmesi, ahşap basıncı) hesapla alınamaz (TAHMİN).
- **T-14.6/7 (yeni, prototip):** gerçek EUR palet köşesinde (EN 13698-1, kullanılmış + yeni, ≥ 3'er) pençe çekme testi; kabul: 19,2 kN'da kalıcı şekil değiştirme yok, göçme ≥ 38,4 kN ya da ölçülen değerle §14.5-4 yeniden değerlendirilir.

### 16.2 Test 6 kapsamı (T-14.6/6)
- 1:1 manşonlu kulak testi hem **SD-BK-03-2 X kulağı (y yönü, ≥ 2 × 9,75 kN)** hem **SD-BK-05 kutu–manşon +x yüzü** (moment çifti, ≥ 2 × 5,4 kN eşdeğer) için yapılır. El hesabı oranları: 2,15 ve 2,17 (sınırda).
- Test 6 ≥ 2,0 doğrulamazsa rev C: halka z 3'e iner, taban plakasına a2 çevre kaynak (X yüzü ≈ 3,1; sıralama a1.8 M-4b).

### 16.3 Doğrulama durumu (bilgi)
- Ø16 dikme pimi P8 servis 1,109 (H1750) → §15 P8 şartı sağlanır.
- Çerçeve (kaçıklık dahil): α_min 2,257, S_b 3,38, λ_cr 8,07 → §13/§14 şartları sağlanır. İzinli yük 1,75 m'de 750 kg (GEÇİCİ; φ_K testi ve pençe açık).

## 17. § v1.6 — X, kollar, köşe başlığı ve hesap kuralları (2026-12-04)
Kaynak: `docs/arayuzler.md` a1.9 §5.6, `docs/genel-yapi.md` g1.0, Ayşe denetimi `docs/denetim-2026-12-04.md`. Çelişkide sıra: Bölüm 17 > 16 > 15 > 14 > 13.

### 17.1 Hesap kuralları (bağlayıcı; Deniz'in sonraki koşusu)
1. **Bağlantı geometrisi:** X ve bacak uçları gerçek pim konumlarıyla modellenir: X pimleri y 92 / 708 (açıklık 616), z 50 / iç boru tepesi − 30; bacak pimleri x 92 (z 150) ve x 600 (z H_g − 60); dikme eksenine göre kaçıklık momentleri (y 57 mm, x 52 mm) dikmeye uygulanır. Eksenden eksene model (açıklık 730) yalnız karşılaştırma içindir. Oran: X eksenel kuvveti × 1,156 (H1750) / × 1,117 (H1000) (R-15).
2. **Et kalınlığı:** tol > %5 ise t_tasarım = (t_nom − 0,04) · (100 − tol)/95 (tol = negatif tolerans, %; EN 1993-1-3 §3.2.4(3), DOĞRULANMADI). Boru için tol = 10. Halka sacı resim notuyla −0 olduğu için t = 2,96.
3. **Yüz dayanımı:** b0, kapalı halkanın dış ölçüsüdür (76).

### 17.2 Yapı şartları
- Yatay kol sökülebilir ve simetriktir. Üniteler yalnız kollar ve bacak düğümüyle birbirine bağlanır (a1.9 U-1).
- X ve bacak kademe delikleri H'ye özgüdür ve dikmeyle aynı renk kodunu taşır. Sürekli perforasyon yasaktır (§3.3 renk kuralı X ve bacak için de geçerlidir).
- Köşe başlığı duvarının iç yüzü palet dış yüzünden 5 mm dışarıda, dış yüzü −8'de olur (6.3.3 ve §14.3-7 bütçesi). §6.3.1'deki "A başlığı = L kılıfın uzatması" ve 6.3.6'daki "B başlığı kola menteşeli" ifadeleri iptaldir: başlık iç boru tepesinde, ayrı parçadır (SD-DK-03A/B, iç tapalı, iç boruya Ø10 pimli).
- Halka (SD-DA-01, SD-BK-03-1, SD-BK-03) rev C'de z 3'e iner ve taban plakasına a2 ile kaynaklanır (M-4b sırası); sac t 3,0 −0/+0,2. Test 6 yine yapılır (doğrulama için).
- R-8 güncel: X x_max 122 (kol-2 alt ucu pim başı, Emre `cakisma_X.json`) → alt yük kısa uçta palet ucundan **≥ 125 mm** geri (§14.3-8 ve §15.4'teki 120 yerine).
- Teleskop: doğrusallık ≤ 0,3/1000; dikme kabul şartı olarak kaynak sonrası tam boy □65,3 geçer mastarı; test 5.

### 17.3 Katlı ölçü (bilgi, TAHMİN)
Ünite katlı zarfı ≈ 235 × 261 × 1063 mm ≈ 65 L (pençe çevrilmezse en uzun 1117). §8 seçenek A (≤ 1000) bu konseptte sağlanmıyor → **[SAMİ KARARI]** (öneri: 1063 kabul).

## 18. § v1.7 — R-15 yeniden koşusu sonrası şartlar (2026-12-05)
- **Dikme:** iç boru SD-DK-02 □64,5×2,5 (EN 10305-5, ±0,25), dış □70×2,0 aynı. Teleskop min çap boşluğu ≥ 0,5 mm (çinko–çinko kayma, buz, beyaz pas; Elif §6). Başlık iç tapası □55×3.
- **Yük etiketi (geçici, K-27):** 750 kg yalnız H1000'de doğrulandı (S_b 4,31). H1125–H1375 doğrulama bekliyor (TAHMİN geçer). **H1500–H1750'de 750 kg etiketi askıda** (S_b 2,80 / 2,24 < 3,0, LC-K4 olası) — izinli yük Deniz bisection'ı ve [SAMİ KARARI] (LC-K4 sınıfı, H1750 hedefi) ile belirlenir.
- **Pimler:** X ve bacak kademe pimi Ø12 (delik Ø12,5 +0,2/0, adım ≥ 28, e1 ≥ 1,2·d0). Ø10 pimler (kol, düğüm, U-1) tutsaktır; Ø12 pim ayrı renktedir (yanlış pim poka-yoke).
- **X alt ucu:** burç ortalı (kaçıklık 0).
- **Pençe:** çekme ≥ 19,2 kN korunur (R-15 hesabı 18,4).
- **Hesap kuralı ek:** dikme eğilmeli basınçta X pim kaçıklığı momenti modelde yer alır (§17.1); kesitle değil geometriyle azaltılması tercih edilir (rev D, R-22).

## 19. § v1.8 — Paket B, yük etiketi tablosu ve hesap kuralları (2026-12-06)
Kaynak: Deniz `analiz/sonuclar/revD_H1750.md` (paket B), Ayşe `docs/denetim-2026-12-06.md`, kararlar K-34…K-42. Çelişkide sıra: Bölüm 19 > 18 > 17 > … Durum: taslak, ONAYSIZ (CLAUDE.md kural 2). Paket B modeli CAD'de henüz yok; kaçıklık değerleri Emre TAHMİN'i.

### 19.1 Kesitler ve geçmeler (K-34, K-36, K-37, K-39)
| Parça | v1.7 | **v1.8** | Not |
|---|---|---|---|
| SD-DK-01 dikme dış boru | □70×2,0 | **□70×2,5** (iç 65) | Dış ölçü aynı → manşon, halka, L kılıf, BK-05, pim delikleri, katlı zarf değişmez |
| SD-DK-02 dikme iç boru | □64,5×2,5 | **□63,4×2,5 ±0,25** (EN 10305-5 özel, iç 58,4) | Çap boşluğu nom 1,6 / **min 0,52 (≥ 0,5 şartı)** / maks ≈ 2,6. Deniz maks boşluğu δ_max'a katar |
| SD-DK-03A/B başlık kovanı | □72×3 | **□70×2,5 L42** (dış boru stoğu) | Şartlı: R-17 kovan yüzü ≥ 2,0 (Deniz). Sağlamazsa □72×3 |
| Başlık iç tapası | □55×3 | □55×3 | İç 58,4'te 1,7/taraf |
| SD-XC-03 X iç kademe | □38×2,5 | **□38×3,0** (iç 32) | X orta □44×2,5 ↔ □38: geçme aynı (dış ölçü 38). Bacak iç kademesi SD-KL-13 □38×2,5 kalır |
| X üst ucu | kaçıklık 57 | **dil t8 uç: B e_y 51 (D-1), A e_y 42 / e_x 55 (D-3)** | Dış pimle e_y ≤ 30 geometrik olarak alınamaz (K-40) |
| X alt ucu | ortalı burç, e_y 57 | ortalı burç, **alt pim y 100 / 700, e_y 65**, kulak SD-BK-03-3 45×60×4 | K-29'un çakışma çözümü (Emre) |
| X uç pimi | Ø10 | Ø10, **yatak t2,5 boru duvarı olamaz** (P8 0,93): üst dil t8 (1,64), alt burç ≥ 50 mm | K-39 |
| SD-KL-01 düğüm | 2 × t4 plaka, kol duvarına | **manşon t2 L60** üzerine 2 × t4 plaka; çevre dikişi a ≤ 0,7·t_min | K-38; Deniz hesap + bileşen testi |

Malzeme ve yüzey yazımı (bütün resimlerde aynı, §13.7-2/3): **S350GD+Z275 (EN 10346, Sendzimir), boyut toleransı EN 10305-5; kesim/kaynak yerinde Zn-zengin boya rötuşu.** Plakalar S355MC (EN 10149-2), burçlar EN 10305-1 (inceleme İ-8).

### 19.2 Yük etiketi tablosu (geçici; §9.4-1 ve §13.7'nin uygulaması) — K-42
LC-K4 "olası" (Sami 2026-12-05) → S_b ≥ 3,0. Paket B. Yük = üst palet + yük.
| Kademe | H (mm) | RAL | Etiket max. üst yük | Dikme S_b | X α | Doğrulama |
|---|---|---|---|---|---|---|
| 0 | 1000 | 9016 | **750 kg** | 5,08 | 5,85 | Deniz koşusu ✔ |
| 1 | 1125 | 1023 | **750 kg** | — | — | Ara değer; **tek koşu zorunlu** (Deniz) |
| 2 | 1250 | 2004 | **750 kg** | — | — | Ara değer; **tek koşu zorunlu** (Deniz) |
| 3 | 1375 | 3020 | **750 kg** | 4,28 | 4,30 | ✔ |
| 4 | 1500 | 5015 | **750 kg** | 3,83 | 3,83 | ✔ |
| 5 | 1625 | 6024 | **750 kg** | 3,39 | 3,39 | ✔ (X uç pimi yatağı dil/□38×3 şartıyla) |
| 6 | 1750 | 9005 | **250 kg** | 3,12 | 3,015 | ✔ (model 750 kg'ı da geçiriyor: X payı %0,4 → etiket 250 kg, Sami) |
- Etiket "geçici" damgalıdır: (a) H1125/H1250 koşuları, (b) paket B'nin CAD kaçıklıklarıyla tek koşusu, (c) FEA (Ø12,5 delikli X iç kademesi), (d) test 5 (X tam boy eksenel basınç ≥ 31,5 kN; dikmeye eğilmeli basınç N 2 kN + M 1,0 kN·m × 3), (e) ankraj B4 tamamlanınca kalkar.
- Etiket yerleşimi: her dikme deliğinin RAL bandında kademe no + max. kg; ünite etiketinde tam tablo (§9.4). H1750'nin 250 kg'ı kırmızı çerçeveyle ayrıca vurgulanır (TAHMİN; Zeynep etiket tasarımı).
- `cad/parametreler.py`: `M_UST = 750` en yüksek etiket olarak kalır; kademe etiketi `M_ETIKET = {1000: 750, …, 1625: 750, 1750: 250}` olarak eklenir (Emre, sonraki gece). Analiz her H'de `M_ETIKET[H]` kullanır, `M_UST`'u değil.

### 19.3 Hesap kuralları (bağlayıcı) — K-35, K-41
1. **Basınç sınıfı:** \|N\| < %1 N_pl olan ikincil üye (kol, plaka, kulak) eğilme üyesidir (S ≥ 2,0). Dikme, X ve bacak her durumda basınç üyesidir (S_b ≥ 3,0, §13.2). Sınıflamaya duyarlı sonuç iki sınıfla raporlanır.
2. **Kesit kaynağı:** analiz bütün kesitleri `cad/parametreler.py`'den okur, kendi kesit kuralı türetmez. 2026-12-04…05 X sonuçları iyimser sayılır (□50/45/40 hatası).
3. **P8–P10 (servis) pim şartları** izinli yük bisection'ında ayrı şart olarak yer alır (Ayşe Y-2).

### 19.4 Bu sürümde kapananlar / açık kalanlar
- Kapandı: K-27 (askı → §19.2 tablosu), K-33 (kısmen, K-40), Ayşe Y-1 (K-35), Y-5 (K-41), KL-3 (t8, kaba hesap; bileşen testi kalır).
- Açık: R-17 kovan yüzü (K-37 şartı), R-21 buton kilidi, R-20 BK-05 açık kesit, KL-2 düğüm (K-38 hesabı), ünite kütlesi ≈ 59,8 kg (TAHMİN) ↔ hedef 12 kg ([SAMİ KARARI], entegrasyon 2026-12-06 karar 2).

## 20. § v1.9 — v0 şartlı dondurma, gerçek teleskop boşluğu, geçici etiket (2026-12-07)
Kaynak: Deniz `analiz/sonuclar/paketB_v0.md`, Emre `cad/cikti/V2/paketB/ozet_paketB.md`, K-43…K-47. Çelişkide §20 > §19. Durum: taslak, ONAYSIZ. **v0'ın son sürümü** (K-46); sonraki değişiklik yalnız güvenlik RED'iyle.

### 20.1 §19.1'e göre değişenler
| Parça | v1.8 | **v1.9** |
|---|---|---|
| SD-DK-03A/B kovan | □70×2,5 L42 (şartlı) | **□72×3 L42** R6, iç 66 (K-45; R-17 2,41) |
| X üst ucu B (D-1) | e_y 51 | **e_y 52** (dil–kovan 2 mm) |
| SD-XC-01/03 | tek parça | **A/B varyantı** (kol-1/kol-2 delik konumları; damga + renk, K-44). SD-XC-01 L731 |
| SD-KL-01 düğüm | manşon t2 L60 | **U büküm t2,5 L60**, iç 40,5 +0,3/0, üst açık (K-45) |
| Katlı B ekseni | y 210 | **y 224** (katlı 71,3 L / 1117) |
| Yeni (açık) | — | **SD-XC-05, SD-DK-05 bindirme boşluk sınırlayıcı** (K-43): X δ ≤ 1,0, dikme δ ≤ 2,0; esnek/ön gerilmeli, boruya yeni işlem yok |

### 20.2 Yük etiketi (geçici; §19.2 tablosunun yerine) — K-43
| Kademe | H | Etiket | S_b min (gerçek δ_max) |
|---|---|---|---|
| 0–4 | 1000 / 1125 / 1250 / 1375 / 1500 | **750 kg** | 4,81 / 4,53 / 4,13 / 3,72 / 3,32 |
| 5 | 1625 | **KULLANILMAZ** | X 2,96 RED |
| 6 | 1750 | **KULLANILMAZ** | X 2,65, dikme 2,97 RED |
H1625/H1750 belirleyicisi LC-K4 sürtme (yükten bağımsız): yüksüz kullanım da yasaktır. Prototipte bu deliklerin RAL bandı üstüne "KULLANMA" etiketi. Sınırlayıcı GEÇER olunca §19.2 değerleri (750 / 250) yeniden koşuyla gelir. "Geçici" damgası §19.2'deki şartlarla sürer.

### 20.3 Hesap kuralı — K-47
δ_max gerçek kesit ve §13.8 toleranslarıyla (dış ±0,25, t ±%10, Z275) hesaplanır: dikme maks 2,6 / min 0,52; X maks 2,0 / min ≈ 0. Sabit adım varsayımı yasak.

## 21. § v1.10 — Palet ayak izi ve alt palet yük zarfı (Sami kararı 2026-12-07)
Kaynak: `docs/kararlar.md` 2026-12-07 Sami satırı ("Dikmeler palet ayak izi içinde kalır …") ve K-48; Selin Aydın ön analizi (aynı gün, canlı görüşme). Çelişkide §21 > §20 > §19. Durum: taslak, ONAYSIZ (CLAUDE.md kural 2). **Bu bölümdeki hedef değerler Baş Mühendis önerisidir, Sami onayına sunulur** (TAHMİN; ürün kararı yalnız 21.1'deki ilke ve "yük zarfı hedef olur" maddesidir).

### 21.1 Kural: ayak izi (bağlayıcı)
1. **Kullanım konumunda (açık, her H kademesi, kurulum anı dahil) dikme, ayak, pençe ve bütün parçalar EUR palet ayak izinden (x 0…1200, y 0…800; §2) en çok 10 mm taşar.** Bu kural daha önce yalnız `docs/kurulum-senaryosu.md` §1'de (Zeynep, k1.0, 2026-11-30) ve `docs/kararlar.md` 2026-11-30 satırında (köşe başlığı ≤ 10 mm) vardı; bu sürümle şartnamede bağlayıcıdır.
2. Daha sıkı mevcut sınırlar aynen korunur: pim başı/halkası ve dış yüz çıkıntısı **≤ 8 mm** (§14.3-7, T-14.3), pençe bacağı t8 dış yüz 8 (kararlar 2026-12-03), köşe başlığı duvarı dış yüz −8 (arayüzler C-3 rev). 10 mm, bütün parçaların zarfıdır; 8 mm'lik kalemler bu zarfın içindedir.
3. **Dış dikme (dikmenin palet ayak izi dışına alınması) seçeneği kapalıdır.** Gerekçe (sayılar §7 ve Selin ön analizi):
   - Dorse iç boyu 13 620 mm (§7, KAYNAK DSV). Boyuna 11 sıra × 1200 = 13 200 mm → kalan 420 mm, 22 palet ucuna bölününce **uç başına ≤ 19,1 mm** pay.
   - Dış dikme uç başına ≥ 40 mm ekler (□70 dikmenin yarısından fazlası dışarıda; Selin ön analizi): 11 × (1200 + 2 × 40) = 14 080 > 13 620 → **10 sıra**. Sıra başına 3 palet (§14.3-4: 3 × 800 = 2400 ≤ 2480) → 33 → **30 palet yeri** (çift katta 66 → 60, −%9). Eşik: uç başına 20 mm bile 11 × 1240 = 13 640 > 13 620 ile bir sıra kaybettirir.
   - Yan yüzde boşluk ≈ (2480 − 2400) / 6 ≈ **13 mm/yüz** (`docs/kurulum-senaryosu.md` §1) → uzun kenarda da dış dikmeye yer yok.
4. Kısa uçta ≤ 10 mm'lik bir taşma dorse boyunu bozmaz: 11 × (1200 + 2 × 10) = 13 420 ≤ 13 620 (21.4'teki ince kavrama bu paya dayanır).

### 21.2 Alt palet yük zarfı (hedef; değerler öneri, Sami onayına)
**Tanım.** Yük zarfı, alt palet üst yüzünden (§2 koordinatı **z = 0**; `cad/montaj_urun.py` ürün montajında zemin z = 0 olduğundan CAD'de **z_CAD = 144**) **H − 20**'ye (§7, kol alt boşluğu payı; CAD'de H + 124) kadar uzanan ve aparatın hiçbir parçasının girmediği serbest hacimdir. Aparatın deformasyonlu durumu da bu payın içinde kalır (§14.4 tasarım şartı 1: kol alt yüzü ile H − 20 arasında ≥ 10 mm). Alt yük kutu biçimli kabul edildiğinden zarfın ölçüsü, bu z aralığında **bütün parçaların xy izdüşümlerinin birleşimine değmeyen en büyük eksen-paralel dikdörtgendir** (bir şerit yalnız bir z'de dolu olsa bile o şerit kayıptır).

**Hedef ilkesi (Sami kararı):** aparat, alt paletin yük hacmine **köşelerdeki dikme izi dışında** mümkün olduğunca girmez. Elle kullanılan parçalar (pim halkaları, kam kolları, buton kilitleri, tutamaklar) **ya dış yüzde (21.1-2'deki ≤ 8 mm içinde, gömme/katlanır; T-14.3'ün asıl tarifi) ya da köşe dikme izinin içinde** durur.

| Bölge (her kenar / köşe için) | Şu an: paket B, H1750 | Hedef v0 düzeltmesi (öneri, TAHMİN) | Hedef v1 (öneri, TAHMİN) | Gerekçe |
|---|---|---|---|---|
| **Köşe dikme izi** (x ve y, köşeden) | Dikme □70, kovan □72 (K-45); ama ü1'de SD-PM-01 pim/halka **x 224'e**, ü2'de **x 976'ya** (yani uçtan 224) kadar giriyor, z_CAD ≈ 890–930 (Selin ölçümü, doğrulanmadı). Yay gövdesi x_max 173 (§15.4) | **≤ 80 × 80 mm** (her şey: dikme, kovan, yay gövdesi, halka, buton) | ≤ 80 × 80 mm | 72 (kovan □72×3) + 8 montaj/tolerans payı (TAHMİN). Halka/yay gövdesinin bu ize sığması pim boyunun (185, `parametreler.py` PM1) ve strokun (70) değişmesini gerektirir → Emre/Zeynep fizibilite |
| **Uzun kenar şeridi** (y; x 80…1120 arası) | **67 mm** her uzun kenarda (yatay kol + bacaklar y 0–67 / 733–800; Selin ölçümü, doğrulanmadı) | **≤ 45 mm** | **≤ 25 mm**; ideal 0 (yalnız köşe izi) | v0: kol □40 + 5 boşluk; bacaklar kol şeridine ya da köşe izine çekilir (TAHMİN). Kol üst yüzü = H (§2) ve kol □40 olduğundan kol z H−40…H'de zarfa (≤ H−20) girer → **v1 seçeneği: yükseklikte ≤ 20 mm yassı kol** (ör. lama/yassı kutu) zarfın üstünde kalır; dayanım Deniz, TAHMİN |
| **Kısa uç şeridi** (x; y 80…720 arası) | **125 mm** her kısa uçta (X kol düzlemleri, R-8 güncel §17: X x_max 122) | **≤ 125 mm** (kötüleşmez) | **≤ 80 mm** (= köşe izi) | İki X kol düzlemi (□50 × 2 + ara) 80 mm'ye sığmaz → v1 için X'in tek düzleme alınması ya da köşe izine çekilmesi gerekir; konsept değişikliği, `docs/konsept-alternatifleri.md`'de değerlendirilir (Kerem) |
| **Serbest dikdörtgen** (x × y) | ≈ **950 × 666 mm** = 0,633 m², palet alanının **%65,9**'u (TAHMİN: Selin ölçümü + R-8, doğrulanacak) | **≥ 950 × 710** = 0,675 m², **%70,3** | **≥ 1040 × 750** = 0,780 m², **%81,3** | 1200 × 800 = 0,96 m² referans. Sami'nin ideali (yalnız köşeler dolu) L biçimli alan bırakır: 1040 × 800 ya da 1200 × 640 dikdörtgen (%86,7 / %80) |

**Sapmalar (paket B, Selin ölçümü; Emre CAD kesitiyle doğrulanacak):**
- S-21.1 Köşe: pim halkası uçtan 224 mm içeride, hedef 80 → **144 mm sapma**. Halka a1.2'den beri +x (iç) tarafta (operatör uzun kenardan çeker); T-14.3'ün "halka kısa uç dış yüzünde, gömme/katlanır" tarifine dönüş önerilir (Zeynep ergonomi, Emre geometri).
- S-21.2 Uzun kenar: 67 mm, hedef v0 45 → **22 mm sapma**/kenar (iki kenarda 44 mm genişlik).
- S-21.3 Kısa uç: 125 mm, v0 hedefinde; v1 hedefine **45 mm sapma**/uç.
- Mevcut kullanım kısıtları (R-8 §14.3-8/§15.4/§17: kısa uçta ≥ 125 mm geri, köşelerde x ≤ 230 boş; §6A.2) yük zarfı hedefine ulaşılana kadar **etikette kalır**; hedefe ulaşan varyantta etiket metni yük zarfı ölçüsüyle değiştirilir.

### 21.3 Ölçüm ve doğrulama yöntemi
1. **Ölçüm (Emre, `cad/`):** ürün montajında (`cad/montaj_urun.py`) her H kademesinde ve kurulum anında, z_CAD 144…H + 124 aralığında **10 mm'yi geçmeyen adımlarla** z-kesiti alınır; kesitlerin xy izdüşümleri birleştirilir; birleşime değmeyen en büyük eksen-paralel dikdörtgen ile dört köşe izi ve dört şerit derinliği (mm) raporlanır. Belirleyici parça ve z'si her şerit için yazılır. Çıktı: `cad/cikti/<varyant>/yuk_zarfi.json` + bir üst görünüş görseli (öneri).
2. **Doğrulama:** Ayşe (kalite-test) denetiminde bir H için elle kontrol; prototipte gerçek palet üzerinde mastar (kutu) ile deneme (test planına ekleme önerisi, Ayşe).
3. **Skor tablosu (öneri):** `docs/skor-tablosu.md`'ye her varyant için **"Yük zarfı (mm × mm)"** ölçütü eklenir (serbest dikdörtgen + %; ölçütler sırasında 2. Kompaktlık'ın yanında, kullanım hacmi). Ekleme tablonun sahibine bırakılır (analiz sütunları Deniz; tablo düzeni Ar-Ge Lideri Selin): Baş Mühendis burada yalnız öneri yazar.

### 21.4 İnce köşe kavrama — fizibilite (ankraj için)
- **Konsept:** EUR palet köşe takozunu (EN 13698-1; takoz 145 × 100 × 78, §2 DOĞRULANMADI) dıştan saran **≤ 10 mm** kalınlıkta sac kavrama. Amacı yalnız **ankraj** (ayak kalkmasına karşı); düşey yük yolu değişmez (dikme → ayak → takoz üstü, §3.2). Pençe SD-AY-02'nin yerine ya da ona ek.
- **Şart:** ankraj çekme dayanımı **≥ 19,2 kN** / köşe (§16, LC-K4 boş ünite H1750; §18'de korunur). Pençe sırası kuralı (§15.2 T-14.1: ankraj kilitlenmeden iç boru H1000'den kalkamaz) kavrama için de geçerlidir.
- **Sınırlar:** kısa uçta ≤ 10 mm (21.1-4: dorse boyuna sığar), uzun kenarda ≤ 8 mm (13 mm/yüz; §14.3-7). Çatal açıklıkları (forklift girişi) kapatılmaz. Mevcut pençe zaten dış yüzde t8 bacakla çalışıyor (kararlar 2026-12-03); kavrama bunun köşeyi saran sürümüdür.
- **Açık sorular:** (a) Kavrama takoza nereden tutunur: alt tahtanın altından mı, çatal açıklığından mı, takozun yan yüzüne sıkma ile mi? (b) 19,2 kN'u ≤ 10 mm sac ve ahşap (çivi, liflere dik ezilme) taşır mı? 6A.4 el hesabı 10 × 80 mm sacda 17 kN için σ ≈ 255 MPa veriyordu; 19,2 kN'a doğrusal ölçekle ≈ 288 MPa < 355 MPa (TAHMİN, 20 mm moment kolu varsayımı; saran geometride kol farklı). (c) Kullanılmış/hasarlı paletlerde takoz ölçü sapması (tolerans DOĞRULANMADI). (d) −25 °C ve Z275 / S355MC (Elif). (e) Kurulum adımı ve eldivenle kilitleme (Zeynep).
- **Kim:** Deniz (kaba kesit ve ahşap ezilme hesabı, ihtiyaç olursa), Zeynep (kurulum ve ergonomi), Emre (konsept modeli, yalnız Deniz kaba hesabı geçerse), Elif (malzeme), Ayşe (T-14.6/7 pençe çekme testinin kavramaya uyarlanması). Sonuç `docs/konsept-alternatifleri.md`'ye artı/eksiyle girer; seçim Sami'nin.

### 21.5 Alt yük kenara kadar — Sami cevabı (v1.10a, 2026-12-08)
**Cevap (Sami, 2026-12-07, `docs/kararlar.md`): "Evet, alt palet yükleri palet kenarına kadar (taşkınsız tam ayak izi) istiflenir."** Bu saha bilgisi bağlayıcıdır.
- **Sonuç (geometri):** ayak izi içindeki her köşe dikmesi (bugünkü iç köşe □70 + kovan □72, iz 80 × 80) 1200 × 800 tam ayak izli yükle **çakışır**. Bugünkü paket B ile kenara kadar yük **hiç sığmaz**; sığan en büyük kutu ≈ 950 × 666 (§21.2). 21.2 hedefleri (köşe izi 80 × 80) bu yükte yeterli değildir.
- **Karar maddesi (Sami; seçenekler `docs/entegrasyon/2026-12-08.md` karar b):**
  - **(i) İç köşe dikme (bugünkü, paket B).** Kenara kadar yük için kullanım koşulu: alt yük köşelerde ≥ 80 mm ve kısa uçta ≥ 125 mm geri (R-8 etiketi kalır). Artı: v0 hazır (ağırlık paketi 0–4), katlı 71,3 L / 1117. Eksi: ana kullanımda (kenara kadar yük) yükün yeniden istiflenmesini ister; H1625/1750 dikme/X sınırlayıcısı ister.
  - **(ii) İnce dış dikme DD-L8** (`analiz/sonuclar/dis_dikme_fizibilite.md`, Deniz 12-07; ağırlık paketi seçenek 5): teleskopsuz köşe L 80×80×8, dışa taşma x 14 / y 9 mm (21.1: uçta ≤ 19,1 ✔, yanda ≤ 10 ✔; dorse 13 508 ≤ 13 620, 2454 ≤ 2480), iki yüzde X çekme laması, kayar oturak bileziği. Kaba S_b 3,70 / 3,95 / **3,74 (H1750)** (LC-K1a forklift belirleyici, pay %23). ≈ 61 kg/ünite (TAHMİN, CAD yok), katlı ≈ 150 L / 2054 mm (orta ekle ≈ 1060). Artı: kenara kadar yük sığar, H1750'de sınırlayıcısız kaba GEÇER. Eksi: "tüm elemanlar teleskopik" ilkesinden sapma (Sami), katlı hacim ×2, parça galvanizi (EN ISO 1461), v0 sıfırlanır (+6–10 gece, TAHMİN), uzun kenar kolu ve 21.2 zarfının üst kenarı (kol z H−40…H) bu konseptte tanımsız, FEA yok.
  - **(iii) Melez, fizibilite gerekir:** dış dikme yalnız kısa uçta, uzun kenar tarafında iç (L kanadı köşeyi dıştan sarar, teleskop iç boru köşe izinin dışında kalır). Hesap yok (TAHMİN); yalnız Sami (ii)'yi kısmen isterse çalışılır.
- **Kural (Baş Mühendis, K-52):** Sami (b)'yi seçene kadar **dikme grubu resim seti çizilmez** (ağırlık paketi §3-2'deki "dikme seti beklemez" ifadesi bu sürümle geçersiz; inceleme İ-21). Dikmeden bağımsız işler sürer: pençe kam yolu, kol park yeri, X uç pahı, analiz.

### 21.6 Kurulum anı zarfı ve kurulum notları (v1.10a, 2026-12-08)
Kaynak: Emre `cad/cikti/web3d/cakisma_kurulum.json` (12-08), inceleme İ-29…İ-34.
1. **S-21.4 (yeni sapma): kurulum anında yük zarfı x 224–976 (752 mm)**, kullanım zarfı 950 mm. Belirleyici: katlı B'nin SD-PM-01 halkası (x 224, y 212–236, z_CAD 889–927) ve kol park konumu (x 126–166, z_CAD 150–835). 21.1 "kurulum anı dahil" gereği kurulum zarfı **kullanım zarfından dar olamaz** (hedef). Çözüm yönü S-21.1 ile aynı: halka kısa uç dış yüzüne (≤ 8 mm, gömme/katlanır); **kol park yeri köşe izi (80 × 80) içine ya da kısa uç dış yüzüne** (Zeynep ergonomi, Emre geometri). Hedefe ulaşana kadar kullanım talimatına: "kurulum sırasında alt yük x 224…976 içinde" (R-8 ile birlikte).
2. **Kurulum sırası (K-49):** A pençesi kilitlenir → X katlı kilit pimleri çekilir, B açılır → B pençesi kilitlenir → her dikmede iç boru kaldırılır. T-14.1 (§15.2) **her dikme için kendi pençesine** bağlıdır (kural değişmez, b maddesi). Ek tasarım şartı **T-14.1b:** A pençesi kilitli değilken X katlı kilit pimleri çekilemez (ya da B açılamaz); gerekçe LC-K5 (pençesiz her ara konum devrilir). Mekanizma açık (Zeynep + Emre), olmazsa en az görsel gösterge + etiket adımı.
3. **Yatay kol erişimi:** kol uç kulağa z_CAD 1733'te (zeminden ≈ 1,88 m) +x'ten sokuluyor; 1,75 m personel için omuz üstü. Hedef (öneri, TAHMİN): elle tutma noktaları ≤ 1,60 m (zeminden), ya da kol yerde/omuz altında kulağa takılıp dikmeyle birlikte yükselir. Zeynep değerlendirir (ergonomi açık maddesi E-12/08-1).
4. **Hareket boşlukları (K-50, K-51):** hareketli parçalar arasında modelde ≥ 3 mm boşluk hedefi (tolerans zinciri + örnekleme hatası 1,5 mm). XC-03 üst uç plakası ↔ DK-01 (1,8 mm) ve iç boru tabanı ↔ palet üst tahtası (3 mm, derz takılması) pah ile çözülür.

## 22. § v1.11 — Sami kararları S-a / S-b / S-c: dorse zarfı, elle taşınan parça ≤ 25 kg, nominal 750 kg; DD-L8 ince dış dikme (2026-12-09)
Kaynak: `docs/kararlar.md` 2026-12-08 Sami satırları (S-a), (S-b), (S-c) — **bağlayıcı**; `docs/kapasite-analizi-2026-12-08.md`; `analiz/sonuclar/dis_dikme_fizibilite.md` (Deniz 12-07). Çelişkide **§22 > §21 > §20 > §19**. Durum: taslak, ONAYSIZ (CLAUDE.md kural 2). Kararlar K-53…K-57.

### 22.1 Bu sürümle geçersiz olanlar
| Madde | Eski | Yeni | Gerekçe |
|---|---|---|---|
| §1 "Tek ünite ≤ 12 kg" (2026-11-28) ve §9 "Ünite ≤ 12 kg olmalı" | Ünite toplam kütlesi şart | **Kalktı.** Yerine 22.3 (elle taşınan her parça ≤ 25 kg) | S-a |
| §21.1-1 "her parça ayak izinden ≤ 10 mm" | Dış zarf 10 mm | **22.2 dorse zarfı** (uçta ≤ 19, yanda ≤ 13 mutlak; tasarım 14 / 9) | S-b |
| §21.1-3 "dış dikme kapalı" | Dış dikme yasak | **Kalktı.** İnce dış dikme (22.2 zarfında) ana konsept | S-b; ≥ 40 mm'lik **kalın** dış dikme ise 21.1-3 hesabıyla hâlâ elenir |
| §21.2 köşe izi 80 × 80, şerit hedefleri | Yük zarfı ≈ %66–81 | **Yük zarfı = tam ayak izi 1200 × 800 (z 0…H − 20)** | S-b ("yük kenara kadar") |
| §21.5 (i)/(ii)/(iii), K-52 "dikme seti çizilmez" | Sami kararı bekliyor | **Kapandı:** (i) iç köşe ELENDİ; DD-L8 konsept çalışması başladı | S-b |
| §20.2 / K-43 geçici etiket | H1000–H1500 750 kg (paket B) | 22.4 (nominal 750 kg, hedef H1000–H1750; v0 etiketi H1000–H1500) | S-c |
| Paket B dikme/X/kol parçaları (SD-DA, DB, DK, XC, KL, BK; şartname §19–§20) | v0 referansı | **Arşiv (iç köşe konsepti).** Pim, yay, etiket, pençe kam bilgisi ve analiz yöntemi (§13, §19.3) yeniden kullanılır | S-b |

### 22.2 Dorse zarfı ve yük zarfı (bağlayıcı)
1. **Mutlak sınır (S-b, bağlayıcı):** kullanım ve taşıma konumunda aparatın hiçbir parçası EUR palet ayak izinden **kısa uçta (x) 19 mm'den, uzun kenarda (y) 13 mm'den** fazla dışarı taşmaz. Hesap: boyda (13 620 − 11 × 1200) / 22 = **19,09 mm/uç**; ende (2480 − 3 × 800) / 6 = **13,33 mm/yüz** (§7 dorse iç ölçüsü 13 620 × 2480, KAYNAK DSV). Bu sınırla standart tenteli dorseye **33 set = 66 palet** girer. Sıfır yerleştirme payı içerir → tasarım bu sınıra dayanamaz.
2. **Tasarım zarfı (Baş Mühendis, K-53): uçta ≤ 14 mm, yanda ≤ 9 mm** (DD-L8). Yerleştirme payı uç başına 5,1 mm, yüz başına 4,3 mm; dorse boyunda 13 620 − 11 × 1228 = **112 mm**, ende 2480 − 3 × 818 = **26 mm** toplam pay. Palet boy/en toleransı (EN 13698-1, DOĞRULANMADI) ve forklift yerleştirme hatası bu paydan karşılanır (yeterliliği TAHMİN; Ayşe test planına "33 set yükleme denemesi" önerilir).
3. **Elle kullanılan parçalar** (pim başı, halka, mandal, tutamak) tasarım zarfının içinde, gömme ya da katlanır (T-14.3). §21.1-2'deki ≤ 8 mm sınırları iç köşe konsepti içindi; DD-L8'de yerini 22.2-2 alır.
4. **Yük zarfı (bağlayıcı):** alt palet ayak izi içinde (x 0…1200, y 0…800), **z 0…H − 20 aralığında aparatın hiçbir parçası yoktur** (kurulum anı dahil). Ayak izi içinde yalnız **z ≥ H − 20** bölgesinde parça olabilir (köşe pedi, oturak bileziği üstü, basma çubuğu yatay kanadı; üst palet alt yüzüne z = H'de yalnız köşe pedleri değer, diğerleri ≤ H − 5). Ayak izinin altında (z < 0, palet gövdesi) yalnız köşe kavrama, çatal açıklıklarını kapatmadan.
5. **Komşu set boşluğu:** yan yana iki sette karşılıklı uzun kenar zarfları arası ≥ 26,7 − 2 × 9 ≈ 8 mm (Deniz 12-07); boyda iki komşu uç arası pay ≥ 2 × 5 mm. LC-F2 (boşluk kapanması, §14.1) bu değerlerle yeniden kontrol edilir (Deniz).
6. **Ölçüm:** §21.3 yöntemi aynen; çıktı `cad/cikti/DD-L8/yuk_zarfi.json` + dorse zarfı (x_min, y_min dışa taşma, mm) her H ve katlı/kurulum pozunda.

### 22.3 Elle taşıma (bağlayıcı, S-a)
1. **Elle taşınan her parça ≤ 25 kg.** "Elle taşınan parça" = kurulum, söküm ya da depolamada tek kişinin kaldırdığı, alet gerektirmeden ayrılan her birim (tek parça ya da pimle ayrılan modül). Kaynak: Sami S-a. (Bilgi: ISO 11228-1 genel çalışan nüfusu referans kütlesi 25 kg — DOĞRULANMADI, standart metni okunmadı.)
2. Ünite toplam kütlesi şart değildir; **skor tablosunda ticari ölçüt olarak kalır** (aparat dorse yasal yükünün ≈ %16'sı, Selin 12-08).
3. Modül ayrımı kuralı (TAHMİN, Emre/Zeynep doğrular): ayırma ≤ 2 pim/modül, alet yok; modül ayırma noktası yapısal ek ise (ör. SD-DD-03 orta ek) ayrık modül olarak hesaplanır; her modülde kütle etiketi (kg) ve tutma yeri; yanlış takma poka-yoke (asimetrik pim / renk).
4. DD-L8 ön kontrolü (TAHMİN, el hesabı): L80×80×8 9,55 kg/m (EN 10056-1) × 2,054 m = **19,6 kg** tek parça dikme ≤ 25 ✔; orta ekle iki yarım ≈ 10 kg. Ünite ≈ 61 kg (Deniz 12-07, TAHMİN) → en az 3 taşıma birimi; CAD kütlesiyle Emre doğrular.

### 22.4 Taşıma kapasitesi (bağlayıcı, S-c)
1. **Nominal üst yük 750 kg/palet; tasarım hedefi bütün kademeler H1000–H1750** (§13 yöntemi, S_y ≥ 2,0, S_b ≥ 3,0, §19.3 ve K-47 kuralları aynen).
2. **v0 etiketi H1000–H1500 750 kg.** H1625–H1750, DD-L8 PyNite tam çerçeve + kritik detay FEA (bilezik, orta ek, lama uçları) GEÇER çıkınca açılır. Etiket değeri hâlâ bisection ile en çok 750 kg (§13); yük düşürmek H1750'yi açmak için kullanılmaz (kapasite analizi §5: belirleyici LC-K forklift/sürtme yükten bağımsız; Deniz 12-09 500/750 karşılaştırmasıyla doğrular).
3. 1000 kg kapsam dışı (dorse ağırlık sınırı, kapasite analizi).

### 22.5 DD-L8 konsepti — tanım (ön tasarım, ONAYSIZ)
Kaynak: Deniz `dis_dikme_fizibilite.md` §5 (S4 öneri). Parça ağacı ve arayüzler: `docs/arayuzler.md` a2.5 §6.
| Kalem | Değer | Durum |
|---|---|---|
| Dikme | Tek parça köşe L 80×80×8 (EN 10056-1, S355 ya da S350GD eşdeğeri; Elif), köşeyi dıştan sarar; kısa uç kanadı x −11…−3, uzun kenar kanadı y −9…−1; ayak zemine basar | Kaba S_b 3,70 / 3,95 / 3,74 (H1000/1500/1750), PyNite tam çerçeve 12-09 (Deniz) |
| Yükseklik ayarı | SD-DD-04 oturak bileziği L'nin kısa uç kanadında kayar; 2 × Ø10 pim (eksen x), 125 mm adım, renk kodlu delikler (§9.4) | Kademe deliği e1/p1 kuralı §13 (Deniz) |
| Katlanma | SD-DD-03 orta katlanma eki (yarım bindirme + gömme pim); katlı en uzun hedef **≤ 1100 mm** (TAHMİN ≈ 1060) | Detay ve FEA yok (risk, §22.7) |
| Stabilite | İki yüzde X çekme laması: kısa uç SD-XL-01 40×3, uzun kenar SD-XL-02 30×3 (iki üniteyi bağlar); H'ye göre renk kodlu lama deliği | Çekme S 3,38 / 3,03 (H1750, kaba) |
| Üst bağlantı | Kısa uç üst kiriş SD-UB-01; uzun kenar basma çubuğu SD-UB-02 (L60×40×4, 2 × 600 + SD-UB-03 orta ek) | UB-01 15×80×2 x bütçesini (14) aşıyor → açık (Emre) |
| Ankraj | SD-DD-06 köşe kavrama/ayak; çekme ≥ **22,2 kN**/köşe (v1.11a, K-61: K-60 bilezik düzeninde LC-K4 H1750 kalkma 11,1 kN × 2, Deniz 12-09; §16'nın 19,2 kN'u DD-L8 için yetmez) | Konsept yok |
| Malzeme/yüzey | L 8 mm Sendzimir değil → parça galvanizi EN ISO 1461 (§13.7-3 yasağı yalnız teleskop borular içindi) | Elif |

### 22.6 "Tüm elemanlar teleskopik" ilkesinden sapma — **[SAMİ KARARI]** (K-57)
CLAUDE.md ürün tanımı: "Tüm elemanlar teleskopik … perfore kare teleskopik boru". DD-L8'de dikme **teleskopik değildir** (tek parça L + kayar bilezik), X ve kollar **lama**dır (kare boru değil).
- Gerekçe: 19 / 13 mm (ve tasarım 14 / 9) zarfında iç içe iki kat ≥ 2t + 1 mm yer ister; t ≤ 4,5 → L kanadı sınıf 4 (ρ 0,44–0,56), etkin S_b 1,0–1,4 (Deniz 12-07, 15/10 zarfında). **Deniz 12-09 sonucu (`analiz/ddl8_teleskop.py`, kapalı form):** tasarım zarfında (16/11, t ≤ 5) iç içe L bütün seçeneklerde **RED** (en iyi L100×5: S_b 2,30 / 2,06 / 1,92 / 1,83, H1000…H1750). Mutlak 13 mm sınırında, yerleştirme payı 0 ile L100×6: 3,71 / 3,32 / 3,09 / **2,94** → H1500'e kadar kaba geçer, H1750 RED; ρ 0,79 (sınıf 4); 19,4 kg/dikme (DD-L8'den hafif değil), katlı boy kazancı yok. → Seçenek (2) teknik olarak yalnız ≤ H1500 ve sıfır payla mümkün; Baş Mühendis önerisi (1)/(3) güçlendi.
- Seçenekler (Sami): **(1) Sapmayı kabul et** — DD-L8 teleskopsuz; bedeli katlı ≈ 150 L (paket B 71,3 L), katlı boy orta ekle ≈ 1060. **(2) Teleskopu koru** — yalnız 12-09 kontrolü GEÇER çıkarsa ve FEA + test ile; tasarım zarfı 14/9 yerine 19/13 mutlak sınıra yaklaşır (yerleştirme payı ≈ 0). **(3) Melez** — dikme teleskopsuz, X/kol teleskopik olmayan lama; kompaktlık katlama ile kazanılır (orta ek). Baş Mühendis önerisi: (1) ya da (3) (güvenlik > kompaktlık, CLAUDE.md sırası); karar Sami'nin.

### 22.7 Açık riskler ve iş listesi (12-09…)
1. Forklift yüzü: dikme ve lamalar çatal arabasının önünde (LC-K1a payı %23, kaba); LC-K1c sert çarpma için koruma yok → Deniz/Zeynep.
2. 14 / 9 mm içinde bağlantılar: orta ek (M ≈ 0,5 kN·m, Deniz), lama uç dilleri, bilezik pimi → CalculiX FEA (Deniz, araçlar kurulu).
3. Kısa uç üst kiriş zarf ihlali (15 > 14) → Emre seçenek.
4. LC-F2 komşu boşluk 8 mm ile yeniden (Deniz).
5. Kavrama konsepti ve ≥ 19,2 kN (Emre/Deniz, sonraki gece).
6. Galvaniz, −25 °C çentik tokluğu (L 8 mm, S355J2 önerisi TAHMİN) → Elif.
7. Kurulum adımları, lama yanlış takma poka-yoke, ≤ 25 kg modül tutma yerleri → Zeynep.

### 22.8 v1.12 — Varsayılan kararlar (Sami onayı bekliyor, K-64; 2026-12-10)
Sami'nin rapor-2026-12-09 karar maddeleri cevapsız kaldı. Tasarım durmasın diye Baş Mühendis önerileri **varsayılan** olarak uygulanır; Sami farklı seçerse bu madde geri alınır ve etkilenen parçalar (SD-XL, SD-DD-04 delik kolonu, SD-DD-03) yeniden çizilir.
| # | Konu | Varsayılan (★) | Sonuç (bağlayıcı, onaya kadar) |
|---|---|---|---|
| 1 | §22.6 teleskop sapması (K-57) | **(1) Sapma kabul** | DD-L8 dikme teleskopsuz L80×80×8 + SD-DD-04 kayar bilezik; X ve kollar lama. "Tüm elemanlar teleskopik" (CLAUDE.md) DD-L8 için geçerli değil |
| 2 | Yükseklik kademesi / lama takımı | **4 kademe: H1000 / H1250 / H1500 / H1750** (250 mm adım) | Ünite başına 4 renk kodlu yarım lama takımı (SD-XL-01/02, takım başına 4 yarım × 2 yüz); bilezik delik kolonu yalnız 4 konum (ara H1125/1375/1625 deliksiz → poka-yoke: takıma uymayan kademe yok). Renkler §9.4 sırasıyla; etiket tablosu 4 satır. v0 etiketi §22.4-2 aynen (H1000–H1500 750 kg; H1750 FEA sonrası) |
| 3 | Kompaktlık | **Katlı en uzun ≤ 1150 mm** | §22.5 "≤ 1100" yerine ≤ 1150; DL-4 kuralı (orta ek üst kenarı en alçak bilezik alt kenarının ≥ 10 mm altı) korunur. Katlı hacim hedefi ayrıca yok, skor tablosunda ölçülür |

## 23. § v1.13 — Sami kararları 2026-12-10 (canlı): senkron teleskopik mekanizma, ünite ≤ 25 kg, "tık" kilit, sık kademe; konsept değerlendirme ölçütleri (TASLAK, 2026-12-11)
Kaynak: `docs/kararlar.md` 2026-12-10 dört [SAMİ, canlı] satırı (**bağlayıcı**); `docs/vardiya-notu.md` 12-10 sabah. Karar kayıtları K-72…K-77. Çelişkide **§23 > §22 > §21**. Durum: taslak, ONAYSIZ (CLAUDE.md kural 2). Konsept çalışması: `docs/konsept-senkron.md`.

### 23.1 Bu sürümle geçersiz olanlar
| Madde | Eski | Yeni | Gerekçe |
|---|---|---|---|
| §22.6 / K-57 / §22.8-1 (K-64 (1)) | Dikme teleskopsuz, X/kol lama (sapma kabul) | **Geri alındı.** Ünitedeki bütün elemanlar (dikmeler, X, kollar) boy değiştirir ve tek mekanizma gibi birlikte hareket eder (23.2) | Sami 2026-12-10 (1) |
| §22.8-2 (K-64 (2)) | 4 kademe H1000/1250/1500/1750 + renk kodlu lama takımı | **Geri alındı.** Sık kademe (23.4), H'ye özgü takım parçası yok | Sami 2026-12-10 (4) |
| §22.3-1/-2 (S-a, K-54) | Elle taşınan her parça ≤ 25 kg; ünite toplamı şart değil | **Ünite TOPLAMI ≤ 25 kg** (set = 2 ünite), tek personel kurar (23.3) | Sami 2026-12-10 (2) |
| Pim kademe kilidi (§9.4, §13 kademe pimi, §22.5 bilezik pimi) | Elle takılan pim | **Ayrı pim işlemi yok:** yaylı mandal açarken kendiliğinden kilitlenir, kapatırken bas-tut-indir (23.5) | Sami 2026-12-10 (3) |
| DD-L8 detay işleri (orta ek, K-67 rev 2, SD-DD-02 resmi) | 12-11 iş listesi | **BEKLEMEDE** (konsept seçimine kadar). DD-L8 v0.2b sonuçları referans olarak kalır | Ar-Ge Lideri 12-10 |
Değişmeyenler: §22.2 dorse zarfı (mutlak 19/13, tasarım 16/11 — K-59/K-65) ve yük zarfı (tam ayak izi, z 0…H − 20); §22.4 nominal 750 kg, hedef H1000–H1750; §13 yöntemi (S_y ≥ 2,0, S_b ≥ 3,0); ankraj ihtiyacı (≥ 22,2 kN/köşe, K-61; konsepte göre yeniden hesaplanır). **Bu şartların hepsi birlikte sağlanamayabilir → 23.8.**

### 23.2 Senkron hareket (bağlayıcı, Sami (1))
1. Ünitenin **tek bir tutma noktasından** (ya da tek taraftan) yukarı çekilmesi bütün boy değiştiren elemanları (iki dikme, X'ler, kollar) eş zamanlı uzatır/kısaltır; personel ikinci bir noktaya gitmeden ünite her kademede dengeli durur.
2. Senkron şartı ölçüsü: hareketin herhangi bir anında iki dikme üst noktası arasındaki yükseklik farkı **Δz ≤ 10 mm** (TAHMİN, bir kademe adımının %20'si; 23.4) ve mekanizma sıkışmaz (sürtünme/kama: sıkışma açısı Deniz/Emre kontrol eder).
3. Senkronu sağlayan zincir (üst traverse, makas, kremayer–mil, halat) kademe kilidi devrede değilken bile tek ünitenin bir yanının çökmesine izin vermez (yük yokken).
4. Yük **yalnız kilitli kademede** alınır; mekanizma (traverse, mil, halat, kremayer) yük yolunda değilse kütle hesabında "yalnız hareket" elemanı olarak boyutlandırılır, yük yolundaysa §13'e tabidir.
5. Elle kaldırma kuvveti (yüksüz ünite, açarken): **≤ 250 N** tek el / ≤ 400 N iki el (TAHMİN; ISO 11228-2 DOĞRULANMADI → Ayşe). Gerekirse yay/gaz yayı dengeleme (referans: Doleco ConnectedDeck yüksüz < 10 lb ≈ 44 N çekme, `docs/konsept-senkron.md` §1).

### 23.3 Kütle ve tek kişi kurulum (bağlayıcı, Sami (2))
1. **Ünite toplam kütlesi ≤ 25,0 kg** (CAD ölçümü + %5 belirsizlik payı → CAD hedefi ≤ 23,8 kg). Set = 2 ünite + bağlantı elemanları (bağlantı elemanları ayrıysa her biri ≤ 5 kg, TAHMİN).
2. Tek personel: kurulum ve sökümde ikinci kişi ya da alet yok; katlı ünitede iki tutma yeri, kaldırma yüksekliği diz–bel arası.
3. 25 kg ideal koşul tavanıdır (HSE/ISO 11228-1 bilgisi `docs/agirlik-karar-paketi.md`, DOĞRULANMADI); tercihen ≤ 20 kg skorda artı puan.

### 23.4 Kademe (bağlayıcı, Sami (4))
1. Yükseklik aralığı H1000…H1750 sürekli kademeli. **Kademe: pencere adımı 40 mm, iki sıra yarım adım (20 mm) kaydırılmış → efektif 20 mm adım (38 kademe; K-79, K-74'ün 50 mm'si yerine).** Gerekçe Deniz 12-11: Al t3 pencere köprüsü p ≥ 2,2·h_w ve kaçırma (tek diş) S ≥ 2 → p ≥ 40; p 25 tek sırada kaçırmada S 1,33 RED; p 50'de kayma φ 5,6 (kaza K3b mertebesi), p ≤ 15'te K3a zarfında. Önceki taslak metin: "hedef 50 mm" — referans çift katlı dorse sistemleri 25–25,4 mm (`docs/konsept-senkron.md` §1). 25 mm ancak delik köprüsü EN 1993-1-8 p1 ≥ 2,2·d0 ve yuva ezilmesi sağlanırsa (iki mandal yarım adım kaydırmalı "vernier" seçeneği).
2. Etiket: her kademe için en büyük yük (§13 bisection) — kademe çok olduğundan etiket **bant** halinde (ör. H1000–H1500 750 kg, H1550–H1750 x kg); renk kodu bant başına (§9.4 yeniden tanımlanır, Zeynep).
3. Kademe yuvası/deliği ile yük kenarı: yuva profili perfore olabilir; perforasyon yerel burkulmada ρ'ya dahil edilir (Deniz).

### 23.5 "Tık" kilit — mandal (bağlayıcı, Sami (3)) ve poka-yoke
1. **Açarken:** yaylı mandal her kademede kendiliğinden yuvaya girer (sesli/hissedilir "tık"); ara kademeleri kam yüzüyle atlar (referans: US11208028 döner mandal parmağı).
2. **Kapatırken:** mandal kolu basılı tutulur, ünite indirilir; kol bırakılınca bir sonraki kademede yine kilitlenir (ölü adam prensibi — düşmeye karşı).
3. **Yük altında açılamaz:** yük yüzü yuva kenarına dik ya da 3–5° ters açılı; yük mandalı kapanma yönüne iter. Mandal kolu yük altında ≥ 50 N ile basılsa bile dil çıkmaz (TAHMİN, test T-23.1).
4. **Mandal sayısı ve senkron:** ya her dikmede bir mandal (iki mandal aynı kademede değilse yük alınamaz: kademe göstergesi/renk penceresi), ya da senkron zincirde tek mandal (mil/traverse kilitlenir; bu durumda senkron zincir yük yolundadır → §13).
5. Yay: −25 °C'de çalışır, galvaniz kalınlığında sıkışmaz; yay kırılırsa mandal ağırlıkla kapanma yönünde kalır (fail-safe, TAHMİN geometri).
6. Eldivenle tek el; mandal kolu tasarım zarfının içinde (§22.2-3).
7. Diş/dil emniyeti: §13 S_y ≥ 2,0 (statik φ dahil) ve LC-K (eğik bırakma, düşürme) kaza S ≥ 1; dil kesiti, yuva ezilmesi ve köprüsü Deniz hesabı.
9. **Diş (K-79, Deniz 12-11):** köşe yükü K3a 11,4 kN, kaçırma (traversli çiftte bir diş oturmamış) 18,1 kN → çelik **blok diş C45 QT ≥ 22 × 10 mm** (S 2,31); diş tipi **yaylı sürgü** (K-80: döner kanca yan zarfı 19,7 mm'ye taşıyor), kılavuz ≥ 33 mm, karşı yüz sürgüleri bağımsız yaylı, kademe gösterge penceresi; yaprak yay dil RED (20×2,5 / 20×4: S 0,34 / 0,86) → yay yalnız itici. Yük Al cidara değil **çelik yuva bileziğine** (t3, 0,15–0,25 kg/eklem) verilir. Köşede **4 diş gövdesi**: sıra A ±y yüzleri (z 0/40/80…), sıra B ±x yüzleri (20 mm kaydırılmış); her konumda aynı sıranın **karşı iki yüzündeki 2 diş** taşır. Aynı sırada ardışık iki diş yasak (tolerans → tek diş taşır).
10. **Boy kilidi X ve kollarda da şart:** serbest kayan (mandalsız) X RED (oran 0,09, λ 1,3; Deniz 12-11) → X ve kollar her kademede kilitli; kollar dikme düğümlerinde üçgen kapanır, X kesişimi pimli.
8. Forklift yukarı itmesi (çatal üst palete altından vurursa) mandalı açmaz ve ünite yukarı kaçmaz (referans: Doleco "forklift upward adjustment" kilidi).

### 23.6 Kompaktlık ve zarf (değişmedi, bu konsepte uygulanışı)
0. **Uzun kenar düzlemi (K-78):** yan zarf 11 mm bandında yalnız çekme lamaları (iki kayan lama + mandal, ≤ 11 mm yığın); basınç alan bağlantı yalnız üst bantta z ≥ H − 20 (Deniz: K4x'te ≈ 4 kN basınç → Al ▭100×20×2,5 tek parça; ▭50×15 / ▭40×20 RED). Kısa uç X: dikme uçta dışarıdaysa □ Al (uç bandında), köşe içindeyse lama (16 mm bantta, çekme; 30×4).
1. Katlı en uzun ≤ 1150 mm (K-64 (3) — Sami onayı beklenirken korunur); katlı hacim ölçülür.
2. Dorse zarfı §22.2 (tasarım uç 16 / yan 11, mutlak 19/13); yük zarfı tam ayak izi z 0…H − 20 (§22.2-4). Mekanizma parçaları da bu zarflara tabidir (kurulum anı dahil).

### 23.7 Konsept değerlendirme ölçütleri (bu gece ve sonrası)
Önce **kapı** (biri RED → konsept elenir ya da 23.8'deki bir esneme gerektirir), sonra CLAUDE.md öncelik sırasıyla **skor**.
| # | Kapı ölçütü | Eşik | Ölçen |
|---|---|---|---|
| K1 | Burkulma H1750 750 kg (§13, LC-K dahil) | S_b ≥ 3,0 (her kademe) | Deniz |
| K2 | Akma / detay (mandal dili, yuva, mafsal) | S_y ≥ 2,0; kaza S ≥ 1 | Deniz |
| K3 | Ünite toplam kütlesi | ≤ 25,0 kg | Emre CAD (Deniz kaba) |
| K4 | Dorse zarfı | uç ≤ 16 / yan ≤ 11 (tasarım), ≤ 19/13 mutlak | Emre |
| K5 | Yük zarfı | ayak izi içinde z 0…H − 20 boş | Emre |
| K6 | Senkron | tek noktadan hareket, Δz ≤ 10 mm, sıkışma yok | Emre (kinematik) |
| K7 | Kilit | ayrı pim işlemi yok; açarken otomatik; yük altında açılmaz | Emre/Zeynep |

| # | Skor ölçütü (öncelik sırası) | Birim | Not |
|---|---|---|---|
| S1 | Güvenlik payı | min(S_b/3, S_y/2) | 1,0 = sınır |
| S2 | Kompaktlık | katlı L, katlı en uzun mm | ≤ 1150 kapı değil hedef |
| S3 | Hafiflik | ünite kg | ≤ 20 artı |
| S4 | Kurulum | adım sayısı (tek kişi), kaldırma kuvveti N, poka-yoke (yanlış kademe/yarım kilit mümkün mü) | 23.2-5, 23.5-4 |
| S5 | Basitlik | parça sayısı, çeşit, hareketli eklem, yay sayısı | |
| S6 | Üretilebilirlik | standart profil, kaba €/set (TAHMİN) | |
| S7 | Kademe | adım mm, kademe sayısı | 50 hedef |

### 23.8 Açık çelişki (sayısal, ayrıntı `docs/konsept-senkron.md` §4) — **[SAMİ KARARI]**
Mevcut verilerle (Deniz 12-09 `analiz/sonuclar/ddl8_teleskop.json`; v1.2/paket B kütleleri) **teleskop + dış zarf 16/11 + kenara kadar yük + 750 kg + S_b ≥ 3,0 + ünite ≤ 25 kg birlikte sağlanamaz**: tasarım zarfında en iyi iç içe L (L100×5) S_b 2,30 / 2,06 / 1,92 / 1,83 (H1000…H1750) — **H düşürmek de yetmez**; aynı dikme çifti 2 × 16,2 = 32,4 kg (yalnız dikmeler > 25). Seçenekler §4–§5'te; karar Sami'nin (K-77).

### 23.9 v1.14 — SK-a İÇ referans konsepti için kesinleştirme (TASLAK, 2026-12-12; K-82)
Durum: Sami'den 12-11 rapor kararlarına (K-77 yerleşim, Al 6082-T6, 20 mm kademe) cevap yok → **K-81 varsayılanı SK-a İÇ sürer; bu bölümdeki [SAMİ ONAYI BEKLİYOR] maddeleri Sami onaylayana kadar geçicidir.** Parça ağacı ve toleranslar `docs/arayuzler.md` a2.7 §7 (SD-SK-*). Çelişkide 23.9 > 23.1–23.8.
1. **Referans konsept:** SK-a üst traversli senkron teleskop, dikmeler köşe içinde (İÇ; K-77 seçenek 2). Senkron elemanı = iç dikmeleri tepeden bağlayan rijit travers SD-SK-TR-01 (z H−20…H; §23.2). **[SAMİ ONAYI BEKLİYOR]**
2. **Malzeme:** dikme, travers ve yatay kol **EN AW-6082-T6** (çelik ≤ 25 kg ile mümkün değil, §23.8). **[SAMİ ONAYI BEKLİYOR]** Şartlar: (a) diş yükü Al cidara verilmez, çelik bilezik SD-SK-DK-03'e verilir (§23.5-9); (b) çelik–Al temaslarında galvanik ayrım (izolasyon pulu/kaplama) — yöntem Elif; (c) Al kaynakta HAZ dayanım düşüşü hesaba girer (kaynaklı bölgede alt sınır 21,3–25,8 kg, Deniz 12-11); (d) Al ince et çarpma/ezilme LC-K1c ayrıca kontrol (Deniz); (e) −25 °C: Al'de sünek–gevrek geçişi yok (Elif teyit), yaylar ve C45 sürgü −25 °C'de çentik tokluğu kontrol (Elif).
3. **Kademe (K-79, bağlayıcı):** iç boruda iki sıra pencere 24 × 12, sıra içi adım **40 ±0,1**, sıralar arası kaydırma **20 ±0,1** → efektif 20 mm, **38 kademe H1010…H1750** (K-82: H1750 hedefi ızgaranın üst ucu; H1000 yerine H1010 — fark +10 mm, etiket "H1010" yazar). **[SAMİ ONAYI BEKLİYOR]: 20 mm kademe.** İÇ'te 4 sürgünün dördü ±x yüzlerinde (sıra A ekseninden −13, sıra B +13); her kademede aynı sıranın karşı iki yüzündeki 2 sürgü taşır; aynı sırada ardışık iki diş tasarımda yasak.
4. **Sürgü mandal (K-80, bağlayıcı) — SD-SK-MN-00:** (a) sürgü C45 QT, kesit 22 × 16, burun yük yüksekliği 10 (≤ 11,8 < pencere 12); (b) alt yüz pahlı (açarken "tık", ara kademeleri iter geçer); (c) yük yüzü sürgü eksenine dik, 0…3° ters açı (yük kapatma yönüne iter; yük altında ≥ 50 N bowden çekişiyle açılmaz, T-23.1); (d) **yük yolu (K-83):** burun üstü → çelik bilezik pencere alt kenarı (22 × 3, sürgüye 0,2 boşluk); dış Al pencere bilezikten +1/taraf büyük (Al'a temas yok); kılavuz (U t3, bileziğe kaynaklı) yük taşımaz, yalnız yön verir. Kılavuz boyu: +x (palet içi) yüzünde ≥ 33; −x (uç bandı) yüzünde kilitliyken **toplam yatak boyu (bilezik penceresi + kılavuz) ≥ 11** ve devrilme/sıkışma kontrolü GEÇER (Deniz; RED ise 4 sürgü palet içi komşu yüzlere, köşe kolonu ≈ 120). Sürgü 22 h11 / kılavuz 22,5 +0,2/0; (e) **strok 5** (K-83): kilitli burun ucu bilezik dış yüzünden 10,5 (iç boru iç yüzünden içeri ≤ 1), geri çekik 5,5 (iç boru dış yüzüne pay ≥ 0,75, boşluk min 0,25 ile). Her sürgüde bağımsız basma yayı (tek yay kırılması iki dişi birden bırakmaz). Sürgü yatay çalıştığından yay kırılırsa kendiliğinden kapalı kalmaz: fail-safe çözümü **açık madde 23.9-8(b)**; (f) bas-tut-indir: tek bowden SD-SK-MN-06 dört sürgüyü birlikte ≥ 7 mm çeker, bırakınca yay iter (ölü adam); (g) kademe gösterge penceresi SD-SK-ET-01 (iki dikmede de aynı kademe görünür); (h) emniyet: sürgü eğilme/kesme ve kılavuz ezilmesi S_y ≥ 2,0 (K3a 11,4 kN/köşe), kaçırma 18,1 kN'de kaza S ≥ 1 — Deniz 12-12; pencere köprüsü (Al t3) CalculiX — Deniz 12-12.
5. **Yük zarfı İÇ yerleşimde — AÇIK MADDE:** köşe kolonu (dikme + bilezik + sürgü/kılavuz) ayak izinde x 0…e_k, y 0…e_k (her köşe; R3 □65'te e_k = 80 mm, ihlal 5,15 L/ünite). R4 □75 + bilezik t3 ile e_k ≈ 85–90 (TAHMİN; Emre ölçer). Sonuç: dikdörtgen alt yük ya **boyda 1200 − 2·e_k ≈ 1020–1040 (ende 800)** ya da **ende 800 − 2·e_k ≈ 620–640 (boyda 1200)**; 12-11'deki "boyda 1060 / ende 660" □65 cep 70 içindir. Yük zarfı §22.2-4 (tam ayak izi) İÇ'te **sağlanmaz** — bu, K-77 seçenek 2'nin bilinen bedelidir; Sami onayıyla kabul edilir **[SAMİ ONAYI BEKLİYOR]**. Etiket metni: "alt yük ≤ 1020 × 800 ya da ≤ 1200 × 620 (köşe kolonları serbest)" (değer Emre R4 sonrası kesinleşir).
6. **Dikme kesiti (geçici, Deniz 12-11 önerisi):** dış □75×3 / iç □68×3 Al (boşluk 0,5/taraf; arayüz SK-1), H1750 bindirme ≥ 160. Kesinleşme: Deniz R4 çerçeve S_b ≥ 3,0 (her kademe, gerçek boşlukla δ_max, §20.3) ve LC-K. Al profil standardı (EN 755-2/-9) ve köşe radyüsü Elif/Emre.
7. **Kütle:** ünite ≤ 25,0 kg (CAD ≤ 23,8). R3 16,13 kg + eksik kalemler (bowden, yay, cıvata, ankraj, kaynak) +2–3 kg TAHMİN + □75 artışı ≈ +0,8 kg TAHMİN → ≈ 19–20 kg; Emre R4 ölçer.
4a. **K-84 (Deniz 12-12):** kaçırma-1 (bağımsız çiftin biri oturmamış, 11,4 kN tek sürgüde) **olası → S ≥ 2**; çift arıza (18,1 kN) **kaza → S ≥ 1**. Bilezik **t4**; iç boru pencere **24 × 11,5** (+0,2/0), burun yük yüksekliği 10, burun üstü ≤ 11,3; −x kılavuz üst parçası t ≥ 12 ya da dolu blok, sürgü–kılavuz boşluğu ≤ 1,5; bilezik → Al dikme bağlantısı ≥ 22,8 kN/köşe. Aynı yüzde iki sütun düzeni (İÇ ±x) çift arızada Al köprü 0,98 → yeniden koşu AÇIK.
4b. **K-85 (K-86 ile kesin):** iç dikme **□68×4** (6. maddedeki □68×3'ün yerine geçer); 4 sürgü ±x yüzlerinde, aynı yüzde iki sütun; kilitli burun s 12,5 / geri çekik 7,5 (s = bilezik dış yüzünden), strok 5. Kütle ≈ +1,4 kg/ünite (TAHMİN).
4c. **K-86:** K-85 FEA ile kesinleşti (□68×4: kaçırma-1 2,96 / çift arıza 1,87). Pencere köprüsü ölçütü: yırtılma S ≥ 2 (olası) / ≥ 1 (kaza) + olası durumda gövde elastik vM p99 ≥ 1,0. Sütunlar dikme ekseninden **±14 ±0,1** (ara şerit 4 mm). Test T-M1 köprü çekme.
4d. **K-87 (Emre R4):** sütunlar **±15 ±0,1** (4c'deki ±14'ün yerine; Deniz teyidi bekliyor); bırakma tetiği SD-SK-MN-08 (TR-03 iptal). Ünite R4 CAD **21,31 kg** ≤ 23,8 ✓ (7. maddedeki tahminin yerine). Zarf 16,0 / 10,5 ✓. **Katlı en uzun 1171 > 1150** (taban pençesi SD-SK-AY-01) → çapraz kol alt düğümü z 18 (Deniz S_b) ya da döner pençe.
4e. **K-88 (Deniz):** ±15 GEÇER (2,89 / 1,82); çapraz kol alt düğümü z 18, bindirme ≈ 141; R4 çerçeve H1750 **S_b 3,22** (yatay kol ofseti düzeltmesiyle yeniden koşu, `analiz/sonuclar/ska_r4.md`; travers K4x belirleyici, pay %7), S_y 3,83, λ 13,9. **Risk:** 6082-T6 f_o %10 düşük çıkarsa S_b ≈ 2,9 (TAHMİN) → Elif malzeme doğrulaması kritik → K1/K2 kapısı GEÇER (CalculiX + PyNite; ONAYSIZ, Ayşe denetimi bekliyor). Katlı (Emre R4, z 18): **172 × 820,5 × 1149,4 = 162,2 L, en uzun 1149,4 ≤ 1150 ✓**; ünite **21,45 kg**.
4f. **K-89 (inceleme İ-68):** sürgü kilitli burun ucu **s 11,5**, geri çekik **s 6,5**, strok 5 (4b'deki 12,5 / 7,5'in yerine); pay ≥ 0,75 (boşluk min 0,25). Kaynaklı bilezik grubu EN ISO 1461 sıcak daldırma izinli; yük yatağı 22,2 × 16,2 +0,1/0 **galvaniz sonrası** ölçü.
8. **Açık maddeler (12-12…):** (a) bilezik ↔ Al dış dikme bağlantısı (perçin/cıvata; 18,1 kN geçer) — Deniz/Elif; (b) sürgü fail-safe (yay kırılması) — Emre/Zeynep öneri; (c) X boy kilidi (serbest X RED) — Emre; (d) ankraj ≥ 22,2 kN/köşe İÇ'e göre yeniden — Deniz; (e) yatay kol tek parça (teleskopsuz, H'den bağımsız) — Sami'ye bilgi (§23.1 "bütün elemanlar boy değiştirir" ile ilişkisi: kol boyu H ile değişmez, yalnız katlanır) **[SAMİ ONAYI BEKLİYOR]**; (f) etiket bantları (§23.4-2) Deniz bisection sonrası.

## Değişiklik geçmişi
| Sürüm | Tarih | Değişiklik |
|---|---|---|
| v1.14 | 2026-12-12 | §23.9 (TASLAK, K-82): SK-a İÇ referans (K-81 varsayılanı); Al 6082-T6 ve şartları; kademe 40/20 → 38 kademe H1010…H1750; sürgü mandal şartları (K-80, K-83: yük bilezik pencere alt kenarına, kılavuz +x ≥ 33 / −x yatak ≥ 11, strok 5, h11/+0,2, bağımsız yay, bas-tut bowden); İÇ yük zarfı açık maddesi (boyda ≈ 1020–1040 ya da ende ≈ 620–640); dikme □75×3/□68×3 geçici; kütle tahmini; açık maddeler. Sami onayı bekliyor (K-77, Al, 20 mm). Kerem Yıldız. |
| v1.13 | 2026-12-11 | Bölüm 23 (TASLAK, K-72…K-77): Sami 2026-12-10 kararları — senkron teleskop (K-57/K-64 (1)(2) geri alındı), ünite TOPLAMI ≤ 25 kg (S-a/K-54 değişti), "tık" yaylı mandal (ayrı pim yok), sık kademe 50 mm hedefi; mandal emniyeti/poka-yoke şartları; konsept kapı ve skor ölçütleri; açık çelişki §23.8 [SAMİ KARARI]. Kerem Yıldız. |
| v1.12 | 2026-12-10 | §22.8 (K-64): Sami kararları cevapsız → varsayılan: teleskop yok (§22.6 seçenek 1), 4 kademe lama takımı H1000/1250/1500/1750 + 4 konumlu bilezik delik kolonu, katlı en uzun ≤ 1150 mm. Sami onayı bekliyor. Kerem Yıldız. |
| v1.11 | 2026-12-09 | Bölüm 22 (Sami kararları S-a/S-b/S-c, K-53…K-57): 12 kg ünite şartı kalktı → elle taşınan her parça ≤ 25 kg (ağırlık skor tablosunda ticari ölçüt); dorse zarfı mutlak uçta ≤ 19 / yanda ≤ 13 mm (33 set / 66 palet), tasarım zarfı 14 / 9 (yerleştirme payı 112 / 26 mm); yük zarfı tam ayak izi z 0…H − 20; §21.1-1, 21.1-3, 21.2 hedefleri, 21.5 ve K-52 kapandı; iç köşe elendi, paket B dikme/X/kol arşiv; nominal 750 kg hedef H1000–H1750, v0 etiketi H1000–H1500; DD-L8 tanımı; "tüm elemanlar teleskopik" sapması [SAMİ KARARI]; açık riskler. Kerem Yıldız. |
| v1.10a | 2026-12-08 | §21.5: Sami cevabı (alt yük kenara kadar) → iç köşe dikme kenara kadar yükle çakışır; karar maddesi (i) iç köşe / (ii) ince dış dikme DD-L8 / (iii) melez; K-52 dikme resim seti Sami kararına kadar çizilmez. §21.6: S-21.4 kurulum anı zarfı 752 mm; kurulum sırası A pençe → B açılır → B pençe (K-49), T-14.1b; kol erişimi ≤ 1,60 m hedefi (öneri); hareket boşluğu ≥ 3 mm, XC-03 ve iç boru taban pahı (K-50, K-51). Kerem Yıldız. |
| v1.10 | 2026-12-07 | Bölüm 21 (Sami kararı 2026-12-07, K-48): ayak izi ≤ 10 mm kuralı bağlayıcı (≤ 8 mm kalemler korunur); dış dikme kapalı (uç başına ≤ 19,1 mm, ≥ 40 mm → 33 → 30 palet yeri); alt palet yük zarfı tanımı (z 0…H − 20) ve hedefler (öneri, Sami onayına: köşe izi ≤ 80 × 80, uzun kenar şeridi v0 ≤ 45 / v1 ≤ 25, kısa uç v0 ≤ 125 / v1 ≤ 80; serbest dikdörtgen şu an ≈ 950 × 666 %65,9 → v0 %70,3 → v1 %81,3); ölçüm yöntemi ve skor tablosu ölçütü önerisi; ince köşe kavrama fizibilitesi (≥ 19,2 kN); açık soru: alt yük kenara kadar mı. Kerem Yıldız. |
| v1.9 | 2026-12-07 | Bölüm 20: v0 şartlı dondurma, kovan □72×3, B e_y 52, X A/B varyantı, KL-01 U t2,5, katlı y 224; gerçek δ_max kuralı; geçici etiket H1000–H1500 750 kg, H1625/H1750 kullanılmaz; bindirme sınırlayıcı (açık). Kerem Yıldız. |
| v1.8 | 2026-12-06 | Bölüm 19: paket B (dış □70×2,5, iç □63,4×2,5, kovan □70×2,5 L42 şartlı, X iç □38×3,0, X üst dil uç A 42 / B 51, alt e_y 65, X uç pimi yatak kuralı, KL-01 düğüm manşonu); yük etiketi tablosu (H1000–H1625 750 kg, H1750 250 kg, geçici); basınç sınıfı göreli eşik; analiz kesit kaynağı kuralı; malzeme yazımı. §9.4-1 → §19.2. Kerem Yıldız. |
| v1.7 | 2026-12-05 | Bölüm 18: iç boru □64,5×2,5 (min boşluk ≥ 0,5), H1500–H1750 750 kg etiketi askıda, X/bacak pimi Ø12, X alt burcu ortalı, pençe 19,2 kN korunur, R-22. Kerem Yıldız. |
| v1.6 | 2026-12-04 | Bölüm 17: gerçek pim geometrisiyle hesap (R-15), t_cor kuralı, b0 = 76; sökülebilir kol, H'ye özgü X/bacak delikleri, başlık duvarı −5/−8, rev C halka z 3, teleskop mastarı; katlı ölçü ≈ 1063 (§8 Sami kararı). Kerem Yıldız. |
| v1.5 | 2026-12-03 | Bölüm 16: pençe ≥ 19,2 kN (Deniz rev B), T-14.6/7 pençe çekme testi, test 6 kapsamına SD-BK-05; rev C halka z 3 koşulu. Kerem Yıldız. |
| v1 | 2026-11-29 | İlk sürüm: V1 topolojisi, yük durumları, tutma şartı, kamyon yüksekliği, katlanmış ölçü seçenekleri, kullanım koşulları |
| v1.1 | 2026-11-29 | V1 analiz bulguları işlendi. EPAL parça ölçüleri (Bölüm 2, kısmen doğrulandı). 6.3 chevron topolojisine göre somutlaştırıldı: köşe başlığı ve tepe kancası (TK1); kalkma kuvveti kabulü 0,3·m·g yerine kanca başına 3,3 kN (el hesabı). Yeni Bölüm 6A: ayak ile alt palet arasındaki bağlantı (AK1–AK5, öneri AK1, alt yükle çakışma şartı). Yeni Bölüm 11: kısa uç üst başlık ve halat X, V4 fikri (≈ −6,9 kg/ünite, TAHMİN). Yeni Bölüm 12: chevron ve kol sayısı, [SAMİ KARARI] K-12 (S1/S2/S3). Açık noktalar A9–A14 eklendi. A9 sonucu: S2 RED, öneri S1 ya da S3. |
| v1.2 | 2026-11-29 | Kalite denetimi (B1–B10, Y3, Y5, T1, C2) ve üretilebilirlik raporu işlendi. Yeni Bölüm 13 (Analiz yöntemi, bağlayıcı): birincil yöntem 2. mertebe + L/200 + n−1 teleskop kırığı (δ_max ile); S_b ≥ 3,0 kusurlu 2. mertebe yük çarpanı olarak tanımlandı ([SAMİ KARARI] K-13.2); dikmede yalnız 125 mm kademe delikleri, e1 ≥ 45 mm, 31,25 mm adım RED (p1 < 2,2·d0); pim kontrolleri P1–P10 (EN 1993-1-8 Tablo 3.4, 3.9, 3.10); pimler S6 (Ø10 + Ø14) ve tutsak pim poka-yoke; h_G(H) koda; LC2u, LC7b, LC8 (parametrik) bu turda; taşımada form kilidi ya da doğrudan bağlama, top-over yasak ([SAMİ KARARI] K-13.6); etiket bisection ile en çok 750 kg; S350GD+Z275 Sendzimir, sıcak daldırma yasak; S550 senaryoları geçersiz. Bölüm 1 ve 3.6 buna göre güncellendi. |
| v1.4 | 2026-12-02 | Bölüm 15: dikme □70/□65×2,0 bazı; dikme pimi Ø16 (P8); kulaklar 3 mm manşonda, krank yasak; T-14.1 yeni tanım (pençe kilitsizken iç boru H1000'den kalkamaz); T-14.6 oturtma/düşürme testi (4 test, φ_K ≤ 3,65); R-8 alt yük kısa uçta ≥ 120 mm geri (§14.3-8), köşelerde ≥ 230; T-14.6 Ayşe planı (6 test); §15.5 v1.3 metin düzeltmeleri. Kerem Yıldız. |
| v1.3 | 2026-11-30 | Bölüm 14: LC3/LC4/LC5/LC6H kaldırıldı; LC-F1 (form kilidi, aparat payı 0,25 g TAHMİN), LC-F2 (≤ 13 mm boşluk kapanması), LC-F3 (destek direği teması 1,84 kN); streç film yapısal değil; kullanım koşulu ve etiket metni (≥ 6 direk, eşit/yüksek palet yanı, yükseklik eşleştirme); LC-K1a–K5 kurulum ve forklift hataları (2,5 kN çarpma, 11 kN eğik bırakma, 30 mm düşürme, 3,7 kN sürtme, kurulum devrilmesi), LC-T koşullu; "olası/kaza" sınıfı [SAMİ KARARI]; tasarım şartları T-14.1–T-14.4. Kerem Yıldız. |
