# Ağırlık karar paketi — emniyet koşusu (Deniz Arslan, 2026-12-08)

**Script:** `analiz/agirlik_paketi.py` (`kos <seçenek> <H> <M>`, `modul`, `ozet`). Sonuçlar `analiz/sonuclar/agirlik_paketi/*.json`, özet `ozet.json`.
**Yöntem:** §13, paket B zinciri değişmeden (`paketB_v0.py`: gerçek pim geometrisi, t_cor, v13 tam LC kümesi, LC-K4 olası S_b ≥ 3,0, statik/eğilme ≥ 2,0, kaza ≥ 1, **K-47 gerçek δ_max**). Eklenen tek şey **kesit başına malzeme**: rijitlik matrisinde E, G kesit başına (geometrik rijitlik E'den bağımsız → λ_sis doğru), üye Ncr E_al ile, α f_o ile, kademe pimi ezilmesi f_o/f_u ile.
**Regresyon:** seçenek 0 bu scriptle yeniden koşuldu (`kos_0_1750_250.json`) → paketB_v0 ile birebir (S_b 2,6451, dikme 2,968, λ 7,20, kaza 1,86).
**Al verisi (Elif, EN 1999-1-1, bellekten, DOĞRULANMADI):** 6082-T6 E 70 000, G 26 900, f_o 250, f_u 290, ρ_o,haz 0,50; dış ölçü toleransı ±0,35 (EN 755-9, TAHMİN) → δ_max bacak 2,20, X 2,28 (çelik 2,0). İlk kusur L/200 + eklem kırığı çelikle aynı (EN 1999 sınıf A kusurundan büyük, muhafazakâr, TAHMİN).
**Al kesitleri (Elif rev 1):** bacak □60/54/48×2,5 · X □68/61,2/54,4×2,9 · kol □40/35,6×1,7. Dikme her seçenekte çelik □70×2,5/□63,4×2,5.

## 1. Sonuç tablosu (olası LC'ler; oran = S/hedef)

| Seç. | H / kg | min S_b (üye) | Dikme α | X α | Bacak α | Kol α (eğilme, ≥ 2) | λ_sis | Kaza | Kademe pimi (en kötü) | Hüküm |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 çelik | 1000/750 | 4,81 (dikme) | 4,81 | 5,04 | 6,59 | 2,81 | 36,0 | 2,38 | X P10 1,43 | GEÇER |
| 0 | 1500/750 | 3,32 (X) | 3,61 | 3,32 | 4,67 | 2,80 | 11,4 | 2,05 | X 1,23 | GEÇER |
| 0 | 1750/250 | **2,65 (X)** | **2,97** | **2,65** | 4,11 | 2,79 | 7,2 | 1,86 | X 1,11 | **RED** (K-43) |
| 1 Al bacak+kol | 1000/750 | 3,65 (Al kol, basınçta) | 4,71 | 5,04 | 7,24 | **2,30** | 14,2 | 1,82 | kol P10 0,91* | GEÇER* |
| 1 | 1500/750 | 3,32 (X) | 3,61 | 3,32 | 4,85 | 2,29 | 11,4 | 1,86 | bacak P10 1,08* | GEÇER |
| 1 | 1750/250 | **2,65 (X)** | **2,96** | **2,65** | 4,05 | 2,29 | 7,2 | 1,86 | bacak 1,05* | **RED** (0 ile aynı) |
| 2 Al X+bacak+kol | 1000/750 | 3,65 (Al kol) | 4,71 | 6,98 | 7,24 | 2,30 | 14,2 | 1,82 | X P10 1,11* | GEÇER* |
| 2 | 1500/750 | 3,61 (dikme) | 3,61 | 4,48 | 4,85 | 2,29 | 11,9 | 1,86 | **X P3 ≈ 1,78/2 (ULS), P10 0,95*** | **RED → pim yüzü ≥ 3,3** |
| 2 | 1625/750 | 3,20 (dikme) | 3,20 | 3,94 | 4,28 | 2,29 | 9,4 | 1,84 | X P3 (guv 0,95), P10 0,92* | **RED → pim yüzü ≥ 3,3** (üyeler GEÇER) |
| 2 | 1750/250 | **2,96 (dikme)** | **2,96** | 3,48 | 4,05 | 2,29 | 7,5 | 1,78 | X P3 1,78/2, P10 0,89* | **RED** (dikme; X üye GEÇER) |
| 2y (X kaçıklık +9) | 1750/250 | **2,67 (dikme)** | **2,67** | 3,43 | 4,05 | 2,29 | 7,5 | 1,77 | X P3 0,88 | **RED** |
| 3a modül, X uç deliği aşınmış | 1750/250 | 2,64 (X) | 2,97 | 2,64 | 4,10 | 2,79 | 7,2 | 1,86 | X 1,11 | 0 ile aynı (fark < %0,1) |

\* **P10 (Hertz, servis) bu koşularda çelik pim – çelik duvar E ile hesaplandı (muhafazakâr).** Çelik pim – Al duvar için E* = 2·70·210/280 = 105 GPa → P10 × √2 = **× 1,41**: kol 0,91 → 1,28, bacak 1,05 → 1,49, X 0,89 → 1,26 → hepsi GEÇER. Script düzeltildi (`pim_hertz_E` alanı, sonraki koşular E* ile); 12-08 json'ları çelik E ile.
P3 (EN 1993-1-8 ezilme, f_u, ULS) Al X'te t 2,9 (t_cor 2,61) ile N_max 10,5 kN'da **1,78 < 2,0**. P3 ∝ t → **X pim yüzü t ≥ 3,3** gerekir (Elif'in burçsuz alternatifi pim yüzü 3,7: P3 2,28, P10 Al E* ile ≈ 1,6 → GEÇER; el hesabı `pim_grup_mat`, aynı N). Ø16 çelik burç alternatifi: ezilme × 1,6 GEÇER ama Ø16,2 delik için p1 ≥ 2,2·d0 ≈ 36 mm gerekir, bugünkü K-28 p1 28 → **delik zinciri değişir (Emre)**. Önerim: burçsuz, pim yüzü 3,7 (ekstrüzyonda yalnız iki yüz kalın).

## 2. Okuma
1. **Al bacak + kol (1) emniyeti düşürmez, ama artırmaz da.** Etiket zarfı 0 ile aynı: H1000–H1500 750 kg GEÇER, H1625/H1750 X yüzünden RED (K-43 sınırlayıcı yine gerekli). Bedeller: λ_sis H1000'de 36 → 14 (≥ 3, sorun değil); kaza 2,38 → 1,82 (≥ 1); **Al yatay kol eğilmede α 2,29 (pay %15, çelik 2,79)**; kol basınçta 3,65. Belirleyici LC her yerde LC-K4 / LC-K1b (forklift ve sürtme), üst yükten bağımsız.
2. **Al X (2) X'in K-43 sorununu çözüyor.** □68 Al, E·I'si □50/44/38 çelikten büyük: X α H1750'de 2,65 → **3,48**, H1625'te 2,96 → **3,94** (δ_max 2,28 ile, sınırlayıcısız). Kalan tek belirleyici **dikme** (H1750 2,96 < 3,0; çelikteki gibi δ_dikme ≤ 2,1 sınırlayıcı gerekir). H1625 750 kg: üyeler GEÇER (dikme 3,20), pim yüzü ≥ 3,3 ile GEÇER olur (TAHMİN: P3 ölçeklemesi; koşu gerekmez ama doğrulama koşusu önerilir).
3. **X kaçıklığı korunmalı:** Al X çatalı +9 mm büyürse (e_y 42/52/65 → 51/61/74) dikme H1750'de 2,96 → **2,67**, H1500'de de pay azalır. Al X ucuna **çelik uç parçası (□50 eşdeğeri, bugünkü çatal/dil arayüzü)** zorunlu; X ucunu büyütmek RED.
4. **Modül ayırma (3) emniyeti değiştirmez** — ayrım mevcut pimlerden (4 × SD-PM-10 X uç, 2 bacak alt burcu, kol; yeni ara ek yok, Emre/Elif teyidi). Sık sökülen X uç deliğinin aşınması X'e eksenel boşluk verir; tepe yanal kayması u = 2Δ/cos α: Δ 0,5 → u 2,5 mm (φ0·H'nin %33'ü), Δ 1,0 → 5,0 mm (%66). Bunu sway kusuruna ekleyince (3a, H1750) dikme 2,968 → 2,967, X 2,645 → 2,644: **etkisiz** (belirleyici LC-K4 yatay kuvveti, kusur değil). Asıl modül riski **insan hatası**: X uç pimleri takılmadan yükleme = portal çerçeve, S ≤ 1,44 (12-07 fizibilitesi, K = 2) → **RED**. Şart: tutsak pim + "X takılmadan pençe kapanmaz" ya da görsel gösterge (poka-yoke; Zeynep/Kerem). Aşınma sınırı önerisi: X uç deliği Ø10,5 → kullanımda ≤ Ø11,0 (Ayşe muayene maddesi, TAHMİN).
5. **HAZ:** Al uçlarında kaynak olursa uç kesiti S_HAZ = 0,5·f_o·A_net/N_max: X 5,05, bacak 6,00, kol 4,87 (H1750) → mukavemet açısından GEÇER. **Ama yerel burkulma:** dış kademe β = (b − 2t)/t: bacak 22,0, X 21,4, kol 21,5 → kaynaksız sınıf 3 sınırında (≤ 22ε; bacak payı 0), **kaynaklı sınıf 4** (> 18ε). Sonuç: **Al borularda kaynak yok** (cıvatalı/perçinli çelik uç parçası), bacak dış kademe t 2,5 → **2,7** (β 20,2) önerilir (+≈ 0,2 kg/ünite, TAHMİN).
6. **Kritik detay FEA yapılmadı (TAHMİN):** Al X kademe pim bölgesi (pim yüzü 3,7, Ø10,5 delik, p1 28) ve çelik uç parçası–Al boru cıvatalı birleşimi. Bu gece hesap el yöntemiyle (P1–P10) kaldı; İP-9 FEA listesine eklenmeli (2 mesh, CalculiX).

## 3. Seçenek başına emniyet özeti

| Seçenek | Ünite kg (Elif) | Min S (H1000 / H1500 / H1750) ve belirleyici | Hüküm (etiket zarfı) |
|---|---|---|---|
| 0 çelik paket B | 59,6 | S_b 4,81 dikme / 3,32 X / **2,65 X** | GEÇER H1000–H1500; H1625/1750 RED (K-43) |
| 1 Al bacak + kol | 51,6 | 3,65 kol(bas.) / 3,32 X / **2,65 X**; kol eğilme 2,29 | GEÇER H1000–H1500 (0 ile aynı zarf); P10 Al E* ile GEÇER; bacak dış t 2,7 önerisi |
| 2 Al X + bacak + kol | ≈ 45–46 | 3,65 kol / 3,61 dikme / **2,96 dikme**; X 6,98 / 4,48 / 3,48 | **Şartlı GEÇER H1000–H1625** (X pim yüzü ≥ 3,3 ve X uç kaçıklığı değişmez); H1750 dikme sınırlayıcısı ile (0 ile aynı) |
| 3 / 3' modül (çelik) | 59,6 | 0 ile aynı (aşınma duyarlılığı etkisiz) | GEÇER H1000–H1500, **şart: X uç pimi unutulmaz (poka-yoke)** |
| 4a (1 + 3) | 51,6 | 1 ile aynı | 1 + 3 şartları |
| 4b (2 + 3) | ≈ 45–46 | 2 ile aynı | 2 + 3 şartları |
| 5 ince dış dikme DD-L8 | ≈ 61 (TAHMİN) | S_b 3,70 / 3,95 / 3,74 (12-07, LC-K1a forklift) | Kaba GEÇER (konsept): X çekme laması iki yüzde zorunlu, forklift K1a payı %23, orta ek/lama ucu tasarlanmadı |

## 4. TAHMİN ve açık konular
- Al malzeme değerleri ve sınıf sınırları bellekten (Ayşe standarttan doğrulamalı). Al kusur büyüklüğü çelikle aynı alındı.
- X pim yüzü 3,3/3,7 sonucu P3'ün t ile doğrusal ölçeklenmesi (aynı N); asimetrik et (pim yüzü 3,7 / yan 2,9) çerçeve koşusunda yok (kare_boru tek et) → X E·I biraz fazla olur, muhafazakâr değil ama küçük.
- Kol düğüm kaçıklığı (40 mm) ve KL-01 U manşon Al kolda: çelik U kaynaklanamaz → kenetli/cıvatalı manşon tasarımı gerek (Emre), kol pay %15 bu moment eklenince kontrol edilmeli.
- Al bacak alt kademesi forklift ezilmesi (f·t² %26 düşük, Elif 12-05): çerçeve modeli yerel ezilmeyi görmez → test.
- Test önerisi (Ayşe): Al X basınç testi maksimum boşlukla (δ 2,28, ≥ 3 × 10,5 kN ≈ 31,5 kN, test 5 ile aynı yük); Al pim yüzü ezilme/Hertz servis testi (P10); modül pimi 500 söküm çevrimi sonrası delik çapı ölçümü.
