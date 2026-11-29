# Kurulum Senaryosu — SmartDeck (referans varyant V2)

| Alan | Değer |
|---|---|
| Sürüm | k1.0 (2026-11-30), Zeynep Çelik (endustriyel-tasarim) |
| Referans | V2 v1.2 kesitleri, 34,2 kg/ünite, 21 pim/set (`docs/arayuzler.md` a1.1, `docs/skor-tablosu.md`). Dikme ve ayak V4 ile aynı olduğundan V4'e geçişte yalnız X adımı değişir (§3.3). |
| Durum | **Taslak, denetim bekliyor.** Bütün süreler **TAHMİN**: prototipte kronometreyle ölçülecek (§8). Kullanıcı: 1 depo çalışanı, iş eldiveniyle, aletsiz. Forklift operatörü ayrı ya da aynı kişi olabilir. |

## 1. Akışı belirleyen bulgu: dorse içinde kurulum ve sarma yapılamaz
- Form kilitli yüklemede bir sıra 3 × 800 = 2400 mm, dorse iç genişliği 2480 mm (KAYNAK: şartname §7, DSV). Bir yüze kalan boşluk ≈ (2480 − 2400)/6 ≈ **13 mm**. Ünitelerin bulunduğu 800'lük kısa uçlar ön ve arka sıraya dayanır. Bu yüzden komşular yüklendikten sonra **üniteye erişilemez**.
- Dorse içinde 2,5–2,7 m yüksekliğindeki istifin etrafında dolaşıp streç film sarmak da yan komşu ve tavan nedeniyle mümkün değildir.
- Sonuç: aparat **her durumda rampada (açık zeminde)** alt palete kurulur. İki akış var. Seçim Sami'nin, karar maddesini Kerem yazıyor (K-13.6 yeniden açıldı).
  - **R:** rampada bütün istif kurulur ve sarılır, istif forkliftle bütün olarak dorseye taşınır. Sami'nin "iki palet + aparat birlikte sarılır" tarifine uyar. Ancak serbest istif yanal 0,12–0,17 g'da devriliyor (`docs/devrilme-duyarlilik.md`). Bu nedenle Kerem'in LC-T durumu (0,3 g, TAHMİN) ve taşıma kuralı gerekir.
  - **D:** alt palet ve üzerindeki boş aparat dorseye taşınır, üst palet dorsede konur. Streç film yoktur. Forklift hatası riski en yüksek akış budur: kaldırma ≈ 1,9 m, dar alan, uzak köşe başlıkları görünmez.
- **Sert yerleşim kısıtı (13 mm/yüz):** kullanım konumunda hiçbir parça palet ayak izinden 10 mm'den fazla taşmamalı. Bu kısıt pim başını, L kılıfı (3 mm) ve köşe başlığının huni pahını etkiler (§4). Emre'nin yeni düzeninde pim başı x = 0 dış yüzünde gömme (çıkıntı 5 mm), halka +x tarafında: kısıt sağlanıyor.

