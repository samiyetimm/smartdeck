# Parça Ağacı ve Arayüz Tablosu — SmartDeck

| Alan | Değer |
|---|---|
| Sürüm | **a2.7 (2026-12-12; §7 SK-a İÇ)**, önceki a2.6 (2026-12-10), a2.5 (2026-12-09; §6 DD-L8 taslağı), önceki a2.4 (2026-12-08; §5.10), önceki a2.3 (2026-12-07 gündüz; yalnız I-12), önceki a2.2 (2026-12-07 01:30), önceki a2.1 (2026-12-06 02:00), Baş Mühendis (Kerem Yıldız) |
| Referans varyant | **v1.14 itibarıyla SK-a İÇ (§7; K-81 varsayılanı, Sami onayı bekliyor). DD-L8 (§6) BEKLEMEDE.** Önceki: v1.11 itibarıyla DD-L8 ince dış dikme (§6, konsept çalışması; iç köşe elendi, Sami S-b).** Arşiv: **V2 (v1.3 kesitleri, a1.6–a1.7; §2–§3 tabloları rev A ölçüsüdür, güncel değerler §5.4)** — eski: V2 (v1.2 kesitleri) — `analiz/sonuclar/v12_ozet.md`, `analiz/sonuclar/bom_V2.csv` |
| Durum | Taslak, ONAYSIZ (yapisal-analiz + kalite-test denetimi bekliyor; CLAUDE.md kural 2) |
| Kural | Bu dosyayı yalnız Baş Mühendis değiştirir. Parça no değişikliği önce Emre Kaya'ya (mekanik-tasarim) KARAR mesajıyla bildirilir. |

## 0. Referans varyant seçimi (KARAR, 2026-11-30)
| Ölçüt (CLAUDE.md sırası) | V2 | V4 | Hüküm |
|---|---|---|---|
| 1. Güvenlik | min α 3,23, S_b 3,23, λ_cr 10,17 | min α 2,34 (halat), S_b **3,001** (pay yok), halat E ve ön gerilme TAHMİN | V2 |
| 2. Kompaktlık | 37,6 L / 1010 mm | 28,2 L / 1010 mm | V4 |
| 3. Hafiflik | 34,2 kg | 29,2 kg | V4 |
| Ortak | Dikme □60×2,0 / □55×2,0, 2 kademe, Ø14, 125 mm adım — **iki varyantta aynı** | | |

