# SmartDeck — Ürünün Genel Yapısı (V2 / K0, rev B + a1.9)

| Alan | Değer |
|---|---|
| Sürüm | g1.1 (2026-12-04 gece sonu: CAD kütle ve katlı zarf, buton kilidi, R-8), Baş Mühendis (Kerem Yıldız) |
| Amaç | Sami'nin "genel yapıyı görmek" isteğine kısa ve sayısal cevap: parça ağacı, kinematik, 4 poz, ölçü zinciri, açık noktalar |
| Durum | ONAYSIZ (Deniz doğrulaması ve Ayşe denetimi bekliyor). Ayrıntılı arayüz kararları: `docs/arayuzler.md` §5.6 (a1.9) |
| Koordinat | Ünite 1, A köşesi (0, 0); x uzun kenar (0–1200), y kısa kenar (0–800), z = 0 alt paletin üst tahta yüzü. Ünite 2 = ünite 1'in z ekseni etrafında 180° döndürülmüşü |

## 1. Bir bakışta
- **Set = 2 özdeş ünite + 2 sökülebilir yatay kol** (her ünite kendi kolunu park klipsinde taşır).
- **Ünite = A dikmesi (köşeye sabit) + B dikmesi (A'ya kayar) + kısa uçta X (2 teleskop kol) + uzun kenarlara giden 2 bacak + 2 köşe başlığı + 2 pençe.**
- Yük yolu: üst palet → köşe başlıkları (4 köşe) ve yatay kol (uzun kenar, chevron düğümü x 600) → dikmeler ve bacaklar → taban plakası → alt palet. Yatay yükü kısa uçta X, uzun kenarda chevron (kol + 2 bacak) taşır; kalkmayı pençe tutar.
- Ünite kütlesi: **55,29 kg (CAD, ürün montajı, Emre 2026-12-04)**: A 6,21 · B 6,22 · iç boru 2 × 3,81 · Ø16 pim 2 × 0,35 · başlık 2 × 1,92 · X 2 × 6,83 · bacak 2 × 6,18 · yatay kol 2,26 · pençe 2,44 (taslak). Kütle bu fazda engel değildir (Sami, 2026-12-03).

## 2. Parça ağacı (ünite başına adet; ↺ = A/B ortak parça)
```
SD-00 Set
├─ SD-U-00 Ünite ×2
│  ├─ SD-DA-00 A dikmesi kaynaklı grup ×1 ........ ÇİZİM (rev B) → rev C (halka z 3)
│  │  ├─ SD-DK-01 dış boru □70×2, L950 ↺
│  │  ├─ SD-DA-01 L kılıf L73×73×3, L300
│  │  ├─ SD-AY-01 taban plakası 100×80×3 ↺
│  │  ├─ SD-BK-03 yarım manşon + bacak çatalı (z 150) ↺
│  │  ├─ SD-BK-03-2 ×2 X çatalı (+y, z 50) ↺
│  │  └─ SD-PM-02 yay gövdesi Ø32 ↺
│  ├─ SD-DB-00 B dikmesi kaynaklı grup ×1 ........ ÇİZİM (rev B) → rev C
│  │  ├─ SD-DK-01, SD-AY-01, SD-BK-03, SD-BK-03-1 (dış yarım manşon) ↺
│  │  ├─ SD-BK-05 kaçık kutu çatal (X kol-2 alt, x 57–117)
│  │  └─ SD-PM-02 ↺
│  ├─ SD-DK-02 iç boru □65×2, L997 ×2 ↺ ......... rev C (başlık pimi için Ø10,5 delik)
│  ├─ SD-PM-01 Ø16 dikme pimi + SD-PM-03 yay ×2 ↺
│  ├─ SD-DK-03A köşe başlığı A (kol-2 kaçık çatalı + kol çatalı) ×1 ... bu gece
│  ├─ SD-DK-03B köşe başlığı B (kol-1 çatalı + kol çatalı) ×1 ........ bu gece
│  │  └─ ortak: kovan □72×3, kapak t3, duvar t3, iç tapa SD-DK-03-2, Ø10 pim
│  ├─ SD-XC X kolu (□50/44/38×2,5, n3) ×2 (kol-1: A alt → B üst, kol-2: B alt → A üst; alt uç 8 mm kaçık burçlu)
│  ├─ SD-KL bacak (□50/44/38×2,5, n3) ×2 (A-bacağı = B-bacağı, üst uçta t8 dil) ↺
│  ├─ SD-KL yatay kol (□40/35×1,5, n2, L pimden pime 1016) ×1, sökülebilir, simetrik, düğüm braketi x 600
│  ├─ SD-AY-00 pençe grubu ×2 (SD-AY-02 + köşe lamları + SD-AY-03 braket) ... taslak
│  ├─ SD-PM-10 Ø10 tutsak pim: X kademe 4 + X uç 4 + bacak kademe 4 + bacak alt 2 + kol kilidi 1 + kol uçları 2 + düğüm 1 ≈ 18; SD-PM-12 başlık buton kilidi ×2
│  └─ SD-ET-01 etiket ×1
```
Parça çeşidi bu ağaçta ≈ 30 (TAHMİN, rev B 48 kalem sayımı farklı yöntemle yapılmıştı; Emre BOM'u yeniler).

## 3. Kinematik: hangi pim hangi serbestliği kilitler
| Pim | Adet/ünite | Kilitlediği serbestlik | Açıkken |
|---|---|---|---|
| Ø16 dikme pimi (SD-PM-01) | 2 | İç borunun z konumu (H kademesi k = 0…6, renk) | İç boru kayar |
| X kademe pimleri | 4 (kol başına 2) | X boyu = B'nin y konumu + dikme eğikliği (y–z düzlemi) | B serbest kayar (ray yok, B-1) |
| X uç pimleri | 4 | Mafsal (dönme serbest kalır, takılı kalır) | — (sökülmez) |
| Bacak kademe pimleri | 4 | Bacak boyu (H'ye göre) | Bacak teleskopu serbest |
| Bacak alt pimi (z 150) | 2 | Mafsal (sökülmez) | — |
| Düğüm pimi (x 600) | kenar başına 1 (set: 2) | İki bacağın kola bağlantısı; uzun kenar x rijitliği | Bacaklar düşer, uzun kenar mekanizma olur |
| Kol uç pimleri | set: 4 | Kolun A tepesine ve karşı B tepesine bağlantısı = **iki ünitenin bağlantısı** | Ünite ayrılır |
| Kol kilit pimi | set: 2 | Kol teleskopu açık (1016) | Kol kısalır |
| Başlık buton kilidi SD-PM-12 | 2 | Başlık ↔ iç boru (servis; yalnız X üst ucu sökülünce çıkar) | — |
| Pençe kam kilidi | 2 | Ünite ↔ alt palet (kalkma ≥ 19,2 kN, R-15 ile yeniden hesaplanacak) | Ünite kalkabilir (LC-K5) |
Kural: H değişince **dikme + X + bacak pimleri aynı renge** takılır. Bu poka-yoke'dir: renkler uyuşmazsa pim girmez, çünkü delikler H'ye özeldir (I-09 rev).

### Açılma sırası (kurulum, TAHMİN; Zeynep ve Ayşe doğrulayacak)
1. Katlı üniteyi alt paletin kısa ucuna koy, A'yı köşeye oturt (L kılıf).
2. Pençeyi kilitle (T-14.1: pençe kilitli değilse iç boru kalkmaz).
3. X kademe pimlerini çek, B'yi uzak köşeye kaydır (y 765). X'i H1000 renk deliklerine (beyaz) pimle.
4. İkinci üniteyi karşı uca aynı şekilde kur.
5. H'ye çık: her dikmede iç boruyu kaldır, Ø16 pimi renge tak. X pimlerini aynı renge tak (dikme başına tekrarlanır).
6. Kolu park klipsinden al, uzat ve kilitle; bir ucunu A başlığına, diğer ucunu karşı ünitenin B başlığına pimle (2 uzun kenar).
7. Bacakları indir, aynı renge uzat, düğüm pimine tak (kenar başına 1 pim, 2 dil).
8. Üst paleti forkliftle başlıkların içine indir.
Katlama bu sıranın tersidir. Pim işlemi sayısı: ilk kurulumda yaklaşık 30 pim/set (TAHMİN) → **kurulum riski (R-16)**: rev A sayımı 19 adım / 8–10 dk idi, kollar eklenince artar.

## 4. Poz tanımları ve ölçü zinciri
### 4.1 z zinciri (bütün pozlar)
| Eleman | z |
|---|---|
| Taban plakası | 0–3 |
| Dış boru | 3–953; Ø16 yuva z 908 |
| İç boru tepesi | 908 + 92 + 125k = **1000 + 125k** |
| Kapak üstü = kol üstü = üst paletin alt yüzü | **H_g = 1003 + 125k** (etiket H = 1000 + 125k) |
| Başlık duvarı üst ucu | H_g + 60 |
| Üst paletin üst yüzü | H_g + 144 |
| X pimleri | alt 50, üst iç boru tepesi − 30 |
| Bacak pimleri | alt 150, düğüm H_g − 60 |
| Kol ekseni / kol pimleri | H_g − 20 |

### 4.2 y ve x zinciri (açık)
| Eleman | Değer |
|---|---|
| Dikme eksenleri | A (35, 35), B (35, 765); ünite 2: (1165, 765), (1165, 35) |
| X pimleri | y 92 (A tarafı) ↔ 708 (B tarafı) → açıklık 616 (eksenler arası 730, R-15) |
| X kol düzlemleri | kol-1 x 10–60 (dikme ekseninde), kol-2 x 62–112 (kaçık; X-4 ile rev C'de x 65–115) → X x_max 122 → alt yük kısa uçta ≥ 125 mm (rev C'den sonra ≥ 128) geri (R-8) |
| Bacak ve kol pimleri | x 92 ↔ 1108 (kol, 1016); bacak düğümü x 600 |
| Dış yüz çıkıntısı | ≤ 8 mm (başlık duvarı −8, pençe bacağı −8, L kılıf −3) |

### 4.3 Dört poz
| Poz | Tanım | Pimden pime boylar | Not |
|---|---|---|---|
| P1 Açık H1750 (k6, siyah) | Üst palet altı 1753, üstü 1897 | X 1780,0 · bacak 1624,5 · kol 1016 | İzinli yük 750 kg GEÇİCİ (R-15 yeniden koşusu bekliyor) |
| P2 Açık H1000 (k0, beyaz) | Üst palet altı 1003; iç boru taban plakasına oturur (sert dayama) | X 1107,2 · bacak 941,8 · kol 1016 | — |
| P3 Katlı | H1000; B A'ya kayık (yüzler arası 105, B ekseni y 210); X 922,0 ile pimli (gri delik); bacaklar yukarı katlı (tepe ≤ 880, yay gövdesi z 892); kol sökülü ve kısa (≈ 700), park klipsinde | X 922 | Zarf: aşağıdaki §4.4 |
| P4 Kurulum anı | P1 ya da P2 tam kurulu (pençe kilitli, kollar ve bacaklar pimli); üst palet başlık ağzının 50 mm üstünde, ±3 mm kaçık iniyor | — | Çakışma: palet ↔ duvar pahı; forklift çatalı ↔ kol (§14.4 LC-K) |
Aradaki H'ler (1125…1625): X 1213,0 / 1322,3 / 1434,0 / 1547,9 / 1663,3; bacak 1049,2 / 1160,1 / 1273,7 / 1389,2 / 1506,2.

### 4.4 Katlı zarf (ünite) — CAD ölçümü (Emre, `cad/montaj_urun.py`): **232 × 261 × 1117 mm = 67,6 L**, pençe hariç 64,4 L / 1063. Bacak tepesi z 862; kol 620 mm, park konumu x 146 / y 120. Aşağıdaki tablo ön tahmindir, CAD ile uyumlu
| Yön | Aralık | Belirleyen |
|---|---|---|
| x | −8 … 227 → 235 | pençe bacağı (−8) … Ø16 pim çekme halkası (227) |
| y | −8 … 253 → 261 | A başlık duvarı … B başlık duvarı (B ekseni 210 + 35 + 5 + 3) |
| z | 0 (pençe çevrilirse) ya da −54 … 1063 → 1063–1117 | pençe tırnağı … başlık duvarı (H_g 1003 + 60) |
| **Hacim / en uzun** | **≈ 65–68 L / 1063–1117 mm** | Rev B dikmeler tek başına 57 L / 1000 mm idi |
**Hedefle çelişki:** şartname §8 seçenek A "en uzun ≤ 1000 mm". Başlık duvarı (60 mm) bu hedefi aşıyor. Seçenekler: (a) 1063 kabul (EUR paletin 1200 boyuna sığar); (b) duvarlar menteşeli katlanır (6.3.6, +2 parça/başlık); (c) dış boru ve iç boru 60 mm kısalır → H1750'de bindirme azalır (RED adayı, Deniz). Öneri: (a), şimdilik.

## 5. Açık noktalar
| No | Konu | Sahip |
|---|---|---|
| R-15 | X pimlerinin y kaçıklığı (açıklık 616): X kuvveti × 1,16; X yüzü ≈ 1,77, BK-05 ≈ 1,83, P10 ≈ 0,95 (TAHMİN) → çerçeve ve detay yeniden koşusu; rev C halka z 3 öne alındı | Deniz (ilk iş), Emre (rev C) |
| R-16 | Pim sayısı: yaklaşık 30 pim/set, H değişince ünite başına 10 pim (2 dikme + 4 X + 4 bacak) → kurulum süresi | Zeynep (sayım), sonraki faz: kademe sayısı/varyant |
| R-17 | Başlık kovanı 42 mm boy + 3 mm yüz: X üst kuvveti ve LC-K4 3,7 kN (H + 60). İç tapa ile destek TAHMİN | Deniz |
| R-18 | X/bacak alt ucunda 8 mm kaçık burç: moment ≈ 78 N·m, ters simetrik ilk kusur | Deniz |
| R-12 | Katlı zarf 67,6 L / 1117 (CAD; pençe hariç 64,4 / 1063): kompaktlık ölçütü kötüleşti, en uzun > 1000 | Sami (§8); pençe katlı konumu (Emre) |
| R-19 | 44/38 özel boru ölçüsü (EN 10305-5) tedariki | Burak |
| — | Kol park klipsi ve bacak katlı tutucusunun yeri | Emre + Zeynep |
| — | Tepe kancası TK1 (kalkma) hâlâ yok; yeri başlıkta ayrılacak | Emre (sonra) |
