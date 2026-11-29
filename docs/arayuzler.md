# Parça Ağacı ve Arayüz Tablosu — SmartDeck

| Alan | Değer |
|---|---|
| Sürüm | a1.0 (2026-11-30 00:40), Baş Mühendis (Kerem Yıldız) |
| Referans varyant | **V2 (v1.2 kesitleri)** — `analiz/sonuclar/v12_ozet.md`, `analiz/sonuclar/bom_V2.csv` |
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
   │  └─ SD-AY-01 Taban plakası 100×80×3 ×1
   ├─ SD-DB-00 B dikmesi kaynaklı grup ×1
   │  ├─ SD-DK-01 Dikme dış boru ×1
   │  └─ SD-AY-01 Taban plakası ×1
   ├─ SD-DK-02 Dikme iç boru □55×55×2,0, L 950, 7 kademe deliği ×2
   ├─ SD-DK-03 Köşe başlığı + tepe kancası (iç boru tepesi, §6.3.1) ×2 — bu gece kapsam dışı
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
| SD-DK-01 dış boru | □60×60×2,0 | 950 | r_dış = 2t = 4,0 (EN 10219-2: 1,6t–2,4t, DOĞRULANMADI); r_iç = 2,0 | 1 kademe yuvası: Ø14,5 (+0,2/0), merkez z = 905 (üst uçtan e1 = 45), iki karşı **x yüzünde** (pim ekseni x, tutamak x = 0 dış yüzünde; Zeynep teyidi bekleniyor) | Alt ucu taban plakasıyla kapalı. Burç SD-PM-02 yuvaya kaynaklı |
| SD-DK-02 iç boru | □55×55×2,0 | 950 | r_dış = 4,0 | 7 × Ø14,5 (+0,2/0), üst uçtan 95 / 220 / 345 / 470 / 595 / 720 / 845; adım 125 ±0,1; her delik üst uçtan ±0,2 (birikimsiz) | Alt uç mesafesi 105 ≥ 45 (§13.3). Delik ↔ H: 95 → H1000 … 845 → H1750. Her deliğin yanında kademe no (1–7) lazer + renk bandı (şartname 3.3) |
| SD-DA-01 L kılıf | L65×65×3 (soğuk büküm, r_iç = t, TAHMİN) | 300 | — | — | İç yüzleri dış borunun x = 0 ve y = 0 dış yüzlerine kaynaklı (iki dikey dikiş, a = 3, TAHMİN); alt uç z = 0. AK5 eteği (z = −60) Sami 6A.2 kararına kadar yok |
| SD-AY-01 taban plakası | 100 (x) × 80 (y) × 3 | — | köşeler R5 | — | Plaka köşesi palet köşesinde (x = 0, y = 0), alt yüz z = 0; köşe takozu üstünde. Boruya çevre dikişi |
| SD-AY-02 pençe | 145 × 50 × 8 | — | — | Ø10,5 mafsal deliği | Şartname 6A.4 el hesabı (17 kN, TAHMİN). Bu gece isteğe bağlı |

Montaj konumu: dikme ekseni köşeden (30, 30) içeride; boru dış yüzleri palet dış yüzleriyle aynı düzlemde, L kılıf 3 mm dışarıda. Kulak yükseklikleri (dikme ekseni üzerinde, z): X alt kulağı **z = 100**, bacak alt kulağı **z = 150** (v1.2 analiz bazı; z = 75 yalnız duyarlılık, onaysız), X üst bağlantı tepe − 60, yatay kol tepe = H.

## 4. Arayüz / tolerans tablosu
| No | Parça 1 | Parça 2 | Bağlantı | Nominal | Tolerans / boşluk | Kaynak / not |
|---|---|---|---|---|---|---|
| I-01 | SD-DK-01 (iç ölçü 56,0) | SD-DK-02 (dış 55,0) | Teleskop kayar geçme | 0,5 mm/taraf | Dış ölçü ±0,25, t ±%10 (EN 10305-5, TAHMİN) → δ_max = 1,9 mm (çap); en kötü sıkışma +0,1 mm → özel tolerans ±0,15 siparişi (uretilebilirlik §3.2) | Şartname 13.8 |
| I-02 | SD-DK-01/02 | SD-PM-01 | Ø14 pim, 4 duvar, çift kesme | Delik Ø14,5, pim Ø14 | Delik +0,2/0; pim h11 (0/−0,11); delik konumu ±0,2 | Şartname 13.3, P1–P10 |
| I-03 | SD-DK-01 | SD-PM-02 burç | Kaynak (yuva çevresi) | Burç iç Ø14,2 (TAHMİN) | Burç ekseni ↔ delik eş eksen 0,2 | Tutsak pim, 13.4 |
| I-04 | SD-DK-01 | SD-DA-01 | Köşe dikişi ×2 | a = 3 (TAHMİN) | Dikmeye diklik 0,5/300 | −25 °C tokluk sorusu açık (13.7-3) |
| I-05 | SD-DK-01 | SD-AY-01 | Çevre dikişi | a = 2 (TAHMİN) | Plaka düzlemsellik 0,5; boru eksenine diklik 0,3 | — |
| I-06 | SD-AY-01 | Alt palet köşe takozu | Temas (basınç) + AK1 pençe | Plaka takoz üstünde | Takoz 145×100 (DOĞRULANMADI) | Şartname 6A |
| I-07 | SD-AY-02 pençe | Alt palet enine tahtası | Kanca, kam sıkma | Kavrama 44 mm | ±3 (palet) | Şartname 6A.3 AK1 |
| I-08 | SD-DK-02 tepe | SD-DK-03 köşe başlığı | Ø10 tutsak pim | — | — | Bu gece kapsam dışı |
| I-09 | SD-XC / SD-KL kademeleri | Kendi içinde | Teleskop, Ø10 pim, 25 mm sürekli perforasyon | Adım 5 mm (50/45/40) | δ_max = 2,8 mm (t = 1,5) | e1 ≥ 32 mm |
| I-10 | SD-XC/SD-KL uçları | SD-DK-01/02 kulakları (SD-BK-01) | Ø10 tutsak pim, mafsal | Delik Ø10,5 | +0,2/0 | Kulak ölçüsü CAD'de; v12_ozet yöntem notu 4 |
| I-11 | Üst palet alt tahtaları | SD-KL yatay kol + SD-DK-03 | Oturma + form kilidi (köşe başlığı) | — | — | Şartname 6.3 |

## Değişiklik geçmişi
| Sürüm | Tarih | Değişiklik |
|---|---|---|
| a1.0 | 2026-11-30 | İlk sürüm: referans varyant V2, parça ağacı, SD numaraları, dikme/ayak ölçüleri, arayüz tablosu I-01…I-11. Emre Kaya'ya KARAR mesajıyla bildirildi (00:35). |