Gerekçe: Güvenlik birinci ölçüt; V4'ün payı sıfır ve halat değerleri doğrulanmadı. Dikme ve ayak iki varyantta da aynı olduğu için bu geceki çizim işi (dikme + ayak) V4'e geçilse bile boşa gitmez. v1.3 yükleriyle (form kilidi) yeniden boyutlandırmadan sonra yeniden değerlendirilir (TAHMİN: LC6H kalkınca V4'ün burkulma payı açılır).

## 1. Numaralandırma
`SD-<alt montaj>-<no>`; `00` = kaynaklı grup / alt montaj. Alt montaj kodları:
| Kod | Alt montaj |
|---|---|
| U | Ünite (2 özdeş ünite, ünite 2 = ünite 1'in z ekseni etrafında 180° döndürülmüşü) |
| DA | A dikmesi (köşeye sabit, L kılıflı) |
| DB | B dikmesi (y boyunca A'ya kayarak kapanır) |
| DK | Dikme ortak parçaları (A ve B'de aynı) |
| AY | Ayak / pençe (AK1) |
| XC | Kısa uç X çaprazı |
| KL | Uzun kenar kolları (yatay kol + bacaklar, chevron) |
| PM | Pimler, burçlar, yaylar |
| BK | Braket, kulak, köşe başlığı |
| ET | Etiket, renk kodu |

## 2. Parça ağacı (V2, ünite başına adet)
```
SD-00 SmartDeck seti (2 × SD-U-00)
└─ SD-U-00 Ünite
   ├─ SD-DA-00 A dikmesi kaynaklı grup ×1
   │  ├─ SD-DK-01 Dikme dış boru □60×60×2,0, L 950 ×1
   │  ├─ SD-DA-01 L kılıf (köşe pabucu) L65×65×3, L 300 ×1
   │  ├─ SD-AY-01 Taban plakası 100×80×3 ×1
   │  └─ SD-BK-02 Dikme çatal kulak plakası 40×40×4 ×4 (X kulağı +y yüzü z = 100, bacak kulağı +x yüzü z = 150; çift plaka)
   ├─ SD-DB-00 B dikmesi kaynaklı grup ×1 (L kılıf YOK; a1.3 §5.1)
   │  ├─ SD-DK-01 Dikme dış boru ×1
   │  ├─ SD-AY-01 Taban plakası ×1
   │  ├─ SD-PM-02 Kılavuz burç/yay gövdesi ×1
   │  └─ SD-BK-02 Dikme çatal kulak plakası ×4 (X alt kulağı −y yüzü z = 100 [G-4 (a), a1.4], bacak kulağı +x yüzü z = 150)
   ├─ SD-DK-02 Dikme iç boru □55×55×2,0, L 997, 7 kademe deliği ×2
   ├─ SD-DK-03 Köşe başlığı (iç boru tepesi; A ve B için ayna çifti SD-DK-03A/03B, TAHMİN; a1.3 §5.2) ×2; tepe kancası TK1 ayrı alt parça (sonra)
   ├─ SD-AY-00 Pençe grubu (AK1) ×2
   │  ├─ SD-AY-02 Pençe 145×50×8, S355MC (TAHMİN) ×1
   │  ├─ SD-AY-03 Kam kolu ×1
   │  └─ SD-AY-04 Pençe mafsal pimi Ø10 ×1
   ├─ SD-XC-01/02/03 X çapraz kademeleri □50/45/40 ×1,5, L 685 ×2 takım
   ├─ SD-KL-01/02 Yatay kol kademeleri □30/25 ×1,5, L 645 ×1 takım
   ├─ SD-KL-11/12/13 Bacak (diyagonal kol) kademeleri □50/45/40 ×1,5, L 666 ×2 takım
   ├─ SD-BK-01 Kol/X uç kulakları (sac, kaynaklı) — ölçü CAD'de tanımlanacak
   ├─ SD-PM-01 Ø14 tutsak dikme pimi ×2, SD-PM-02 kılavuz burç ×2, SD-PM-03 geri çekme yayı ×2, SD-PM-04 durdurma pimi ×2
   ├─ SD-PM-10 Ø10 tutsak pim (X, kol, bacak, uç) ×≈19
   └─ SD-ET-01 Yük/yükseklik etiketi ×1
```
SD-DK-01, SD-DK-02 ve SD-AY-01 A ile B'de ortak parçadır (parça çeşidi azaltma, CLAUDE.md ölçüt 5). Delik düzeni A ve B'de aynıdır.

## 3. Bu gece çizilecek parçaların ölçüleri (bağlayıcı, TAHMİN etiketliler hariç)
Malzeme (tüm borular ve sac): S350GD+Z275 (EN 10346), Sendzimir; boru toleransı EN 10305-5; iç kaynak dikişi kazınmış; sıcak daldırma YASAK (şartname 13.7). Kesim/kaynak yerleri çinkoca zengin boya rötuş.

| Parça | Kesit | Boy | Köşe radyüsü | Delikler | Not |
|---|---|---|---|---|---|
| SD-DK-01 dış boru | □60×60×2,0 | 950 | r_dış = 2t = 4,0 (EN 10219-2: 1,6t–2,4t, DOĞRULANMADI); r_iç = 2,0 | 1 kademe yuvası: Ø14,5 (+0,2/0), merkez boru alt ucundan 905 (üst uçtan e1 = 45; montajda z = 908), iki karşı **x yüzünde** (pim ekseni x, tutamak x = 0 dış yüzünde; Zeynep teyidi bekleniyor) | Alt ucu taban plakasıyla kapalı. Burç SD-PM-02 yuvaya kaynaklı |
| SD-DK-02 iç boru | □55×55×2,0 | **997** (H1000'de alt ucu taban plakasına oturur: sert dayama, sıkışma açıklığı ≥ 47 mm) | r_dış = 4,0 | 7 × Ø14,5 (+0,2/0), üst uçtan 92 / 217 / 342 / 467 / 592 / 717 / 842; adım 125 ±0,1; her delik üst uçtan ±0,2 (birikimsiz) | Alt uç mesafesi 155 ≥ 45 (§13.3). Delik ↔ H: 92 → H1000 … 842 → H1750 (H = iç boru üst ucu z, tepe detayı gelince düzeltilir). Her deliğin yanında kademe no (1–7) lazer + renk bandı (şartname 3.3) |
| SD-DA-01 L kılıf | L65×65×3 (soğuk büküm, r_iç = t, TAHMİN) | 300 | — | — | İç yüzleri dış borunun x = 0 ve y = 0 dış yüzlerine kaynaklı (iki dikey dikiş, a = 3, TAHMİN); alt uç z = 0. AK5 eteği (z = −60) Sami 6A.2 kararına kadar yok |
| SD-AY-01 taban plakası | 100 (x) × 80 (y) × 3 | — | köşeler R5 | — | Plaka köşesi palet köşesinde (x = 0, y = 0), alt yüz z = 0, üst yüz z = 3 (dış boru alt ucu z = 3); köşe takozu üstünde. Boruya çevre dikişi |
| SD-BK-02 çatal kulak | 40 (çıkıntı) × 40 (z) × 4, S355MC + Zn rötuş | — | — | Ø10,5 (+0,1/0), merkez boru yüzünden 22, kenar 18; çift plaka iç açıklık 52 (□50 uç, 1 mm/taraf) | Emre önerisi, Kerem KARAR 00:55; SF kontrolü yapisal-analiz (denetim bekliyor) |
| SD-AY-02 pençe | 145 × 50 × 8 | — | — | Ø10,5 mafsal deliği | Şartname 6A.4 el hesabı (17 kN, TAHMİN). Bu gece isteğe bağlı |

Montaj konumu: dikme ekseni köşeden (30, 30) içeride; boru dış yüzleri palet dış yüzleriyle aynı düzlemde, L kılıf 3 mm dışarıda. Kulak yükseklikleri (dikme ekseni üzerinde, z): X alt kulağı **z = 100**, bacak alt kulağı **z = 150** (v1.2 analiz bazı; z = 75 yalnız duyarlılık, onaysız), X üst bağlantı tepe − 60, yatay kol tepe = H.

## 4. Arayüz / tolerans tablosu
| No | Parça 1 | Parça 2 | Bağlantı | Nominal | Tolerans / boşluk | Kaynak / not |
|---|---|---|---|---|---|---|
| I-01 | SD-DK-01 (iç ölçü 56,0) | SD-DK-02 (dış 55,0) | Teleskop kayar geçme | 0,5 mm/taraf | Dış ölçü ±0,25, t ±%10 (EN 10305-5, TAHMİN) → δ_max = 1,9 mm (çap); en kötü sıkışma +0,1 mm → özel tolerans ±0,15 siparişi (uretilebilirlik §3.2) | Şartname 13.8 |
| I-02 | SD-DK-01/02 | SD-PM-01 | Ø14 pim, 4 duvar, çift kesme | Delik Ø14,5, pim Ø14 | Delik +0,2/0; pim h11 (0/−0,11); delik konumu ±0,2 | Şartname 13.3, P1–P10 |
| I-03 | SD-DK-01 (+x yüzü) | SD-PM-02 yay gövdesi Ø28×2,5 L87 | Kaynak (yuva çevresi) | Kapak deliği Ø14,6; strok 62 | Burç ekseni ↔ delik eş eksen 0,2 | Tutsak pim, 13.4 |
| I-04 | SD-DK-01 | SD-DA-01 | Köşe dikişi ×2 | a = 1,5 (≈ 0,7·t boru; a1.4, Emre/Deniz) | Dikmeye diklik 0,5/300 | −25 °C tokluk sorusu açık (13.7-3) |
| I-05 | SD-DK-01 | SD-AY-01 | Çevre dikişi | a = 1,5 (a1.4) | Plaka düzlemsellik 0,5; boru eksenine diklik 0,3 | — |
| I-06 | SD-AY-01 | Alt palet köşe takozu | Temas (basınç) + AK1 pençe | Plaka takoz üstünde | Takoz 145×100 (DOĞRULANMADI) | Şartname 6A |
| I-07 | SD-AY-02 pençe | Alt palet enine tahtası | Kanca, kam sıkma | Kavrama 44 mm | ±3 (palet) | Şartname 6A.3 AK1 |
| I-08 | SD-DK-02 tepe | SD-DK-03 köşe başlığı | Ø10 tutsak pim | — | — | Bu gece kapsam dışı |
| I-09 | SD-XC / SD-KL kademeleri | Kendi içinde | Teleskop, Ø10 pim, 25 mm sürekli perforasyon | Adım 5 mm (50/45/40) | δ_max = 2,8 mm (t = 1,5) | e1 ≥ 32 mm |
| I-10 | SD-XC/SD-KL uçları | SD-DK-01/02 kulakları (SD-BK-01) | Ø10 tutsak pim, mafsal | Delik Ø10,5 | +0,2/0 | Kulak ölçüsü CAD'de; v12_ozet yöntem notu 4 |
| I-11 | Üst palet alt tahtaları | SD-KL yatay kol + SD-DK-03 | Oturma + form kilidi (köşe başlığı) | — | — | Şartname 6.3 |
| I-12 | Bütün ünite (kullanım konumu) | Alt palet ayak izi ve alt yük | Zarf kuralı | Ayak izinden taşma ≤ 10 mm (≤ 8 mm kalemler korunur); z 0…H − 20 yük zarfına yalnız köşe izi (öneri ≤ 80 × 80) girer, uzun kenar şeridi v0 ≤ 45, kısa uç ≤ 125; elle kullanılan parçalar dış yüzde ya da köşe izinde | Hedefler öneri (TAHMİN), Sami onayına | Şartname §21 (v1.10), K-48 |

## 5. a1.3 eklemeleri (2026-12-01) — B dikmesi, köşe başlığı, pençe
Durum: ONAYSIZ (yapisal-analiz + kalite-test denetimi bekliyor). KARAR'lar Emre Kaya'ya 2026-12-01 00:45 mesajla bildirildi.

### 5.1 SD-DB-00 B dikmesi — kayma ve kilit arayüzü (KARAR)
| No | Konu | Değer | Gerekçe / not |
|---|---|---|---|
| B-1 | Kayma mekanizması | **Ray/kızak YOK.** B serbest; taban plakası SD-AY-01 alt paletin üst tahtaları üstünde y boyunca kayar. Açık konumu X makasının Ø10 tutsak pimleri belirler (B ekseni (30, 770) ünite 1'de) | Parça ve kütle 0; z = 0'da y rayı alt yükle çakışır (§11, 6A.2) |
| B-2 | Kayma yüzeyi | SD-AY-01 alt yüzünün y'ye dik iki kenarına **1,5 × 45° pah** (a1.4; A ve B ortak parça) | Üst tahta aralıkları ≈ 41 mm (TAHMİN, şartname §2); plaka 80 mm > 41 köprüler, kenar takılmamalı |
| B-3 | Kapalı (katlı) konum A–B yüz arası | **105 mm** (a1.4: X kulak çıkıntısı 40 + 40 + parmak 25) | EN ISO 13854:2019 Tablo 1 parmak 25 mm (Zeynep, `docs/sikisma-noktalari.md`): kapanırken el B'yi iter. 10 mm (önceki varsayım) sıkışma bölgesi → RED. Hacim etkisi ≈ +%11 (133 → 148 mm y, TAHMİN) |
| B-4 | L kılıf | B'de YOK | B köşeye kayarak gelir; L kılıf kaymayı engeller. Yanal tutma pençe + X ile |
| B-5 | Ortak parçalar | SD-DK-01, SD-DK-02, SD-AY-01, SD-PM-01/02 A ile aynı. Plaka x 0–100, y 720–800 | Parça çeşidi (ölçüt 5) |
| B-6 | Ø14 pim düzeni | A ile aynı: uç x = 0 yüzünde gömme, yay gövdesi +x yüzünde (y = 770), halka x ≈ 160–200 | T-14.3, dış yüz bütçesi ≤ 8 mm |
| B-7 | Kulaklar | **a1.4: G-4 (c) RED → (a).** X alt kulağı y yüzünde (A +y, B −y), z = 100; bacak kulağı +x yüzü z = 150 | (c) Emre geometrisiyle çakışıyor: X kolları x 105–155 / 157–207 gerekir, bacak kulağıyla 1 mm (H1750), üst uçta Ø14 yay gövdesine girer, yeni stand-off parça gerekir. (a)'da dikme zarfı 168 × 228 × 1000 = 38,3 L (Emre modeli, çakışma 0) |
| B-8 | X'in iki kolunun düzlemleri | **a1.4 (Emre, ±2 mm):** kol-1 (A alt → B üst) x 5–55 (dikme ekseninde, kaçıklık 0); kol-2 (B alt → A üst) x 57–107 (+2 pul → 108), uçlarında 52 mm krank (SD-BK-01 varyantı). → **R-8: alt yük kısa uçta palet ucundan ≥ 113 mm geri durmalı** (y 60–740 boyunca). Önceki not: makasın iki kolu kesişmek için iki ayrı x düzleminde olmalı (geometri.py ±57). Şart: hiçbir X parçası x < 0'a çıkmaz (dış yüz ≤ 8 mm); x > 60'ta kalan her mm, alt yükün kısa uçta geri çekilmesi demektir → **yeni risk R-8** (entegrasyon) | Emre x_min/x_max raporlar |
| B-9 | Sıra kilidi T-14.1 | Bu gece B grubunda delik/yuva YOK (rezerv: taban plakası + dış boru z 0–150 bölgesi, −x yüzü hariç). **T-14.1 yeniden tanım (öneri, şartname v1.4'e):** "Pençe kilitli değilken iç boru H1000 konumundan kaldırılamaz (Ø14 pim hiçbir kademeye giremez)." Eski tanım ("B açık konuma pimlenemez") uygulanamaz: pençe ancak B köşeye geldikten sonra kilitlenebilir; tehlikeli durum yükseltilmiş ve pençesiz ünitedir (LC-K5) | Mekanizma: Emre + Zeynep, sonraki gece |

### 5.2 SD-DK-03 köşe başlığı — zarf kısıtları (KARAR; geometri Emre önerir, iki seçenekle)
| No | Kısıt | Değer | Kaynak |
|---|---|---|---|
| C-1 | Yerleşim | Her dikmenin iç borusu tepesinde; duvarlar yalnız iki dış yüzde (A: −x, −y; B: −x, +y) → A ve B ayna parça (03A/03B) TAHMİN; tek parça seçeneği (90° döndürülebilir) Emre değerlendirir | 6.3.1 |
| C-2 | Duvar yüksekliği ve ağız | Kapak plakası üstünden 60 mm; ağız 45°, R ≥ 3 | 6.3.1, T-14.2 |
| C-3 | Dışa çıkıntı | ≤ 10 mm (palet dış yüzünden) | §14.3-7, kararlar 2026-11-30 |
| C-4 | Kapak plakası | Üst yüzü = H (üst palet oturma seviyesi, yatay kol üst yüzüyle aynı); iç boru tepesi H − 3 → **H_gerçek = H_nominal + 3** (etiket değişmez; Deniz'e bildirildi) | I-08 |
| C-5 | H1000'de alt sınır | Başlığın en alt noktası: iç boru üstünde kalırsa z ≥ 958 (dış boru tepesi 953 + 5); dış boruyu saran kovan (ör. □70×3) ise z ≥ 930 (yay gövdesi Ø28 z 894–922 + 8) | SD-DK-01/SD-PM-02 çizimleri |
| C-6 | Kulaklar | Yatay kol kulağı (tepe, +x yüzü) ve X üst kulağı (tepe − 60, v1.2 bazı) bu zarfa sığmalı ya da yeri değişmeli → Emre iki seçenek; değişen z yapisal-analiz'e | v1.2 analiz bazı |
| C-7 | Yük | LC-K4 3,7 kN tek başlık, z = H + 60; LC2u kalkma (TK1 ayrı) | §14.4 |
| C-9 | X kol-2 tepe ucu | A tepesinde kol-2 ucu y ≥ 57 (B'de kol-1 ucu y ≤ 743): H1000'de y = 30'a gelirse Ø14 yay gövdesine (x 60–150, y 14–46, z 894–922) ≈ 20 mm girer (Emre) | a1.4 |
| C-8 | Bağlantı | Ø10 tutsak pim (SD-PM-10) iç boruya; başlık takılmadan kullanım mümkün olmamalı (poka-yoke, TAHMİN) | I-08 |

### 5.3 SD-AY-00 pençe — zarf kısıtları (bu gece modellenmez)
| No | Kısıt | Değer |
|---|---|---|
| P-1 | Kavrama yeri | Köşe takozunun yanındaki çatal açıklığı (A için x = 0 yüzünde y ≈ 145–372 ya da y = 0 yüzünde x ≈ 145–527; DOĞRULANMADI). Pençe dikme ekseninden ≥ 115 mm uzakta → taban plakasından kol gerekir; SD-AY-01 ortak kalacaksa pençe ayrı braket (TAHMİN) |
| P-2 | Dış yüz | Pençe gövdesi palet dış yüzünden aşağı iniyorsa kalınlık + mafsal ≤ 8 mm çıkıntı bütçesine sığmalı; sığmazsa pençe açıklığa yatay girer (AK2 benzeri) |
| P-3 | Kapasite | Pençe çekme dayanımı **≥ 18,1 kN** (= 2 × 9,05 kN ayak kalkması, LC-K4 boş ünite, Deniz v1.3 ilk bulgu); 6A.4'teki 17 kN yetmez → kalınlık 10 mm (TAHMİN) |
| P-4 | Sıra kilidi | T-14.1 (yeni tanım, §5.1 B-9) |

### 5.4 a1.7 (2026-12-02) — manşonlu kulak, kol-2 kaçık çatal, dikme pimi Ø16 (KARAR; Emre'ye 00:40 mesajla)
Durum: ONAYSIZ. El hesabı ön kontrolleri Kerem (TAHMİN) — **Deniz doğrulaması bekliyor** (yapisal-analiz bu gece çalışmadı).

| No | Konu | Değer | Gerekçe / ön kontrol |
|---|---|---|---|
| M-1 | Manşon prensibi | Kulak kuvveti 2 mm boru yüzüne değil, boruyu saran **3 mm kapalı halkaya** verilir. Profil: soğuk büküm **L 73×73×3, r_i 4** (eş merkez, boru dış 70 + 3). Halka = iki L uç uca (düşey dikişler) | v13_ozet §5: SD-BK-02 boru yüzü X 0,94, bacak 1,33 < 2 → RED. Emre önerisi M-1 (tam □80×4 manşon M-2 A'da L kılıfla çakışır, RED) |
| M-2 | A dikmesi halkası | Dış L = **SD-DA-01 L kılıf rev B: L 73×73×3, L 300** (x = 0 ve y = 0 dış yüzleri; a1.6'daki 75×75×3 iptal: kanat boru yüzünü 2 mm aşıyordu) + iç L = **SD-BK-03** (+x, +y yüzleri) | Tek profil stoğu (ölçüt 5) |
| M-3a | Parça ayrımı (Emre 00:55, kabul) | **SD-BK-03** = iç L manşon + bacak çatalı (+x yüzü, pim z 150) → A ve B'de ORTAK (B'de ayna konumda). A'da X çatalı (2 plaka, +y yüzü, pim z 50) **SD-BK-03-2**, SD-DA-00 kaynak grubunda. B'de X alt çatalı yerine **SD-BK-05** kaçık kutu (dış plaka x 113–117 y 17–110, kanat x 73–77 y 17–73, kapaklar z 16–20 / 80–84). Ø16 için yay gövdesi SD-PM-02 Ø28×2,5 → **Ø32×2,5** (TAHMİN, çakışma Emre) | M-3'ün yerine geçer |
| M-3 | B dikmesi halkası | **SD-BK-03** (+x, −y yüzleri; A'nınkinin aynası değil, aynı parça 90° döndürülmüş — Emre doğrular) + **SD-BK-04** kulaksız L (−x, +y dış yüzleri) | Dış yüz çıkıntısı 3 mm ≤ 8 (§14.3-7) |
| M-4 | Halka boyu | **z 10–190 (L 180)**; X kulağı (y yüzü, pim z 50, plaka z 20–80) ve bacak kulağı (+x yüzü, pim z 150, plaka z 120–180) ikisi de halkada | Bacak kulağı da RED (1,33) olduğu için 80 mm boy yetmez |
| M-5 | Kulak plakası (SD-BK-02 rev B) | 60 (z) × 37 (çıkıntı, manşondan) × 4, S355MC; delik Ø10,5 (+0,1/0) boru yüzünden 22 (manşondan 19), kenar 18 | Pivot konumu ve katlı A–B 105 (B-3) değişmez |
| M-6 | Dikişler | Halka düşey dikişleri a 2; halka–boru üst ve alt yatay çevre a 1,5; kulak–manşon çift taraf a 2 (2 × 60) | a ≤ 0,7·t (t 3 → 2,1; boru t 2 → 1,4 ≈ 1,5, D-2) |
| M-7 | Ön kontrol (TAHMİN) | Boru(manşon) yüzü: X 0,94 × (3/2)² × ≈ 1,3 (boy 40 → 60) ≈ **2,7**; bacak ≈ **3,9**; kaynak X 1,61 × (2/1,5) × (60/40) ≈ **3,2** (moment payı boyun karesiyle → daha iyi) | Hedef ≥ 2. Deniz FEA/kapalı form ile doğrular |
| M-8 | Kütle | +≈ 1,8 kg/ünite (L 73×3 ≈ 3,4 kg/m × 0,18 m × 3 adet; uzun kulak plakaları dahil; TAHMİN) | 47,2 → ≈ 49 kg (P8 Ø16 dahil) |
| K-1 | X kol-2 bağlantısı | **Kaçık kutu çatal SD-BK-05** (B alt ucu): iki plaka x 57–61 ve 113–117 (iç açıklık 52, kol-2 düzlemi x 62–112), z 20–80, pim Ø10 z 50; arka gövde 4 mm büküm sac −y yüzünde x 57–117 + köşeyi saran kanat +x yüzünde (y boyunca ≥ 60 mm, z ≤ 110), üst/alt kapak plakası → kapalı kutu, manşona kaynaklı. A tepesinde (kol-2 üst ucu, tepe − 30) aynı kaçık çatal **SD-DK-03'e entegre** (C-6) | Krank RED (α 1,36). Konsol pim + ara burç RED: 9,75 kN × ≈ 30 mm = 0,29 kN·m, Ø10 pim (W ≈ 98 mm³) taşımaz. Kaçıklık rijit üyeye (dikme) verilir |
| K-2 | Kaçıklığın dikmeye etkisi (TAHMİN) | e ≈ 54 mm (kol-2 ekseni x 87 ↔ dikme ekseni x 35): burulma ≈ 7,6 kN × 0,054 = 0,41 kN·m → □70×2 τ ≈ 22 MPa; eğilme ≈ 6,0 kN × 0,054 = 0,32 kN·m → σ ≈ 27 MPa (W ≈ 12,0·10³ mm³). İç boru (tepe) τ ≈ 26 MPa | Dikme LC-K4 oranı 1,270 → payın bir kısmını yer; Deniz kaçık modelle (v13.coz_x_kacik) doğrular |
| K-3 | X orta mafsalı | Kol-1 ↔ kol-2 aralığı 2 mm: Ø10 pim, ara pul Ø20×2 (SD-PM-11) | "Ara burç" adı yalnız bu pul için kullanılır |
| K-4 | R-8 güncel | X parçalarının x_max ≈ 117 → **alt yük kısa uçta palet ucundan ≥ 120 mm geri** (şartname v1.4 §14.3-8) | Emre x_max'ı modelden raporlar |
| P-5 | Dikme pimi | **Ø14 → Ø16** (SD-PM-01 rev B, h11); dikme delikleri **Ø16,5 (+0,2/0)**, konumlar/adım aynı (92 + k·125, yuva z 908); SD-PM-02 kapak deliği Ø16,6 | P8 servis 0,6·t·d·f_y/F, 4 duvar (iç boru da 2 mm → dış yuva pulu tek başına yetmez): 0,998 × 16/14 ≈ **1,14** ≥ 1 (TAHMİN). e1 = 45 ≥ 1,2·d0 = 19,8; p1 125 ≥ 2,2·d0 = 36,3. Alternatif iç boru t 2,5 (+1,8 kg) RED |

### 5.5 a1.8 (2026-12-03) — Deniz rev B doğrulaması sonrası (KARAR; Emre + Deniz'e 00:42 mesajla)
Durum: ONAYSIZ (el hesabı + çerçeve modeli, `analiz/sonuclar/revB_detay.md`; test 6 / FEA bekliyor; Ayşe denetimi bekliyor). Geometri DEĞİŞMEDİ; yalnız şartlar ve ön kontrol değerleri güncellendi.

| No | Konu | Değer | Gerekçe |
|---|---|---|---|
| M-7 (rev) | Manşon ön kontrolü | X yüzü **2,15** (2,7 TAHMİN iptal), bacak 3,11, kulak–manşon kaynağı 4,72 / 6,48, Tablo 3.9 a 1,73 → GEÇER | Deniz: plaka ucu halka ucuna 10 mm → bir uçta yayılım yok; halka sınıf 1 (b0/t0 24,3, c/t 21,3 ≤ 27,0) |
| M-4a (aday, rev C) | Halka alt ucu | z 10 → z 3, SD-AY-01'e çevre kaynak (X yüzü ≈ 3,1, +0,04 kg) — **bu gece uygulanmaz** | 2,15 ≥ 2,0 geçiyor; boru–plaka a1,5 dikişine erişim sorusu (Emre); test 6 sonucu 2,15'i doğrulamazsa uygulanır |
| K-2 (rev) | Kaçıklığın dikmeye etkisi | e_x 52 mm; **burulma T = e·F_y = 0,32 kN·m, eğilme M_y = e·F_z = 0,46 kN·m** → □70 τ 17 / σ 39 MPa; A tepe iç □65 τ 20 / σ 45 MPa; çerçeve dikme oranı 1,155 → 1,126 | a1.7'de bileşenler ters atanmıştı (Deniz düzeltmesi) |
| K-5 | SD-BK-05 bağlantısı | Kutu–manşon U kaynağı a2 2,91; manşon +x yüzü 2,17 (sınırda); kutu 19,4 → GEÇER | test 6 kapsamına BK-05 yönü de eklenir |
| P-3 (rev) | Pençe çekme şartı | **≥ 19,2 kN** (2 × 9,58 kN, LC-K4 boş ünite, kaçıklık dahil, tutucu); 18,1/18,3 iptal | Deniz rev B çerçeve; palet çivi sökülmesi sınırı okunmadı → pençe çekme testi (gerçek EUR palet köşesi) |
| M-3b | SD-BK-04 iptal (Emre önerisi a) | B'nin dış yarım manşonu = **SD-BK-03-1** (kulaksız; A ve B ortak stok, L73×73×3 L180). B dikmesi: 2 × SD-BK-03-1 (biri BK-03 grubunda kulaklı) | Geometri özdeş → parça çeşidi −1 (ölçüt 5) |
| K-6 | SD-BK-05 iç plaka (Emre önerisi b) | SD-BK-05 kalem 1 = **SD-BK-03-2** (37×60×4 Ø10,5) | Ortak parça |
| M-4b (rev C sırası, Emre) | Halka z 3 uygulanırsa | Önce boru–plaka a1,5 (+ görsel muayene), sonra halka alt iç köşesinde 3×45° pah (dikişi örter), halka plakaya oturur, dış çevreden halka–plaka a2. B'de SD-BK-03-1 dış kanatları plaka kenarı dışında → orada yalnız alın | Emre 00:50 cevabı |
| P-2 (rev) | Pençe dış yüz | Bacak **t8 × b100** (palet x = 0 dış yüzünde, çıkıntı 8 = bütçe, istisna yok); tırnak 65 × 100 × t10 palet içinde (enine tahta altı, z −54…−44); kalınlaştırma YALNIZ +x (palet içi) | §14.3-7 (≈ 13 mm/yüz); Emre seçenek (2), (1) istisna RED, (3) AK2 rev C alternatifi |
| P-6 | Pençe büküm takviyesi (ZORUNLU) | Büküm köşesinde +x tarafında **2 × t8 üçgen köşe lamı ≥ 40×40** (b100'ün iki kenarında); bacak palet dış yüzüne **sıfır boşlukla** oturur (moment temasla çifte dönüşür) | Deniz: takviyesiz büküm SF 1,04, tırnak kökü 1,69 (W_el) → RED; lamlarla ≥ 3 (TAHMİN, T kesit); ahşap 2,95 MPa ≤ 3,75 GEÇER; e ≈ 36 mm TAHMİN → Emre'nin moment kolu ile güncellenir |
| P-5 (rev) | Dikme pimi Ø16 | P8 servis **1,109** (H1750), H1000 1,31 → GEÇER | Ø14: 0,998 |

### 5.6 a1.9 (2026-12-04) — SD-DK-03 köşe başlığı, X/bacak uçları, kollar, ünite bağlantısı, katlı poz (KARAR; Emre'ye ≈ 00:50, Ayşe'ye ≈ 00:55 mesajla)
Durum: ONAYSIZ (Deniz bu gece yok → bütün yük kontrolleri TAHMİN; Ayşe denetimi bekliyor). Genel yapı ve kinematik: `docs/genel-yapi.md`.

| No | Konu | Değer | Gerekçe |
|---|---|---|---|
| S-1 | X ve bacak kesiti | **□50/44/38 × 2,5, n3** (adım 6, 0,5 mm/taraf boşluk; EN 10305-5 özel ölçü 44/38, TAHMİN tedarik). Yatay kol **□40/35 × 1,5, n2**. §2'deki □50/45/40 × 1,5 ve □30/25 rev A'dan kaldı, **iptal** | v13 analiz bazı (`tarama_V2_v13_D70`, BOM 2,46 = 2,5 − 0,04). t 2,5'te adım 5 olursa boşluk 0 kalır, geçmez (Emre). Parametreler XC_T ve XC_ADIM |
| C-1 (rev) | Başlık yapısı | **SD-DK-03A** (A tepesi) ve **SD-DK-03B** (B tepesi) ayrı kaynaklı gruplardır (Emre önerisi). Gövde: kovan □72×3 (iç 66), z H−42…H (H1000'de alt ucu 958, C-5 sağlanıyor); kapak t3 z H…H+3; duvar kapaktan 60 mm yukarı, iç üst kenarda 3×45° pah ve R3. Ortak alt parçaların numaralarını Emre verir | A tepesinde kol-2 kaçık çatalı, B tepesinde kol-1 düz çatalı var. Bu yüzden ayna/döndürme ile ortak grup olmaz |
| C-3 (rev) | Duvar | **t3; iç yüz palet dış yüzünden 5 mm dışarıda (−5), dış yüz −8** (A: −x, −y; B: −x, +y) | 6.3.3: iç ölçü 1210, yani her tarafta 5 mm; dış yüz bütçesi 8 (§14.3-7). Emre'nin önerdiği −5…−1'de iç yüz −1 kalıyordu → RED |
| C-8 (rev) | Başlık ↔ iç boru | Ø10 tutsak pim SD-PM-10 y ekseninde, z H − 21; geçtiği yer: kovan + iç boru + **iç tapa SD-DK-03-2** (□60×3, L ≤ 78). **SD-DK-02 rev C:** üstten 21 mm'de ±y yüzlerinde 2 × Ø10,5 delik (A/B ortak kalır) | X ve köşe arayüzü zorunlu kılıyor (Sami talimatı 3). Tapa iç boru duvarını arkadan destekler; kovan yüzü 42 mm boyunda ve tek başına yüz eğilmesi taşımamalı (TAHMİN, Deniz) |
| C-6 (rev) | Tepe çatalları | 03A: kol-2 kaçık çatalı, plakalar x 57–61 / 113–117 ve y 75–110, pim y 92, z H−30; kapak kaçık çatalın üstünü kapatır (x ≤ 117, y ≤ 112). 03B: kol-1 çatalı x 5–9 / 61–65 (alttaki A X çatalıyla aynı düzlem), y 690–725, pim y 708. İkisinde de yatay kol çatalı +x yüzünde, plakalar y 9–13 / 57–61, pim ekseni y, x 90 (TAHMİN; kol pim tablosunda 92), z H − 17. Çatal plakaları kapak üstünü (H+3) geçmez | Kulak plakaları hem kovana hem kapağa kaynaklıdır |
| C-4 (teyit) | Seviye | Kapak üstü = kol üstü = **H_gerçek = 1003 + 125k** (k = 0…6); iç boru tepesi 1000 + 125k | Ölçü zinciri: `genel-yapi.md` §4 |
| K-1 (rev) / I-10 (rev) | X/bacak uçları (SD-BK-01) | Çapraz burç Ø16×2,75 L50 (Ø10,5) kaynaklı (Emre). **Alt uç (□50): burç, boru ekseninden 8 mm kaçık; pim dikme tarafında kalır.** Böylece katlı pozda boru iç kenarı ≥ 75 olur (manşon 73). Uç yarıçapı dikme tarafında R ≤ 17. Üst uçta (□38) kaçıklık yok, çatal iç açıklığı 40. Çakışma 0–90° bütün açılarda raporlanır | Pim manşon yüzünden 19 mm uzakta, □50'nin yarı genişliği 25. Bu yüzden düşey katlı X ya da bacak manşona yaklaşık 6 mm girer. Kaçıklık momenti ≈ 9,75 kN × 8 mm = 78 N·m (≈ 9 MPa, TAHMİN) |
| I-09 (rev) | Kademe delikleri | **25 mm sürekli perforasyon İPTAL.** Yerine her H için hesaplanmış delikler (dikmeyle aynı renk kodu) + X'te katlı konum için taşıma deliği (gri). Adım ≥ 2,2·d0, e1 ≥ 32, konum ±0,3 (birikimsiz). Delik tablosunu Emre çıkarır | B'nin y konumunu X boyu belirler. 25 mm adım L_X(H)'yi tutturamaz → pimlenemez ya da B ±20 mm kayar (Emre). Delik sayısı azalır, bu analiz için güvenli yönde |
| L-1 | Boylar (pimden pime) | X: y 92 ↔ 708 (616), z 50 ↔ H−30 → **1107,2 / 1213,0 / 1322,3 / 1434,0 / 1547,9 / 1663,3 / 1780,0**; katlıda **922,0**. Bacak: (x 92, z 150) ↔ (x 600, z H_g − 60) → **941,8 / 1049,2 / 1160,1 / 1273,7 / 1389,2 / 1506,2 / 1624,5**. Kol: x 92 ↔ 1108 = **1016** (sabit) | Geometri hesabı (Kerem) |
| K-3 (rev) | X orta mafsalı | **İPTAL.** Kesişimde 2 mm aralık, pim ve pul yok (parça −2, kurulum adımı −1) | Analiz modelinde kollar kesişimde bağlı değil (`cerceve_modeli`). Teleskopla L/2 noktası her H'de değişiyor, sabit delik açılamaz |
| KL-1 | Yatay kol | **Ünitelere menteşeli değil. İki ucu pimli, sökülebilir kol** (set başına 2; her ünite kendi kolunu park klipsinde taşır). Uçlar: □40 ve □35 çatala doğrudan girer (iç açıklık 44), açık konumda tek kilit pimi. **Simetrik:** iki yönde de takılır; düğüm braketi x 600'de, dış kademede, kolun altında (6.3.5). Pimler kola tel halatla bağlı (tutsak, TAHMİN) | Menteşeli kol katlıyken A'nın +x yüzünde aşağı sarkar ve z 892–924'te yay gövdesine (x 70–170, y 19–51) çarpar. Aynı y düzleminde bacakla da çakışır. Kol üstte (K-r) katlanırsa zarf yüksekliği 1660 olur; uzatma kulağı (x > 227) kullanılırsa moment büyür → ikisi de RED |
| KL-2 | Bacak düğümü | İki bacak **tek Ø10 pim** kullanır. Bacak üst uçlarında t8 dil, kol eksenine göre −5 / +5 kaçık (çatal iç açıklığı 18). A-bacağı ile B-bacağı **aynı parçadır** (dil yerel −y'ye 5 mm) | Parça çeşidi −1. Dil kaçıklığı 5 mm, moment küçük (TAHMİN) |
| U-1 | İki ünite bağlantısı | Uzun kenar başına 2 pim: (1) kol ucu → karşı ünitenin B başlığındaki +x çatalı, (2) karşı ünitenin B-bacağı → kol düğümü. Set başına toplam 4 bağlantı pimi + 2 kol kilit pimi. Hepsi Ø10, SD-PM-10 | Ayrı bir "bağlantı pimi" parçası yok; ünitelerin bağlantısını kollar sağlar |
| F-1 | Katlı poz | H1000 (k = 0); B, A'ya kayık (yüzler arası 105, B ekseni y 210); X pimli (922, gri delik); bacaklar yukarı katlı, kendi dikmesinin +x yüzüne paralel (tepe ≤ 880; tutucu bacakta olur, dikmeye parça eklenmez); kol kısaltılmış (≈ 700), park klipsi x 117–220 bandında (yerini Emre önerir); pençe ünitede kalır | Zarf TAHMİN ≈ 235 × 261 × 1063 (pençe hariç) ile 1114 (pençe dahil) → **65–68 L**, en uzun 1063–1114. Emre modelden ölçer |
| R-15 (yeni) | X pim kaçıklığı (y) | X pimleri dikme ekseninden y'de 57 mm içeride. Analiz eksenden eksene 730 alıyor, gerçek açıklık 616 → X eksenel kuvveti **× 1,156 (H1750) / × 1,117 (H1000)**; dikmede ek moment F_z × 57 mm | Ayşe oranı teyit etti. Etkisi (TAHMİN, Ayşe): X yüzü 2,05 → ≈ 1,77, BK-05 +x 2,12 → ≈ 1,83, X kademe pimi P10 1,026 → ≈ 0,95 → **Deniz yeniden koşusu zorunlu** |
| M-4a (rev) | Halka z 3 + taban kaynağı | **Öne alındı (rev C, KARAR).** M-4b sırası geçerli; halka sacına "t 3,0 −0/+0,2 (EN 10143 dar tolerans)" notu. BK-05 +x yüzünü de kapsamalı | Ayşe K-3 (t_cor ile 1,97) ve R-15. Dikme revizyonunu X arayüzü zorunlu kılıyor (Sami talimatı 3) |
| Q-1 | Ayşe K-1…K-4 | K-1 (b): doğrusallık ≤ 0,3/1000 + kaynak sonrası tam boy □65,3 geçer mastarı (resim notu), prototipte test 5. K-2: b0 = 76 (tutucu). K-4: kutu → manşon a2, plaka–plaka a2,5; L73 bacak 73 +0/−0,5 | `docs/denetim-2026-12-04.md` |
| C-8 (rev 2) | Başlık kilidi | SD-PM-10 başlıkta **iptal** → **SD-PM-12 V-yaylı buton kilidi Ø10**, tapa içinde, iki uçlu (±y), dışarı çıkıntı 0; A ve B'de aynı. Başlık yalnız X üst ucu sökülünce çıkar (servis) | 03B'de pim başı ve halkası kol-1 üst ucuna çarpıyordu (Emre `cakisma_X.json`); başka giriş yönü yok (duvarlar ve kol çatalı). Buton yükü R-21 (Deniz) |
| K-5 (rev C) | SD-BK-05 sırtı | **Kaldırıldı** (BK-05 rev C). Kutu: iç ve dış plaka + kanat + 2 kapak + uç plakası | Kol-2 alt ucu (kaçık burç, R17) sırta 2 mm giriyordu (H1000, H1750, katlı). Kapalı kutu açık kesite döndü → R-20 (Deniz) |
| E-2/E-4 | Ayşe DK-03 bulguları | Duvar iç yüzü 5 +0/−0,5 (dış yüz en kötü −8); kovan–kapak a1,4; E-1 kovan yüzü → R-17 kritik (yedek: kovan □72×3 ya da plaka #1'i kapak + tapaya bağlamak) | `docs/denetim-2026-12-04.md` §8 |
| X-4 | X kesişim aralığı | 2 → **5 mm**: kol-2 düzlemi +3 (x 65–115); BK-05 plakaları x 60–64 / 116–120 (rev C), DK-03A X çatalı +3 (rev B); **R-8 ≥ 128**. Rev C setinde uygulanır (bu gece değil) | Ayşe §9: çatal oynaması ±1 mm/uç ve doğrusallık 1,1–1,8 mm toplamda > 2 → temas ve boya aşınması |
| X-1/X-2 | X kaynak ve not | Burç–boru a1,7 (≤ 0,7·2,5); kaçık burç momenti ≈ 90 N·m (R-15 ile) | Ayşe §9 |

  
### 5.7 a2.0 (2026-12-05) — R-15 yeniden koşusu sonrası (KARAR; mesaj yok, Emre/Deniz bir sonraki gece `docs/kararlar.md` K-25…K-33'ten okur)
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| I-01 (rev) | Dikme teleskop | Dış □70×2,0 / **iç □64,5×2,5** (EN 10305-5 özel, ±0,25). Çap boşluğu nom. 1,5, min ≈ 0,5, maks ≈ 2,4 (TAHMİN, Elif §6) — δ_max ve S_b Deniz kontrol eder. İç ölçü 59,5 | K-26; Elif R-11; Deniz revC_R15 §5 |
| C-10 | Başlık iç tapası | SD-DK-03-2 tapa □55×3 (iç 59,5'te 2,25/taraf); Ø10,5 başlık deliği konumu aynı; SD-PM-12 grip boyu +0,5 kontrolü (Emre) | K-26 |
| X-5 | X / bacak kademe pimi | Ø12 (delik Ø12,5 +0,2/0), adım ≥ 28, e1 ≥ 15; X: SD-XC-01/02/03, bacak: SD-KL-11/12/13. Kol, düğüm, başlık, U-1 bağlantı pimleri Ø10 | K-28 |
| X-6 | X alt ucu burcu | Ortalı (kaçıklık 0); katlı pozdaki 6 mm manşon çakışması manşon/halka kesilmeden çözülür (Emre önerir) | K-29; Deniz R-18 |
| K-7 | Kol katlı | Pim–pim 645, kovan ↔ dış boru ucu 5; SD-KL-02 D3 pim B'den 95; kol uç pimi başı −a (≤ 8 mm çıkıntı bütçesi) | K-25, K-30 |
| B-10 | Bacak düğüm dili | t8 × b28, e1 16 / e2 14, Ø10,5 | K-25; Deniz Tablo 3.9 a 1,14 |
| R-15 (kapandı) | X pim kaçıklığı | Gerçek oran ×1,064 (H1750) / ×1,025 (H1000); asıl etki dikmede (57 mm × F_z) → R-22 | Deniz revC_R15 |
| R-22 (yeni) | Dikme eğilmeli basınç | X üst pim kaçıklığı 57 mm → dikmeye M ≈ 0,55 kN·m. Rev D: kaçıklık ≤ 30 hedefli geometri (Emre) + Deniz koşusu | K-33 |

### 5.8 a2.1 (2026-12-06) — Paket B (KARAR K-34…K-39; Emre ve Deniz'e mesajla, sonraki gece uygulanır)
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| I-01 (rev 2) | Dikme teleskop | Dış SD-DK-01 **□70×2,5** (iç 65) / iç SD-DK-02 **□63,4×2,5 ±0,25** (iç 58,4). Çap boşluğu nom 1,6 / min 0,52 / maks ≈ 2,6. Doğrusallık ≤ 0,3/1000 ve kaynak sonrası mastar korunur (mastar ölçüsü Emre yeniden hesaplar: □64,5 → ≈ □64,2, TAHMİN) | K-34, K-36; Emre geçme hesabı; Elif R-11 |
| C-11 | Başlık kovanı | SD-DK-03A/B kovan **□70×2,5 L42** (dış boru stoğu). Kovan iç 65 ↔ iç boru 63,4. Tapa □55×3 (1,7/taraf), Ø10,5 başlık deliği ve SD-PM-12 aynı. **R-17 ≥ 2,0 şartlı** | K-37 |
| X-7 | X iç kademe | SD-XC-03 **□38×3,0** (iç 32); X orta □44×2,5 ↔ □38 geçme değişmez. Kademe deliği Ø12,5 (K-28): düz yüzey 38 − 2·6 = 26 ≥ 12,5 ✔ (R_dış 2t = 6, TAHMİN) | K-34 |
| X-8 | X üst ucu | Dil t8 uç (D-1/D-3): **B e_y 51; A e_y 42, e_x 55**. D-2 iptal | K-34, K-40 |
| X-9 | X alt ucu | Ortalı burç, alt pim **y 100 (A) / 700 (B), e_y 65**; kulak SD-BK-03-3 45×60×4; BK-05 plakaları y 73–118; X dış kademe 728 | K-29 (Emre çözümü) kabul |
| X-10 | X uç pimi | Ø10 (SD-PM-10). Yatak: üst dil t8, alt burç ≥ 50; t2,5 boru duvarı yatak olamaz | K-39 |
| KL-3 | Kol düğümü | SD-KL-01 kolu saran **manşon t2 L60** (□44×2 ya da t2 büküm); 2 × t4 düğüm plakası manşona; manşon–kol çevre dikişi a ≤ 1,0; pim kaçıklığı 40 kalır; çatal iç 19 +0,5/0 | K-38; Ayşe KL-2 |
| B-11 | Bacak iç kademe | SD-KL-13 □38×2,5 kalır (X'ten farklı et → stok etiketi/renk ayrımı, poka-yoke) | Deniz: bacak α ≥ 4,4 |

### 5.9 a2.2 (2026-12-07) — v0 şartlı dondurma (K-43…K-46; mesaj yok, Emre/Deniz sonraki gece okur)
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| C-11 (rev 2) | Başlık kovanı | **□72×3 L42** R6, iç 66 ↔ iç boru 63,4 (çap boşluğu nom 2,6). B üst pim e_y 52 | K-45 |
| X-11 | X kolu varyantı | SD-XC-01A/B, -03A/B: delik konumu kol başına; fabrika montajı, damga + renk | K-44 |
| KL-3 (rev 2) | Kol düğümü | SD-KL-01-4 U t2,5 L60, iç 40,5 +0,3/0, üst açık; plakalar a1,4; manşon–kol 2 × L60 a1 | K-45 |
| I-01 / X-12 | Bindirme boşluğu | Bindirme iki ucunda sınırlayıcı (SD-DK-05, SD-XC-05): etkin δ dikme ≤ 2,0, X ≤ 1,0; min boşluk dikme 0,52 / X ≈ 0 → esnek; boruya yeni işlem yok. AÇIK | K-43 |

### 5.10 a2.4 (2026-12-08) — kurulum sırası ve hareket boşlukları (K-49…K-52; Emre'ye 12-09 kartıyla)
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| B-10 | Pençe ↔ B açılması | Sıra: A pençe → X katlı pimleri → B açılır → B pençe → iç borular. T-14.1 dikme başına; T-14.1b: A pençesi kilitsizken X katlı pimi çekilemez (mekanizma açık) | K-49 |
| X-13 | SD-XC-03 üst uç ↔ SD-DK-01 (hareket) | Plaka kenarı 4 × 45° pah, hareket boşluğu ≥ 3 mm (`--cakisma`) | K-50 |
| I-13 | SD-DK-02 alt ucu ↔ palet üst tahtası (B kayarken) | 3 × 45° pah, z değişmez (3 mm) | K-51 |
| I-12 (rev 1) | Kurulum anı zarfı | Kullanım zarfından dar olamaz (hedef); bugün 752 mm (S-21.4): halka dış yüze, kol park köşe izine/dış yüze. Dikme konumu Sami kararında (§21.5) | K-52 |

## 6. a2.5 (2026-12-09) — DD-L8 ince dış dikme: parça ağacı ve arayüz taslağı (KARAR K-56; Emre'ye 12-09 ≈ 00:30 mesajla)
Kaynak: şartname v1.11 §22 (Sami S-a/S-b/S-c), Deniz `dis_dikme_fizibilite.md` §5. **Taslak:** geometri Emre'nin 12-09 katı modeliyle, kesitler Deniz'in 12-09 PyNite tam çerçevesiyle kesinleşir. §1–§5 (iç köşe, paket B) **arşivdir**; pim/yay/etiket/pençe kam bilgisi yeniden kullanılabilir.

### 6.1 Yeni alt montaj kodları
| Kod | Alt montaj |
|---|---|
| DD | Dış dikme grubu (L dikme, orta ek, oturak bileziği, köşe pedi, kavrama/ayak) |
| XL | X çekme lamaları |
| UB | Üst bağlantı (kısa uç üst kiriş, uzun kenar basma çubuğu) |
| PM | Pimler (mevcut kod, 11'den devam) |

### 6.2 Parça ağacı (DD-L8, ünite başına; set = 2 ünite) — kütle TAHMİN (Deniz 12-07 el hesabı), CAD kütlesi Emre
| Parça no | Ad | Adet/ünite | Kesit / ölçü (taslak) | kg/adet (TAHMİN) | Elle taşıma birimi |
|---|---|---|---|---|---|
| SD-U-00 | Ünite DD-L8 | 1 | — | ≈ 61 | 3+ birim (§22.3) |
| SD-DD-01 | Dikme alt | 2 | L80×80×8, ≈ 1027 | ≈ 9,8 | dikme modülü |
| SD-DD-02 | Dikme üst | 2 | L80×80×8, ≈ 1027 | ≈ 9,8 | dikme modülü |
| SD-DD-03 | Orta katlanma eki | 2 | Yarım bindirme plakası + gömme pim | ≈ 1,0 | DD-01/02 ile |
| SD-DD-04 | Oturak bileziği | 2 | Kısa uç kanadını saran U/kutu, duvar t3, 2 × Ø10 | ≈ 1,2 | dikme üstünde |
| SD-DD-05 | Köşe pedi / başlık | 2 | 80 × 80 ped, z ≥ H − 20 | (DD-04 içinde) | DD-04 ile |
| SD-DD-06 | Köşe kavrama / ayak | 2 | ≤ 14 / 9 mm sac, konsept açık | ≈ 1,5 | dikme altında |
| SD-XL-01 | Kısa uç X lama | 2 | 40×3, H'ye göre renk kodlu delik | ≈ 1,9 | lama demeti |
| SD-XL-02 | Uzun kenar X lama | 2 (set başına 4) | 30×3, iki üniteyi bağlar | ≈ 1,55 | lama demeti |
| SD-UB-01 | Kısa uç üst kiriş | 1 | 15×80×2 → **zarf ihlali, ≤ 12 kalınlık ya da z ≥ H − 20 içeride** (açık) | ≈ 1,7 | — |
| SD-UB-02 | Uzun kenar basma çubuğu (yarım) | 2 | L60×40×4 × 600 | ≈ 1,8 | lama demeti |
| SD-UB-03 | Basma çubuğu orta eki | 1 (set başına 2) | 2 pimli ek | (TAHMİN) | — |
| SD-PM-11 | Bilezik pimi | 4 | Ø10, tutsak, renk kodlu | — | — |
| SD-PM-12 | Lama pimi | ≈ 8 | Ø10, tutsak | — | — |
| SD-PM-13 | Orta ek pimi | 2 | gömme | — | — |

### 6.3 Arayüz tablosu (DL-…)
Koordinat §2 (z = 0 alt palet üst yüzü; zemin z = −144). Dışa taşma palet yüzünden ölçülür: kısa uç x < 0 (ü1), uzun kenar y < 0 ya da y > 800.
| No | Arayüz | Bağlantı | Ölçü / tolerans / boşluk (taslak) | Kaynak / durum |
|---|---|---|---|---|
| DL-0 | Bütün DD-L8 ↔ dorse zarfı / yük zarfı | — | Mutlak uç ≤ 19, yan ≤ 13; **tasarım uç ≤ 14, yan ≤ 9**. Ayak izi içinde z 0…H − 20 boş; içeride yalnız z ≥ H − 20 (ped z = H temas, diğer parçalar ≤ H − 5) | §22.2, K-53 |
| DL-1 | SD-DD-01/02 L ↔ SD-DD-04 oturak bileziği | Kayar geçme + 2 × Ø10 pim (eksen x), 125 adım, renk kodlu | Kısa uç kanadı x −11…−3; bilezik duvarları x −14…−11 ve −3…0 (iç duvar palet yüzüne değmez, ≥ 0); kayma boşluğu 1,0 mm/taraf (galvaniz + L kanat toleransı, EN 10056-2 DOĞRULANMADI, TAHMİN); delik Ø10,5, pim Ø10 h11; e1, p1 §13 kuralı (Deniz). Bilezik uzun kenar kanadına dokunmaz | Deniz 12-07 §5; açık: bilezik burulma/eksantrik FEA |
| DL-2 | SD-DD-01 L ↔ SD-DD-06 kavrama/ayak; ayak ↔ zemin/palet köşe takozu | Ayak zemine basar (düşey yük zemine); kavrama yalnız yanal tutma + ankraj | Ankraj ≥ **22,2 kN**/köşe (K-61; §16 19,2 kN DD-L8 için yetmez); zarf 14 / 9; çatal açıklıkları açık kalır; pençe kam/sıra kuralı (§15.2 T-14.1: ankraj kilitlenmeden bilezik H1000 üstüne çıkmaz — DD-L8'e uyarlaması Zeynep) | Konsept açık (Emre/Deniz 12-10) |
| DL-3 | SD-XL-01/02 lama uçları ↔ dikme | Pimli dil (SD-PM-12 Ø10, gömme baş) | **L kanadında yarık açılmaz** (tercih; kesit kaybı). Üst uç SD-DD-04 bilezik dilinde (H ile hareket eder; lamada renk kodlu delik), alt uç SD-DD-06 dilinde. Diller L kanadı ucunun ötesinde (kısa uçta y > 80 / y < 720, yanda x > 80 / x < 1120), L ile aynı düzlem zarfında. Kalınlık bütçesi: yanda 8 mm düzlem (y −9…−1): dil t4 + lama t3 = 7; lama kesişiminde 3 + 3 = 6. Kısa uçta x −14…0 (14) | K-56; Deniz 12-07 risk 2 |
| DL-4 | SD-DD-01 ↔ SD-DD-02 orta katlanma eki (SD-DD-03) | Yarım bindirme + gömme pim (menteşe ya da sökülür ek, Emre önerir) | Zarf 14 / 9 içinde; **ek üst kenarı en alçak bilezik (H1000) alt kenarından ≥ 10 mm aşağıda**; M_Ed ≈ 0,5 kN·m (Deniz 12-07, TAHMİN); eğilme rijitliği sürekli L'nin ≥ %80'i (TAHMİN, Deniz doğrular); katlı en uzun ≤ 1100 | K-56; FEA (Deniz) |
| DL-5 | SD-UB-02 basma çubuğu ↔ iki ünite (ü1 ↔ ü2) | Uçlar bilezik/ped düğümüne pimli, ortada SD-UB-03 (2 pim) | İçeride yalnız z ≥ H − 20 ve üst ≤ H − 5 (üst palete değmez); dışarıda y ≥ −9. Örnek: 60 kanat düşey dış düzlemde, 40 kanat yatay içeride z H − 9…H − 5 (Emre doğrular; DL-3 üst dilleriyle çakışma kontrolü). N 3,7 kN, α 7,77 (kaba) | Deniz 12-07 §4 |
| DL-6 | SD-XL-02 uzun kenar lama ↔ iki ünite | İki ünite yerleşince takılır | Lama takılmadan istif yüklenmez (sıra kilidi şartı, Zeynep); yanlış delik → gevşek lama görünür (poka-yoke, TAHMİN) | §22.7-7 |
| DL-7 | SD-UB-01 kısa uç üst kiriş ↔ iki bilezik | Pimli | x bütçesi 14 → 15×80×2 **sığmaz**: seçenek (a) ≤ 12 mm yassı kutu dış düzlemde, (b) içeride z H − 20…H − 5 yassı (15 mm yükseklik). Emre seçer, Deniz kontrol | Açık |
| DL-8 | Komşu set ↔ komşu set | Temas yok (form kilidi temas yüzleri) | Yan: karşılıklı zarflar arası ≈ 8 mm; boy: ≥ 10 mm. LC-F2 yeniden (Deniz) | §22.2-5 |


### 6.4 a2.5 düzeltmesi (2026-12-09, K-58; Emre'nin sorusu üzerine)
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| DL-3 (rev 1) | X lama uçları ↔ dikme | **X üst düğümü dikmede SABİT: §2 z = 1750 (palet üstünden; H1750 bilezik seviyesi, L tepesi 1810'un 60 altı, konsol yok), H'den bağımsız. Dikme t8 (t7 burulmada S 2,00 sınırda, Deniz 12-09).** Her X = 4 özdeş yarım lama + çapraz noktasında **SD-XL-03 orta düğüm plakası t4** (yarımlar plakanın aynı tarafında, uçları plakada biter; plaka 4 + lama 3 = 7 ≤ 8). Yarım boy ≈ köşegen/2 (yan ≈ 1100, kısa uç ≈ 1000) → katlı ≤ 1100. Bağlantılar dikme iç yüzüyle hizalı "P düzlemi"nde (yan y −5…−1, kısa uç x −7…−3; Emre önerisi, ONAY). Sabit üst düğüm parçaları ayak izine giremez (H1000'de üst yük bölgesi). Yedek (Deniz RED verirse): halat Ø6–8 + gerdirme, renk kodlu boy | Emre 12-09: hareketli düğümde lama 1435→2049 mm, tek parça olmaz; 2 parçada ek çapraz noktasına düşer |
| DL-1 (ek) | Bilezik görevi | SD-DD-04 yalnız ped + SD-UB-01/02'yi taşır (H ile hareket eder; UB boyları H'den bağımsız) | K-58 |
| DL-0 (ek) | Zarf ölçümü taslak | Emre beklentisi x 16 (bilezik pim başı) / y 9,5 (lama pim başı): mutlak 19/13 içinde, tasarım 14/9 dışında → taslak kabul, pim başı gömme/kısa ile düzeltilecek | K-58 |
| — | Numara eşlemesi | Emre önerisi SD-DL-xx yerine a2.5 numaraları; ped SD-DD-04-1 (kaynaklı alt parça); tek Ø10 pim SD-PM-11, **SD-PM-12 iptal**; yeni SD-XL-03 | K-58 |


### 6.5 a2.5b (2026-12-09, K-60) — K-58 sabit üst düğüm İPTAL
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| DL-3 (rev 2) | X lama üst ucu ↔ dikme | **X üst ucu bilezik düğümünde (H ile hareket eder).** Her X = 4 yarım lama + çapraz noktasında SD-XL-03 orta düğüm plakası (K-58'den korunur); **yarım boy H'ye özgü, renk kodlu takım** (pim-pim kısa uç 520–869, uzun kenar 665–975 mm, en uzun parça 1004,9; Emre `ozet_DDL8.json`, üst düğüm H − 45, alt z −100 — DÜZELTME İ-44: önceki 814–1102 / 680–946 yanlış düğüm varsayımıydı). Takım sayısı (7 ya da 4 kademe) Sami kararı. Üst dil: kısa uçta bilezik gövdesinde (y ≥ 76, x −7…−3); uzun kenarda bilezik L-levhayı sarmadığından **SD-UB-02 dikey kanadının ucunda (x ≈ 175, P düzlemi)**, yük yolu UB-02 → ped pimi → bilezik (kaçıklık: Deniz kontrol eder; Emre önerisi, geçici ONAY). Yedek: halat Ø6 + gergi | Deniz 12-09: sabit düğümde t8 dikme S_b 1,60 / 1,62 / 1,80 / 2,30 (H1000…H1750, LC-K4y, M 1,85 kN·m) RED; bilezik düğümünde 3,44 / 4,35 / 4,00 / 3,76 GEÇER |
| — | CAD durumu | Emre'nin 12-09 modeli (`cad/montaj_DDL8.py`) **K-58 düzenindedir** (yarım lamalar 994,8 / 890,0 tek takım) → K-60'a revizyon gerekir | Emre 12-09 (9341304) |


### 6.6 a2.5c (2026-12-09, K-62) — çatal açıklıkları
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| DL-2 (rev 1) / DL-3 (rev 3) | Alt diller, kavrama ↔ EUR palet | **SD-DD-01 alt X dilleri ve SD-DD-06 kavrama yalnız köşe takozu yüz izinde: kısa uçta y ≤ 100, uzun kenarda x ≤ 145 (takoz 145 × 100), z takoz bandı (−122…−44) ve altı/üstü tahta bölgesi; çatal açıklıkları (kısa uç y 100…350, uzun kenar x 145…527,5, z −122…−44) tamamen açık.** X alt düğümü takoz yüzüne taşınır; lama açısı değişir → Deniz yeniden koşar. Kavrama tutunma yeri takoz/köşe tahtası (ankraj ≥ 22,2 kN) | İnceleme İ-35 |

### 6.7 a2.6 (2026-12-10, K-64, K-65)
| No | Arayüz | Karar | Kaynak |
|---|---|---|---|
| DL-0 (rev 1) | Zarf | Tasarım zarfı **uç ≤ 16 / yan ≤ 11** (K-59, §22.2a); mutlak 19 / 13. 12-10 "14/9" yazımı hatalı | K-65 |
| DL-1 (rev 1) | L ↔ SD-DD-04 bilezik delik kolonu | **Yalnız 4 konum: H1000 / H1250 / H1500 / H1750** (250 adım); ara kademe deliği yok (poka-yoke) | K-64 (varsayılan, Sami onayı bekliyor) |
| DL-2 (rev 2) | Kavrama / ankraj ↔ EUR palet | **v0.2'de SD-DD-06 yok** (köşe takozu izinde tutunma alanı yok). Ankraj ≥ 22,2 kN (K-61) yolu AÇIK (Deniz). Takoz kelepçesi ve palete delik RED | K-65 |
| DL-2/3 (düzeltme §6.6) | Çatal açıklıkları | Kısa uç: y 100…350 ve 450…700, z −122…−44 (enine tahta altı). **Uzun kenar: x 145…527,5 ve 672,5…1055, z −122…−22** (enine tahta yalnız blok üstünde; çatal üst tahtaya kaldırır). Bu bölgelerde parça yok | Emre 12-10 |
| DL-3 (rev 4) | X lama takımı | 4 renk kodlu yarım lama takımı (H1000/1250/1500/1750) | K-64 |
| DL-4 (rev 1) | Orta ek | Katlı en uzun ≤ 1150 (≤ 1100 kalktı); orta ek kuralı aynen | K-64 |

## 7. a2.7 (2026-12-12) — SK-a İÇ (senkron üst traversli teleskop, köşe içi) parça ağacı ve arayüz tablosu (K-81 varsayılanı, Sami onayı bekliyor; K-82)
Durum: KONSEPT → detay tasarım girişi. Referans model `cad/konsept_senkron/` (Emre R3 12-11; R4 12-12). §6 DD-L8 BEKLEMEDE, arşiv. Ölçüler Emre R3 modelinden; R4 kesit değişikliği (□75×3) Deniz 12-11 önerisi. TAHMİN etiketliler Emre R4 / Deniz hesabıyla kesinleşir.

### 7.1 Numaralandırma
`SD-SK-<grup>-<no>` (SK = senkron konsept alt montajı; Emre'nin model kodu `SK-..-..` + "SD-" öneki). `00` = grup / kaynaklı alt montaj. Bir numara bir kez kullanılır (SK-b/SK-c'de kullanılan MN-04, MN-05, MK-*, SN-* başka parçaya verilmez).
| Grup | Alt montaj |
|---|---|
| U | Ünite (2 özdeş ünite; ünite 2 = ünite 1'in z etrafında 180°'si) |
| DK | Dikme (dış/iç teleskop, bilezik, başlık, taban) |
| MN | Sürgü mandal (diş, kılavuz, yay, bowden) |
| TR | Üst travers ve senkron/kaldırma elemanları |
| XC | Kısa uç X (çekme kayışı) |
| KU | Kulaklar (X, kol uçları) |
| KL | Uzun kenar kolları (yatay kol, çapraz kol) |
| PM | Pimler, burçlar, tutsak halkalar |
| AY | Ayak / ankraj (ayrıldı — K-61 ankraj yolu AÇIK) |
| ET | Etiket, kademe gösterge penceresi, renk bandı |

### 7.2 Parça ağacı (ünite başına adet; kütle Emre CAD ölçer)
```
SD-SK-00 SmartDeck SK-a İÇ seti (2 × SD-SK-U-00 + bağlantı)
└─ SD-SK-U-00 Ünite
   ├─ SD-SK-DK-00 Dikme grubu ×2 (y 0 ve ayna y 800)
   │  ├─ SD-SK-DK-01 Dış dikme □75×3 EN AW-6082-T6 [SAMİ ONAYI], L ≈ 940 (R3 □65'te 940; R4 Emre) ×1
   │  ├─ SD-SK-DK-02 İç dikme □68×3 EN AW-6082-T6 (TAHMİN, boşluk 0,5/taraf), L ≈ 960, iki sıra pencere 24×12 ×1
   │  ├─ SD-SK-DK-04 Başlık plakası t8 (üst palet bloğu oturur; iç boruya bağlı) ×1
   │  ├─ SD-SK-DK-05 Taban plakası t8, 70×70 → R4'te ≥ dış kesit (palet üst tahtası üstünde) ×1
   │  └─ SD-SK-MN-00 Sürgü mandal grubu ×1  ← 12-12 ilk A3 teknik resim
   │     ├─ SD-SK-DK-03 Bilezik, çelik S355 (TAHMİN) t3, H70, dış dikme üst ucunda, dış/bilezik penceresi ×1
   │     ├─ SD-SK-MN-03 Sürgü kılavuzu (U, t3, bileziğe kaynaklı; +x boy ≥ 33, −x kısa kutu ≈ 11,5, K-83) ×4
   │     ├─ SD-SK-MN-01 Sürgü diş C45 QT, kesit 22 (genişlik) × 16 (z; R4 14, Emre), yük yüksekliği 10, alt yüz pahlı ×4 (sıra A: 2, sıra B: 2)
   │     ├─ SD-SK-MN-07 Sürgü basma yayı (paslanmaz, −25 °C) ×4 (her sürgü bağımsız)
   │     ├─ SD-SK-MN-02 Yay tapası / sürgü durdurma ×4
   │     └─ SD-SK-MN-06 Bowden + çekme halkası (bas-tut-indir; 4 sürgüyü birlikte çeker) ×1
   ├─ SD-SK-TR-00 Senkron / travers grubu ×1
   │  ├─ SD-SK-TR-01 Üst travers ▭100×20×2,5 Al, z H−20…H (iki iç dikmeyi rijit bağlar = senkron) ×1
   │  ├─ SD-SK-TR-02 Kaldırma kolu / tutamak (tek tutma noktası, §23.2-1) ×1
   │  └─ SD-SK-TR-03 Bırakma tetiği (MN-06 bowdenleri; ölü adam) ×1
   ├─ SD-SK-XC-00 Kısa uç X ×1 takım (uç bandı x −16…0, yalnız çekme)
   │  ├─ SD-SK-XC-01 X dış kayış U40×6×1,5 ×2
   │  ├─ SD-SK-XC-02 X iç lama 34×2,5 (boy kilitli; kilit = AÇIK, §7.4 X-2) ×2
   │  ├─ SD-SK-KU-01 X alt kulağı ×2, SD-SK-KU-02 X üst kulağı (hareketli uç) ×2
   │  └─ SD-SK-PM-10 X uç ve kesişim pimleri ×5
   ├─ SD-SK-KL-01 Yatay kol ▭100×20×2,5 Al, tek parça (boyu H'den bağımsız), z H−20…H ×1 (ünite başına yarım set: set'te 2, ünite A ↔ ünite B)
   │  └─ SD-SK-KL-02 Yatay kol orta eki (katlarken rijit ek, TAHMİN) ×1
   ├─ SD-SK-KL-03 Çapraz kol dış U40×8×1,5 ×1, SD-SK-KL-04 çapraz kol iç lama 34×3 ×1 (yan bandı y 801…809, yalnız çekme, K-78)
   ├─ SD-SK-PM-10 Kol uç pimleri (tutsak) ×≈4
   ├─ SD-SK-ET-01 Kademe gösterge penceresi + renk bandı etiketi ×2
   └─ SD-SK-AY-0x Ankraj (≥ 22,2 kN/köşe, K-61 yeniden hesap) — AÇIK, numara ayrıldı
```
Eksik kalemler (İ-59, Emre R4'te modele girer): MN-06 bowden, MN-07 yaylar, pimlerin tutsak halkaları, kaynak dikişleri, ankraj, KL-02 orta ek, ET-01.

### 7.3 Koordinat ve z referansı
Ünite 1 köşesi: palet köşesi x = 0 (kısa uç dış yüzü), y = 0 (uzun kenar dış yüzü), z = 0 palet üst yüzü. Dikme köşe içinde x 0…75, y 0…75 (R3 □65: 0…65). H = üst palet oturma yüzü = başlık üst yüzü. Kademe ızgarası **H1010…H1750, 20 mm, 38 kademe** (K-82); sıra A H1010 + 40k, sıra B H1030 + 40k. **İÇ yerleşimde 4 sürgünün hepsi ±x yüzlerinde** (Emre R3 modeli): her yüzde iki sütun, sıra A dikme ekseninden y −13, sıra B y +13; her kademede aynı sıranın +x ve −x yüzündeki 2 sürgü taşır (karşı iki yüz). §23.5-9'daki "sıra A ±y, sıra B ±x" yazımı DIŞ/genel tanımdır; İÇ için bu satır geçerlidir (şartname §23.9-3).

### 7.4 Arayüz / tolerans tablosu (SK-…)
| No | Arayüz | Bağlantı | Ölçü / tolerans | Durum / kaynak |
|---|---|---|---|---|
| SK-1 | DK-01 dış ↔ DK-02 iç teleskop | Kayar geçme | Nominal boşluk **0,5/taraf** (75 − 2·3 = 69 iç; iç boru 68). Min 0,25 / max 0,9 (TAHMİN; Al ekstrüzyon kesit toleransı EN 755-9 DOĞRULANMADI → Elif). Köşe radyüsü: dış borunun iç radyüsü ≤ iç borunun dış radyüsü − 0,25. Bindirme H1750'de ≥ 160 (R3 İÇ 166) | Kritik tolerans (resimde ayrıca). δ_max = gerçek boşlukla (§20.3 K-47) |
| SK-2 | DK-03 bilezik ↔ DK-01 dış dikme (çelik–Al) | **AÇIK:** perçin/cıvata (kaynak mümkün değil); galvanik ayrım (izolasyon pulu/boya) | Bilezik iç = dış kesit + 0,3/taraf (TAHMİN). Diş yükü (K3a 11,4 kN, kaçırma 18,1 kN) bilezik → dış dikmeye bu bağlantıdan geçer → bağlantı §13'e tabi | Deniz hesabı + Elif galvanik; K-82 |
| SK-3 | MN-01 sürgü ↔ MN-03 kılavuz + DK-03 bilezik penceresi | Kayar; **yük bilezik pencere alt kenarına** (K-83) | Sürgü 22 h11 × z (R4 14, Emre); kılavuz iç 22,5 +0,2/0; bilezik penceresi sürgüye 0,2 boşluk (yük yatağı 22 × 3). Kılavuz yalnız yön: +x yüzü boy ≥ 33, −x (uç bandı) yüzü kilitliyken toplam yatak ≥ 11 + Deniz devrilme kontrolü (K-83; K-80'in ≥ 33'ü −x'te geçersiz). Strok 5 (K-83). Yük yüzü sürgü eksenine dik (0° … 3° ters açı, yük kapatma yönüne iter) | K-80; Deniz 12-12 sürgü eğilme/kesme + kılavuz ezilmesi |
| SK-4 | MN-01 sürgü ↔ DK-02 iç boru penceresi | Diş–yuva (yük) | Pencere 24 +0,2/0 (genişlik) × 12 +0,2/0 (z); sürgü yan boşluğu 1/taraf; burun yük yüksekliği 10 (≤ 11,8 < 12). Pencere adımı **40 ±0,1** (sıra içi), sıra A ↔ B kaydırma **20 ±0,1** — ISO 2768-m yetmez, resimde ayrıca. Pencere kenar mesafesi iç boru uçlarından ≥ 20. Köşe R ≥ 3 (TAHMİN; Deniz pencere köprüsü FEA) | K-79; Deniz CalculiX köprü 12-12 |
| SK-5 | MN-01 sürgü ↔ DK-01 dış Al pencere | Geçiş penceresi (yük taşımaz) | Dış Al pencere = bilezik penceresi +1/taraf (Al'a temas yok). Sürgü ekseni s (0 = bilezik dış yüzü): kilitli burun s 10,5 (iç boru iç yüzünden içeri ≤ 1), geri çekik s 5,5 (iç boru dış yüzüne pay ≥ 0,75). İki ölçü resimde kritik | K-83 |
| SK-6 | MN-06 bowden ↔ MN-01 (4 adet) | Çekme | Bas-tut: 4 sürgü birlikte ≥ 7 mm geri; kol bırakılınca yay iter. Eldiven (§23.5-6), çekme kuvveti ≤ 50 N hedef (TAHMİN). Kılıf ve halka yan zarf ≤ 11 / uç ≤ 16 içinde | §23.5; Zeynep (ergonomi) |
| SK-7 | DK-04 başlık ↔ DK-02 iç boru + TR-01 travers + KL-01 yatay kol | Kaynak/cıvata (Al–Al kaynak mümkün; HAZ dayanım düşüşü → Elif) | Başlık t8, üst yüz = H. Travers ve yatay kol z H−20…H (yük zarfı z ≤ H − 20 boş kalır) | Elif HAZ (6082-T6 kaynak sonrası ≈ %50, bellekten TAHMİN) |
| SK-8 | DK-05 taban ↔ EUR palet üst tahtası | Oturma (+ ankraj AÇIK) | Taban t8; palet üst tahtası x 0…145 köşe bloğu üstünde. Çatal açıklıkları (a2.6 §6.7) boş | K-61 ankraj |
| SK-9 | XC-01 ↔ XC-02 X kayışı | Kayar, boy kilitli her kademede | Yalnız çekme (§23.6-0). Boy kilidi mekanizması **AÇIK** (Emre R4 önerir; serbest kayan X RED, §23.5-10) | Emre / Deniz |
| SK-10 | X ↔ dikme (KU-01/02) | Pim SD-SK-PM-10 | X ucu dikme ekseninden kaçıklık ≤ 20 (R3: 12,5). Pim Ø10 TAHMİN; delik Ø10,5 H11, e1 ≥ 1,2·d0 (EN 1993-1-8 Tablo 3.3; Al için EN 1999-1-1 → Deniz) | Deniz |
| SK-11 | KL-01 yatay kol ↔ ünite A/B başlığı | Pim (ünite bağlantısı) | z H−20…H; tek parça, katlarken KL-02 orta ek. Katlı en uzun ≤ 1150 (R3 1149) | K-81 |
| SK-12 | KL-03/04 çapraz kol ↔ dikme altı / karşı dikme tepesi | Pim | Yan bant y 801…809 (≤ 11 tasarım), yalnız çekme | K-78 |
| SK-13 | Zarflar | — | Dorse: uç ≤ 16 / yan ≤ 11 (tasarım), ≤ 19 / 13 (mutlak) — R3 15,5 / 10,0 ✓. Yük zarfı: köşe kolonu dışında ayak izi z 0…H − 20 boş; köşe kolonu derinliği e_k (R3 80 mm) → **§23.9-5 açık madde** | §22.2, §23.9 |
| SK-4a | K-84 değişiklikleri | — | Bilezik DK-03 **t4**; iç boru pencere **24 +0,2/0 × 11,5 +0,2/0**; −x kılavuz üst parçası t ≥ 12 / dolu blok, boşluk ≤ 1,5; SK-2 bağlantı kapasitesi ≥ 22,8 kN/köşe. SK-4'teki 12 ve bilezik t3 değerlerinin yerine geçer | K-84 |
| SK-4b | K-85 (şartlı) | — | İç boru DK-02 **□68×4** (SK-1 boşluğu değişmez); 4 sürgü ±x yüzlerinde, sütunlar −13 / +13; burun s 12,5 kilitli / 7,5 geri çekik (SK-5'teki 10,5 / 5,5'in yerine) | K-85 (K-86 ile kesin) |
| SK-4c | K-86 | — | Pencere sütunları ±14 ±0,1 (ara şerit 4); §7.3 ve SK-4b'deki ±13'ün yerine. K-85 FEA ile kesin | K-86 |
| SK-4d | K-87 | — | Sütunlar **±15 ±0,1** (SK-4c'nin yerine). SD-SK-AY-01 taban pençesi (palet üst tahtası alın yüzü, z −22…8); SD-SK-MN-08 bırakma tetiği (y0 bileziği altı); SD-SK-TR-03 İPTAL. Katlı ≤ 1150 için çapraz kol alt düğümü z 18 ya da döner pençe | K-87 |
| SK-5a | K-89 | — | Sürgü kilitli burun s **11,5** / geri çekik **6,5** (SK-4b'deki 12,5 / 7,5 ve SK-5'in yerine); pay ≥ 0,75. Bilezik yük yatağı toleransı galvaniz sonrası | K-89, İ-68 |
| SK-14 | Malzeme çifti | — | Al 6082-T6 (DK-01/02, TR-01, KL-01) [SAMİ ONAYI BEKLİYOR]; çelik bilezik/kılavuz S355 galvaniz (Sendzimir, §13.x); sürgü C45 QT (galvaniz yerine Zn-Ni/fosfat, TAHMİN → Elif); yaylar paslanmaz | Elif |

## Değişiklik geçmişi
| Sürüm | Tarih | Değişiklik |
|---|---|---|
| a2.7 | 2026-12-12 | §7 (K-81 varsayılanı, K-82): SK-a İÇ parça ağacı SD-SK-* (DK, MN, TR, XC, KU, KL, PM, AY, ET), sürgü mandal grubu SD-SK-MN-00, koordinat/kademe ızgarası H1010…H1750, arayüz/tolerans tablosu SK-1…SK-14 (teleskop 0,5/taraf, sürgü–kılavuz h11/+0,2, pencere adımı ±0,1, bilezik–Al bağlantısı AÇIK); K-83 (yük bilezik penceresine, −x kısa yatak, strok 5). Kerem Yıldız. |
| a2.6 | 2026-12-10 | §6.7 (K-64, K-65): zarf 16/11 teyit, bilezik delik kolonu 4 konum, SD-DD-06 v0.2'de yok (ankraj yolu açık), uzun kenar çatal açıklığı z −122…−22 düzeltmesi, 4 lama takımı, katlı ≤ 1150. Kerem Yıldız. |
| a2.5c | 2026-12-09 | §6.6 (K-62): alt diller ve kavrama yalnız köşe takozu izinde, çatal açıklıkları açık; §6.5 lama boyları düzeltildi (İ-44). Kerem Yıldız. |
| a2.5b | 2026-12-09 | §6.5 (K-60): K-58 sabit üst düğüm iptal (Deniz RED), X üst ucu bilezikte, H'ye özgü yarım lama takımı, uzun kenar üst dili UB-02 ucunda. Kerem Yıldız. |
| a2.5 | 2026-12-09 | §6.4 (K-58): X üst düğümü sabit, 4 yarım lama + SD-XL-03 orta düğüm plakası, P düzlemi, numara eşlemesi, PM-12 iptal. §6: DD-L8 ince dış dikme parça ağacı (SD-DD-01…06, SD-XL-01/02, SD-UB-01…03, SD-PM-11…13) ve arayüz taslağı DL-0…DL-8 (dorse/yük zarfı, L ↔ bilezik, L ↔ kavrama, lama uçları yarıksız dil, orta ek, basma çubuğu, kısa uç üst kiriş zarf ihlali açık). §1–§5 iç köşe konsepti arşiv (S-b). K-56. Kerem Yıldız. |
| a2.4 | 2026-12-08 | §5.10: B-10 kurulum sırası, X-13 XC-03 pah, I-13 iç boru taban pahı, I-12 rev 1 kurulum anı zarfı (K-49…K-52). Kerem Yıldız. |
| a2.3 | 2026-12-07 | §4 I-12: ayak izi ≤ 10 mm ve alt palet yük zarfı arayüz kuralı (şartname §21, Sami kararı, K-48). Kerem Yıldız. |
| a2.2 | 2026-12-07 | §5.9: kovan □72×3, X A/B varyantı, KL-01 U t2,5, bindirme sınırlayıcı (açık). Kerem Yıldız. |
| a2.1 | 2026-12-06 | §5.8: paket B: dikme □70×2,5 / □63,4×2,5 (min boşluk 0,52), kovan □70×2,5 L42 (R-17 şartlı), X iç kademe □38×3,0, X üst dil uç (A 42 / B 51), alt e_y 65 (y 100/700, SD-BK-03-3), X uç pimi yatak kuralı, KL-01 düğüm manşonu t2 L60, bacak iç □38×2,5 kalır. Kerem Yıldız. |
| a2.0 | 2026-12-05 | §5.7: I-01 iç boru □64,5×2,5 (R-11 + dikme S_b), tapa □55×3, X/bacak kademe pimi Ø12, X alt burcu ortalı, kol katlı 645, dil b28/e1 16, R-15 kapandı → R-22 (dikme kaçıklık momenti, rev D). Kerem Yıldız. |
| a1.9 | 2026-12-04 | §5.6: SD-DK-03A/03B (kovan □72×3, kapak t3, duvar t3 iç yüzü −5, iç tapa SD-DK-03-2, SD-DK-02 rev C Ø10,5 üstten 21 mm); X ve bacak □50/44/38×2,5, kol □40/35×1,5; X/bacak alt ucunda 8 mm kaçık burç; sürekli perforasyon iptal → H'ye özgü delikler (L_X, L_B tabloları); X orta pimi iptal; yatay kol sökülebilir, simetrik; bacak düğümünde tek pim + t8 dil; ünite bağlantısı (U-1); katlı poz F-1; R-15 X pim kaçıklığı; rev C halka z 3 öne alındı; Ayşe K-1…K-4. |
| a1.8 | 2026-12-03 | §5.5: Deniz rev B doğrulaması → M-7 X yüzü 2,15 (GEÇER), K-2 bileşen düzeltmesi (T 0,32 / M_y 0,46 kN·m), pençe P-3 ≥ 19,2 kN, P8 1,109; halka z 3 + taban kaynağı rev C adayı (M-4b sıra); SD-BK-04 iptal → SD-BK-03-1 ortak (M-3b), BK-05 iç plaka = BK-03-2 (K-6); pençe P-2 (bacak t8, dış yüz 8) + P-6 (2 × t8 köşe lamı zorunlu). |
| a1.7 | 2026-12-02 | §5.4: manşonlu kulak (L 73×73×3 halka, z 10–190, SD-BK-03/04; SD-DA-01 rev B L 73×73×3), kulak plakası 60×37×4, kol-2 kaçık kutu çatal SD-BK-05 (krank ve konsol pim RED), X orta pul, R-8 ≥ 120 mm, dikme pimi Ø16 (P8). Emre'ye KARAR 00:40. Deniz doğrulaması bekliyor. |
| a1.6 | 2026-12-01 | **Dikme kesiti v1.3 bazı: dış □70×2,0 / iç □65×2,0** (geçici; Deniz tüm LC H1750: 60×2,0 LC-F3 0,789 / LC-K4 0,907 < 1; 70×2,0 1,155 / 1,270; +2,4 kg/ünite). Boşluk 0,5/taraf (I-01) korunur; delik düzeni, Ø14 pim, adım 125, boylar aynı. **Rev B gerekir:** SD-DK-01, SD-DK-02, SD-DA-00 (L kılıf 75×75×3, TAHMİN), SD-DA-01, SD-DB-00, SD-PM-02 konumu, SD-AY-01 (100×80 yeterli, kontrol). §3 tablosu (□60/□55) rev A'dır. |
| a1.5 | 2026-12-01 | **X alt kulağı z = 100 → 50 (plaka z 30–70), X üst bağlantı tepe − 60 → tepe − 30** (geçici analiz bazı, Deniz v1.3: LC-K4 3,7 kN altında dış boru B1 z = 100'de M = 375 N·m, oran 0,846 < 1; z 60 / tepe − 30 ile 1,000; iç boru kalınlaştırmak etkisiz). Dikme □60×2,0 / □55×2,0 sabit. SD-DA-00 / SD-DB-00 rev B gerekir (Emre, 2026-12-02); üst bağlantı SD-DK-03 C-6 ile. Alternatif: B'ye manşon +0,7 kg. |
| a1.4 | 2026-12-01 | Kaynak dikişleri I-04/I-05 a = 1,5 (t = 2,0 boru, inceleme D-2). X kol düzlemleri (B-8, R-8 = 113 mm), C-9, P-3 18,1 kN; bacak kulağı z = 150 kalır. G-4 (c) RED → (a): X kulakları y yüzlerinde, katlı A–B 105 mm; SD-AY-01 pah 1,5×45°. Emre + Deniz'e KARAR 01:10. |
| a1.3 | 2026-12-01 | §5: SD-DB-00 B dikmesi arayüzü B-1…B-9 (ray yok, kapalı aralık ≥ 25, L kılıf yok, kulaklar +x, T-14.1 yeniden tanım önerisi); SD-DK-03 başlık zarfı C-1…C-8 (H_gerçek = H + 3); pençe zarfı P-1…P-4; yeni açık B-8 (X kol düzlemleri / alt yük kısa uç). Emre'ye KARAR mesajı 00:45. |
| a1.2 | 2026-11-30 | İç boru 950 → 997 (H1000 sert dayama, Zeynep sıkışma bulgusu / Emre önerisi). Pim düzeni (Emre, KARAR 01:40): Ø14 pim ucu x = 0 yüzünde gömme (çıkıntı 0), yay gövdesi SD-PM-02 Ø28×2,5 L87 +x yüzünde y = 30, x 60–150, halka x ≈ 160–200, strok 62; operatör uzun kenardan çeker. Dış yüz çıkıntı bütçesi ≤ 8 mm (şartname §14.3-7). |
| a1.1 | 2026-11-30 | z referansı (taban plakası 0–3, boru alt ucu z = 3, yuva z = 908), iç boru delikleri 92 + k·125, SD-BK-02 kulak eklendi (Emre önerisi). |
| a1.0 | 2026-11-30 | İlk sürüm: referans varyant V2, parça ağacı, SD numaraları, dikme/ayak ölçüleri, arayüz tablosu I-01…I-11. Emre Kaya'ya KARAR mesajıyla bildirildi (00:35). |