## 2. Ön koşullar ve sabit poka-yoke'ler
| Konu | Çözüm | Gerekçe |
|---|---|---|
| Ünitenin hangi köşeye konacağı | Kısa uca **dışarıdan bakınca A dikmesi (L kılıflı) daima SAĞDA** (ünite 2, ünite 1'in 180° döndürülmüşü; iki uçta da aynı kural). L kılıf yanlış köşede palete oturmaz (geometrik). | Koordinat: x = 0 ucunda dışarıdan +x'e bakınca y = 0 sağdadır. Etiket: "A ▶ sağ köşe" piktogramı (§6) |
| Taşıma ağırlığı | V2 34,2 kg > 25 kg (ISO 11228-1 referans kütlesi; NIOSH kaldırma denklemi yük sabiti 23 kg). **Tek kişi taşıyamaz.** Öneri: katlı ünitenin alt ucunda 2 × Ø100 teker (bavul gibi çekilir, +0,6 kg, TAHMİN) ya da 2 kişi. 12 kg hedefi sağlanırsa tek kişi taşır. | Kütle: `analiz/sonuclar/v12_ozet.md` |
| Soğuk (−25 °C) | Tutma yerleri TPU kaplı (B dış yüz tutamağı, köşe başlığı üstü, kam kolu, pim halkası). Soğuk yüzeye temas için EN ISO 13732-3. | şartname §9.1 |
| Kademe | 7 kademe, renk + numara (1 beyaz 1000 … 7 siyah 1750). Kurallar: **4 dikmede de aynı renk görünür**, kolların renk bantları da aynı renktir. | şartname §3.3; Emre aynı RAL/hex ile render ediyor |

## 3. Kurulum adımları

### 3.1 Ortak bölüm: rampada aparatı alt palete kurma (R ve D akışlarında aynı)
Süre (s) TAHMİN. "El" = aynı anda gereken el sayısı. Bütün adımlar 1 kişiyle, eldivenle ve aletsiz yapılır (taşıma hariç, §2).
| # | Adım | Süre | El | Kişi | Eldiven | Hata modu | Önlem (poka-yoke) |
|---|---|---|---|---|---|---|---|
| 1 | Alt palet rampada düz zemine konur (forklift) | 20 | – | op. | – | Eğimli ya da bozuk zemin | Etiket: "düz zemin"; %3 eğim tolere edilir (şartname §9.5) |
| 2 | Ünite 1 getirilir (katlı) | 30 | 2 | 1 (teker) / 2 | ✓ | Sırtı zorlayarak kaldırma, düşürme | Teker + çekme kolu; 12 kg hedefi |
| 3 | Ayaklar kısa uç köşelerine konur, A sağda, L kılıf köşeyi sarar | 10 | 2 | 1 | ✓ | Ters yön (A solda) | L kılıf yanlış köşede oturmaz; "A ▶ sağ" etiketi |
| 4 | **Önce** iki AK1 pençesi kapatılır (pençe çatal açıklığına, kam kolu aşağı) | 15 | 1 | 1 | ✓ | Pençe unutulur ve ankrajsız ünite devrilir (LC7b RED) | Sıra kuralı: pençe kapanmadan B kilidi açılmaz (B'nin kayma kilidi kam kolunun altında kalır, TAHMİN; Emre/Kerem). Kam kapalıyken yeşil bant görünür |
| 5 | B dikmesi y yönünde açılır (A'dan uzağa, 800'e). X makası açılır, açık konum kilidi klik sesiyle oturur | 10 | 2 | 1 | ✓ | Yarım açık kalır | Kilit oturmazsa kırmızı bant görünür. Tutamak B'nin dış yüzünde |
| 6 | Yükseklik: A ve B'de Ø14 pim halkası (+x tarafı, uzun kenardan x ≈ 160–200) bir elle çekilir; öbür el iç boruyu köşe başlığının ÜST yüzünden kaldırır; halka bırakılır, yay pimi deliğe yakalar | 25 | 2 | 1 | ✓ | İki dikme farklı kademede; el başlığın altında sıkışır | Renk + numara; pim çekili kalmaz, bırakınca en fazla 125 mm'de yakalar; tutma yeri yalnız başlık üstü (§5 S2) |
| 7 | X boy pimleri ×2, dikme rengine göre | 16 | 2 | 1 | ✓ | Yanlış renk | X'te yalnız 7 renkli delik var. Yanlış delikte X ya kısa ya uzun kalır ve pim girmez (geometrik) |
| 8–13 | Ünite 2 için 2–7 tekrarlanır | 106 | | | | | |
| 14 | y = 0 uzun kenarı: yatay kol açılır, karşı B'ye pimlenir; 2 bacak boy pimi + kol orta pimi | 47 | 2 | 1 | ✓ | Kol eğik takılır (dikmeler farklı kademede) | Kol uç kulağında düz oturma yüzü olsun: kol yataydan 2°'den fazla saparsa pim deliği hizalanmasın (öneri, TAHMİN; Emre/Kerem) |
| 15 | y = 800 kenarı: 14 tekrarlanır (karşı tarafa yürüme dahil) | 57 | 2 | 1 | ✓ | Aynı | Aynı |
| 16 | Son kontrol: 4 dikme + 4 kol aynı renk, bütün pim bantları ve kam bantları yeşil | 20 | 0 | 1 | ✓ | Atlanır | Kontrol etiketi tek bakışta okunur: "4 renk aynı + hepsi yeşil" |
| | **Ortak bölüm toplamı** | **356 s ≈ 5,9 dk** | | | | 16 adım, 27 el işlemi (21 pim + 4 pençe + 2 açma kilidi) | |

### 3.2 Akışa özel son adımlar
| # | R: rampada sar ve bütün taşı | Süre | # | D: dorsede üst palet | Süre |
|---|---|---|---|---|---|
| R17 | Forklift üst paleti getirir, hedef işaretine hizalar, **2 aşamada** indirir (başlıkların 50 mm üstünde durur, hizayı görür, indirir), çatalı indirip çeker. **Kimse 1 m içinde değil.** | 45 | D17 | Alt palet + boş aparat (≈ 68 kg aparat, 1,75 m) dorseye taşınır, sıraya oturtulur | 60 |
| R18 | TK1 dilleri **elle** devreye alınır (Kerem T-14.5a), yalnız forklift tamamen çekildikten sonra: 4 dil × 5 s, 1 el, yükseklik ≈ 1,9 m → dil kolu 1,2 m'ye sarkan çekme ipiyle kumanda (öneri); sonra 4 yeşil bayrak | 25 | D18 | Üst palet dorsede ≈ 1,9 m'ye kaldırılır, yakın başlıklardaki işaretlere hizalanır, 2 aşamada indirilir, çatal çekilir. Uzak başlıklar görünmez, komşu palet kılavuz olur | 60 |
| R19 | Streç film: iki palet + aparat, elle, istif ≈ 2,5 m (üst bölge için teleskop sarma aparatı ya da platform gerekir, TAHMİN) | 180 | D19 | TK1 elle devreye: dorsede yalnız kapı tarafındaki 2 dile erişilir, **uzak 2 dile erişim YOK** (AÇIK SORUN: D akışında TK1 kendiliğinden kilitlenmeli ya da D'de üst palet tutması yalnız köşe başlığına bırakılmalı; Kerem) | 15 |
| R20 | İstif bütün olarak dorseye: direk geriye yatık, düşük hız ve LC-T şartlarıyla (Kerem) | 90 | – | Streç film yok (yerinde sarılamaz) | – |
| | **R toplamı (R20 hariç):** 356 + 250 = **606 s ≈ 10,1 dk**, **19 adım** (R20 ile 20) | | | **D toplamı:** 356 + 135 = **491 s ≈ 8,2 dk**, **19 adım** | |
| | Elle yapılan iş: 561 s, forklift: 45 s (+90 s taşıma) | | | Elle yapılan iş: 371 s, forklift: 120 s | |

**Skor tablosu "Kurulum" ölçütü için (V2, set başına, TAHMİN):** 19 adım, 31 el işlemi (27 + 4 TK1), 1 kişi + forklift (taşıma için teker ya da 2. kişi), D akışında 8,2 dk, R akışında 10,1 dk (R'nin bunun 3 dk'sı streç film). Hedef: 12 kg üniteyle ve otomatik kilitlerle (B açma kilidi + X boyu tek hareket) ≤ 15 adım ve ≤ 5 dk.

### 3.3 V4 farkı
X teleskop boy pimleri (adım 7) yerine renkli halat stopu anahtar deliğine takılır, ardından diz kilidi kapatılır (`docs/v4-halat-ayar.md` S1). Ünite başına +5 s. Adım sayısı aynı kalır, pim sayısı 21'den 16'ya iner. Ünite 29,2 kg ve hâlâ 25 kg'ın üstünde.

## 4. Forklift kullanıcı hatalarına karşı poka-yoke
### 4.1 Tolerans bütçesi (TAHMİN, gerekçeli)
| Büyüklük | Değer | Gerekçe |
|---|---|---|
| Operatörün bırakma doğruluğu | ±25 mm (iyi görüş, rampa) / ±50 mm (dorse, 1,9 m, uzak köşe kör) | TAHMİN; prototipte 5 operatörle ölçülecek (§8) |
| Rijit köşe başlığının yakalaması | **±15 mm** (5 mm boşluk + 10 mm dışa pah), dönmede ±1,2° (15 mm / 721 mm yarım köşegen) | 13 mm/yüz yerleşim kısıtı (§1). Boşluk şartname 6.3.3'e göre ≤ 10 mm toplam |
| Eğik bırakma | Direk öne eğik ≤ 3° → 1200'lük boyda 63 mm, 800'lük boyda 42 mm yükseklik farkı | Katalog direk eğimi genelde ≤ 6° (TAHMİN) |
| Düşürme | İniş hızında oturtma: h_eş = v²/2g = 13–15 mm (v = 0,45–0,55 m/s). Kayıp kenar düşmesi: 50 mm (100 mm duyarlılık) | TAHMİN, Kerem'e LC-K girdisi |
Sonuç: rijit başlık tek başına operatör hatasını **karşılamaz** (±15 mm < ±25–50 mm). Yakalamayı görsel hedefleme, iki aşamalı iniş, komşu paleti kılavuz olarak kullanma ve rimden kayma geometrisi birlikte sağlamalı.

### 4.2 Önerilen geometri (ölçülü eskiz tarifi; parça sahibi Emre ve Kerem)
- **Köşe başlığı SD-DK-03:** 3 mm sac L. Kanat boyu her yönde 90 mm (takozun 100 mm'lik yüzünü aşmaz, çatal açıklığına girmez). Düz bölüm kol üst yüzünden 50 mm yükselir, iç yüzü palet nominal kenarından 5 mm açıkta durur. Üstte **45° dışa pah, 10 mm yatay** (yükseklik 10 mm), rim **R ≥ 3** kıvrık. Toplam yükseklik 60 mm (takozun 78 mm'si içinde). 45° yüzde palet kayar (tan 45° = 1 > μ ≈ 0,5) ve rimin üstünde duramaz.
- **Opsiyon G2 (Sami'ye alternatif):** yaylı katlanır kılavuz kanat. Kanat 45° dışa açık durur ve ±50 mm yakalar; komşu palet geldiğinde düşeye itilir. Ünite başına +4 parça ve ≈ +0,4 kg (TAHMİN). Artısı: geniş yakalama. Eksisi: parça, buzlanma, darbe hasarı.
- **Hedef işaretleri:** (a) 4 başlığın dış yüzünün üst 50 mm'si sarı-siyah retroreflektif bant (EN ISO 7010 değil, ISO 3864 uyarı şeridi tarzında, TAHMİN), (b) kısa uç üst bağlantısının ortasında (y = 400) yukarı bakan ▲ merkez oku. Operatör üst paletin orta takozunu bu oka hizalar. (c) Uzun kenar yatay kolunun ortasında (x = 600) aynı ok.
- **Çatalla itme/sürtme:** başlıklar tek köşede 3,7 kN'a kadar merkezleme ve 2,9 kN'a kadar sürtme kuvveti alacak şekilde boyutlandırılır (Kerem LC-K1/K2). Dikmelerde forklifte bakan yüzde çıkıntı olmaz: pim halkası katlanır, baş çıkıntısı ≤ 8 mm.
- **Çatal kaldırırken kanca (Kerem T-14.5):** TK1 elle ve forklift çekildikten sonra devreye alınır; dil yukarı çekmede ≈ 6 kN'da sıyrılır (≤ 1,5 kN seçeneği LC2u'yu sağlamadığı için RED). Sökümde dil açma ipi 1,2 m yüksekliğe sarkar ve forklift gelmeden önce çekilir.
- **Kural etiketi (forklift tarafı):** "Başlıkların 5 cm üstünde DUR → hizala → indir", "İnerken 1 m içinde kimse yok", "Çatalı tamamen indir, sonra çek".

## 5. Sıkışma noktaları
Ayrıntılı liste: `docs/sikisma-noktalari.md`. Minimum boşluklar EN ISO 13854:2019 Tablo 1'den: parmak 25, el 100, ayak 120, gövde 500 mm. En kritik üç nokta:
1. **S1:** üst palet inerken başlık ya da kol ile palet arasında el veya gövde (750 kg). Önlem: iniş sırasında 1 m kuralı; TK1 yalnız forklift çekildikten sonra elle devreye alınır (palet oturmuş, hareketli yük yok); kol 1,2 m'deki ipten kumanda edilir.
2. **S2:** Ø14 pim çekilince iç boru düşer; el köşe başlığı ile dış boru ağzı arasında kalır (H1000'de < 47 mm: parmak için yeterli, el için 100 mm sağlanmıyor).
3. **S3:** katlamada B'nin A'ya kapanması ve X makas düğümü.

## 6. Söküm ve katlama (varış noktasında, R akışı)
| # | Adım | Süre | El | Not |
|---|---|---|---|---|
| 1 | İstif dorseden çıkarılır (forklift, bütün) | (90) | – | D akışında önce üst palet, sonra alt palet + aparat çıkarılır |
| 2 | Streç film kesilir | 30 | 2 | Bıçak tek alet istisnası (kullanıcının kendi aleti) |
| 3 | TK1 dilleri açılır: 4 sarkık ip 1,2 m'de çekilir | 20 | 1 | Yukarı uzanma yok |
| 4 | Forklift üst paleti alır | 40 | – | 1 m kuralı |
| 5 | Kollar ve bacaklar çözülür, kollar katlanır ×2 kenar | 80 | 2 | |
| 6 | X boy pimleri ×4 | 32 | 2 | |
| 7 | Dikmeler indirilir ×4: pim halkası çekilir, iç boru başlığın üst yüzünden tutularak kontrollü indirilir | 32 | 2 | S2 riski en yüksek bu adımda (iç boru düşmesi) |
| 8 | B, A'ya kapatılır ×2 | 20 | 2 | Tutamak B'nin dış yüzünde (S3) |
| 9 | Pençeler açılır ×4 | 16 | 1 | **En son**: ankraj en son çözülür |
| 10 | Üniteler taşınır ×2 | 60 | 2 | Teker |
| | **Toplam** | **330 s ≈ 5,5 dk, 15 adım** (istifin dorseden çıkarılması hariç) | | |

## 7. Boş setlerin saklanması ve istiflenmesi (TAHMİN)
Katlı V2 ünitesi: en uzun boy 1010 mm, tel kafes zarf 37,6 L. Kesit 250 × 150 mm kabul edildi (37,6 L / 1,01 m ≈ 3,7 dm²; kesin değer katlı poz modelinden alınacak, Emre).
| Düzen | EUR palet ayak izinde | Yükseklik | Kütle | Not |
|---|---|---|---|---|
| Yatık (boy 1200 yönünde), 3 sıra × 6 kat | 18 ünite = **9 set** | 144 + 900 = 1044 mm | 616 kg + palet | Katlar arası A kılıfı ile B ucu ters dizilir (baş-ayak); streç ya da 2 kayış |
| **Dik (önerilen)**, 8 × 3 | 24 ünite = **12 set** | 144 + 1010 = 1154 mm | 821 kg | Teker aşağıda, başlık yukarıda. Tek tek çekilir, yeniden kaldırma yok. Etrafı kayışla bağlanır |
| Duvar askısı | 2 kanca/ünite, ünite başına 150 mm duvar | Askı 1,2–1,5 m | – | Kriz aracı için 5–10 set: 1,5–3 m duvar |
- Kriz aracı kullanımında (5–10 set) bir EUR palet yeri yeter. Paketleme verimi: 24 × 37,6 L = 902 L / (0,96 m² × 1,01 m = 970 L) ≈ %93. Bu oran kesit gerçekten 250 × 150 çıkarsa geçerlidir.
- Uzun beklemede: pimler tutsak olduğu için kaybolmaz. Teleskop kuru kaydırıcılıdır. Etiket UV ve soğuğa dayanıklı olmalıdır.

## 8. Prototip doğrulama (öneri)
1. 5 kullanıcı, ilk kez ve kılavuzsuz: adım süreleri, hatalar, sorulan sorular. Hedef: hatasız kurulum ≥ 4/5.
2. 5 forklift operatörü × 10 bırakma: bırakma sapması (mm, °). Rijit ±15 mm ile G2 ±50 mm karşılaştırılır.
3. Eldiven (EN 388 iş eldiveni + kışlık) ve −25 °C'de pim çekme kuvveti 20–50 N.
4. Katlı ünite: taşıma (teker), dik istif devrilmesi.
