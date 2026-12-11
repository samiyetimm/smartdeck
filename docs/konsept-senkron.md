# Senkron Teleskopik Mekanizma — Konsept Çalışması (2026-12-11 gecesi)

Sahibi: Kerem Yıldız (Baş Mühendis). Emre (Konseptler) ve Deniz (Analiz) kendi bölümlerini doğrudan ekler ya da mesajla gönderir; diğer bölümler Baş Mühendis'in.
Kaynak kararlar: `docs/kararlar.md` 2026-12-10 [SAMİ, canlı] 4 satır (senkron teleskop, ünite ≤ 25 kg, tık kilit, sık kademe); şartname §23 (taslak).
Durum: **KONSEPT / TASLAK** — bu dosyadaki hiçbir görüntü CLAUDE.md "Çizim teslim standardı" anlamında çizim değildir.

## 1. Referans — çift katlı dorse ara kat sistemleri (Kerem)
Yöntem: web araması 2026-12-11 (WebSearch/WebFetch). Yalnız sayfada okunan değerler yazıldı; sayfada olmayan "bulunamadı". Üretici kataloğu PDF'lerine (ray kesit çizimleri) ulaşılamadı.

| # | Sistem / kaynak | Kademe adımı | Kilit tipi | Taşıma | Çalıştırma |
|---|---|---|---|---|---|
| D1 | Ancra Lift-A-Deck II ([Overdrive](https://www.overdriveonline.com/trucking-gear/ancra-lift-a-deck-ii-adjustable-deck/)) | **1 inç (25,4 mm)** kademe ("positioned in 1-in. increments") | sayfada yok | kiriş başına **2200 lb (≈ 998 kg)** | duvar raylarında yukarı-aşağı kayar |
| D2 | Ancra Vers-A-Deck ([CCJ](https://www.ccjdigital.com/ancras-decking-system/), [HDT](https://www.truckinginfo.com/products/vers-a-deck-captive-decking-system-offers-versatility)) | bulunamadı | bulunamadı | kiriş WLL **3000 lb**; 4 kirişli düzende **750 lb kargo/kiriş** | kullanılmayınca tavana yakın saklanır (forklift açıklığı) |
| D3 | Kinedyne K2 Kaptive Beam ([Kinedyne](https://kinedyne.com/k2-kaptive-beam-double-decking-system)) | bulunamadı | **çelik kilit pençeleri + yaylı tetik mekanizması**, ayar aleti ile açılır | bulunamadı | Al alaşım ray, sürtünme düşük |
| D4 | Doleco ConnectedDeck ([HDT](https://www.truckinginfo.com/news/doleco-takes-trailer-double-decking-systems-to-a-new-level)) | bulunamadı | **tek çekişle bir taraf açılır**; kilit **forkliftin yukarı itmesine karşı** tasarlanmış | bulunamadı | yüksüz platform elle **13 s**'de konumlanır, indirme kuvveti **< 10 lb (≈ 44 N)**, kendini tavana kaldırır (dengeleme) |
| D5 | allsafe JUNGFALK katalog ([PDF](https://kfz-anzeiger.com/wp-content/uploads/2023/03/allsafe_jungfalk_1611.pdf)) | sistem rayı **25 mm** bağlama noktası aralığı; uçak rayı **25,4 mm** | KIM kirişte bir uç yaylı, boy ayarlı | bağlama noktası 300–2500 daN; KIM kiriş 300–650 daN (ara kat için olduğu yazmıyor) | ATD tek sıra ortak yükseklik / iki sıra kiriş başına ayrı |
| D6 | Schmitz Cargobull yükseklik değişken dorse, 2009 ([transport-online](https://transport-online.de/news/schmitz-cargobull-hoehenvariabler-trailer-4684.html)) | bulunamadı | yalnız "çapraz destekler yana katlanır ve kilitlenir" | **600 kg/çapraz kiriş, 400 kg/palet** (33 ek EUR palet) | — |
| D7 | Patent US11208028 "Remotely adjustable captive beam system" ([Google Patents](https://patents.google.com/patent/US11208028)) | sayı yok ("20 ya da 30" yuva/ray) | **yaylı döner mandal**: yay parmağı yuvaya iter; braket hafif indirilince parmağın düz yüzü **yuva alt kenarına oturur, yükü ray taşır**; ara yuvaları kamla atlar; yalnız yüksüzken hareket | — | motorlu, tek operatör uzaktan |
| D8 | Patent US8757944 "Adjustable decking system for supporting freight" ([Google Patents](https://patents.google.com/patent/US8757944)) | sayı yok ("eşit aralıklı yuvalar") | **3 parmaklı yaylı kilit** braket üzerinde pimde döner, yay parmakları raydaki 3 yuvaya iter; alt uçtaki **tırnakla** yaya karşı çevrilip açılır | — | elle ya da uzaktan |

**Çıkarımlar (SmartDeck'e uygulanışı):**
1. **Kademe adımı:** okunan iki değer 25 mm / 25,4 mm (D1, D5). Bizde dikme kademe deliğinde EN 1993-1-8 köprü şartı p1 ≥ 2,2·d0 (Ø14,5 → ≥ 32 mm; §13, denetim 11-29 B1) 25 mm'yi yuvarlak delikle engeller → **K-74: 50 mm** (16 kademe H1000…H1750); 25 mm ileride dikdörtgen yuva + iki mandal yarım adım kaydırmalı (vernier) ile.
2. **Kilit tipi:** sektörde ortak çözüm **yaylı döner dil/parmak, yük yuva alt kenarına** (D3, D7, D8). Sami'nin "tık" tarifiyle birebir: açarken parmak ara yuvaları kamla atlar ve kendiliğinden girer (D7), açma tırnakla yaya karşı (D8). → §23.5.
3. **Senkron/tek kişi:** D4'te bir taraf tek çekişle açılıp platform elle 13 s'de ayarlanıyor ve dengelenmiş (< 44 N) → §23.2-5 kaldırma kuvveti hedefi; dengeleme yayı SmartDeck'te de seçenek.
4. **Kapasite karşılaştırma:** dorse kirişleri 750 lb–2200 lb/kiriş (D1, D2), palet başına 400 kg (D6). SmartDeck 750 kg/palet bu sistemlerin palet başı değerinin ≈ 1,9 katı (D6'ya göre) — bizim yükümüz daha ağır, bu da çelişkinin (§4) kaynağı. Fark: dorse sistemi yükü **dorse duvarına** (sabit, rijit ray) aktarır; SmartDeck kendi dikmesini taşır.
5. Bulunamayan: E-track / decking ray yuva adımı (inç) resmi değeri, mandal dil ölçüleri. Üretici teknik föyü (PDF) erişilirse eklenir.

## 2. Konseptler (Emre)
Durum: KONSEPT/TASLAK. Çizim standardı iddiası yok. Kontrol eden: —. Denetim bekliyor.
Model: build123d, gerçek kesitler (□ köşe radyüslü, iç ve dış boru ayrı, pencereler açık). Kod `cad/konsept_senkron/` (`_ks.py` ortak; `SK_a.py`, `SK_b.py`, `SK_c.py`; `calistir.py` kontrol + STEP + render; `karsilastir.py`).
Çalıştırma: `python3 cad/konsept_senkron/calistir.py SK-a --yer AB --render --step` ve ardından `python3 cad/konsept_senkron/karsilastir.py`. 3B görüntüleyici: `python3 cad/web3d.py --varyant SK-a --yer B`.
Ölçüler modelden alındı (`cad/cikti/SK-*/<A|B>/ozet.json`). Kütleler bowden, yay, cıvata, kaynak, pençe ve uç tapası olmadan verildi; Deniz bunlar için +2–3 kg TAHMİN ediyor (İ-59).
**Yerleşim adı (Kerem 12-11):** İÇ = köşe içi = dosyada "A" (66 palet). DIŞ = uçta dışarıda = dosyada "B" (60 palet).

**Revizyon R3 (bu gece, Deniz R2/İ-57 ve K-79 sonrası; bu bölümdeki sayılar R3):**
- Travers ve yatay kol Al ▭100×20×2,5. Yatay kol tek parça, travers ucundan karşı ünitenin traversine gider. Katlarken ortadaki rijit ekte ikiye katlanır (TAHMİN).
- X uçları İÇ'te dikmenin önüne alındı; dikme ekseninden 12,5 mm kaçık. Çapraz kolun alt düğümü 20 mm kaçık.
- Mandal K-79'a göre: köşe başına 4 yaylı **sürgü** diş (C45, kesit 22, yük yüksekliği 10), iki sıra pencere 24×12, adım 40, iki sıra arası 20 mm kaydırma → **20 mm efektif kademe**. Izgara 1010…1750, 38 kademe; H1000 → H1010 oldu.
  - Döner kanca yerine sürgü seçmemin nedeni: geri çekilen döner kancanın sırtı 6,5 mm dışarı çıkıyor ve yan zarfı 19,7 mm'ye taşıyordu. Sürgü yalnız kendi ekseninde 7 mm kayıyor, yük kayma yönüne dik (yük altında açılamaz). Kerem'in döner kanca kararından sapma; onaya sunuyorum.
  - Dişlerin yeri: İÇ'te ±x yüzlerinde (uç bandında geri çekik sırt x −15). DIŞ'ta ±y yüzlerinde; bunun için dikme y'de 4,5 mm içeri alındı, geri çekik sırt y −10,5.

| | SK-a İÇ (A) | SK-a DIŞ (B) | SK-b İÇ — ELENDİ (İ-61) | SK-c İÇ (SK-a'nın senkron alt seçeneği, İ-62) |
|---|---|---|---|---|
| Hareket zinciri (tek kişi) | Traversin ortasındaki sarı kol kaldırılır. İki iç □ dikme traverse kaynaklı olduğundan birlikte kalkar; X ve çapraz kol teleskopları kendiliğinden uzar | aynı | Bir başlık kaldırılır. 3 katlı makas bütün katları eşit açar ve öbür dikmeyi götürür | Bir başlıktaki tutamak kaldırılır. Kremayer pinyonu döndürür, Ø5 mil öbür pinyonu, öbür iç dikme aynı miktarda kalkar |
| "Tık" / bas-tut | Her 20 mm'de karşı yüzdeki 2 sürgü "tık" eder. Traversteki kırmızı tetik bas-tut ile bowden 8 sürgüyü + 2 X kilidini çeker | aynı | 4 diş/köşe + kızak pawl, pedal | aynı (tetik tutamakta) |
| Kademe adımı | 20 mm efektif (2 sıra × 40) | 20 | dikme 20; kızak kremayeri 8 → H adımı 17,6…47 | 20 |
| Dikme | Al □65×3 / □58×3. Dış z 8…948, iç L 960. H1750'de bindirme **166** | Al □65×3 / □58×3. Dış z −136…964, iç L 1100. Bindirme 322 | = İÇ | = İÇ |
| X | Bantta, yalnız çekme: U40×6×1,5 + lama 34×2,5 (çelik), kilitli. Pim-pim 1847, bindirme 273 | Al □35×2 / □30×2, pimsiz. Pim-pim 1830. **Deniz'e göre □55×2,5 gerekli; iki katman 111 mm, 70 mm banda sığmıyor (AÇIK)** | makas lama 40×5 × 6 | = İÇ |
| Kollar | Yatay ▭100×20×2,5, L 998. Çapraz U40×8×1,5 + lama 34×3, yan bantta; pim-pim 2005, bindirme 155 | Yatay L 1129. Çapraz pim-pim 2131, bindirme 169 | = İÇ | = İÇ |
| Ünite kütlesi (CAD, eksikler hariç) | **16,1 kg** (Al 9,2) | **17,8 kg** (Al 13,1) | 20,3 | 15,7 |
| Katlı kutu / en uzun | 145 × 813 × 1149 = **135 L / 1149 mm** | 139 × 821 × 1303 = **148 L / 1303 mm ✗** (İ-56) | 138 L / 1169 ✗ | 136 L / 1149 |
| Dış zarf uç / yan (mm) | **15,5 / 10,0** (16/11 ✓, pay 0,5 / 1,0) | **73,8 / 10,5** → 60 palet | 16,0 / 10,0 | 16,0 / 10,0 |
| Yük zarfı | Köşe kolonu 5,15 L (cep 70×70, bilezik bölgesinde 80). Seçenek 2'nin bedeli (İ-60) | **0** (yük kenara kadar) | = İÇ | = İÇ |
| Çatal açıklığı / çakışma | 0 / 0 (H1750, H1010, katlı; pim–delik temasları hariç) | 0 / 0 | 0 / 0 | 0 / 0 |
| Parça / çeşit | 53 / 19 (ünite) | 53 / 19 | 61 / 19 | 61 / 22 |

**Artı / eksi**
- **SK-a İÇ.**
  - Artı: 66 palet. Zarf 16/11 içinde. Katlı boy 1149 ≤ 1150. En hafif ünite. Senkron zinciri en kısa (rijit travers).
  - Eksi: her palette köşe kolonu (yük boy ya da en kısalır). X bantta ancak çekme kayışı olabiliyor (iki X + kilit). Travers palet izinde z H−20…H.
- **SK-a DIŞ.**
  - Artı: yük kenara kadar. Yük zarfı 0.
  - Eksi: 60 palet. Katlı 1303 > 1150. X □55 gereği uç bandına sığmıyor (2 × 55 > 70). Al payı büyük (13 kg).
- **SK-b:** tek pawl senkronu zarif ama makas lamaları zayıf eksende yetmiyor. Kızak kuvvetleri büyük. Elendi.
- **SK-c:** traversi kaldırıyor; üst palet yalnız başlıklarda oturuyor. Mil yalnız senkron yapıyor, yük dişte. Pinyon, kremayer ve mil yatağı 16 mm banda zor sığıyor (mil Ø5, katmanlar 5 mm). SK-a'ya alt seçenek.

**İnceleme cevapları (İ-56…İ-60, İ-65)**
- **İ-56 (DIŞ katlı 1303):** İç boru 1100'ü Deniz'in V1 boyu olarak almıştım; bindirme 322 bu yüzden. Asıl sınır başka:
  - DIŞ dikme zeminden başlıyor (z −144). Katlı yükseklik bu yüzden en az H_alt + 144 = 1154 > 1150; dikme tek başına sınırı aşıyor.
  - 1303'ün kaynağı çapraz kol: 1150 + 1150 iki parça, alt düğüm z −20.
  - ≤ 1150 için iki yol: (i) dikme 3 kademe (dış 760 / orta / iç) ve çapraz kol 3 parça. (ii) DIŞ'ta H_alt'ı 1000'den 1006'ya indirmek yetmez (1150 = 1006 + 144); ayrıca ayak pabucunun katlanması gerekir.
  - 12-12 işi.
- **İ-57:** R3'te travers/kol ▭100×20×2,5 ve kaçıklık 12,5/20 yapıldı (İÇ).
  - DIŞ'ta X dikme düzleminde kaldığı için kaçıklık hâlâ 62.
  - DIŞ'ta X □55×2,5 iki katmanı (111 mm) 70 mm banda sığmıyor. Bunu Deniz'e soru olarak gönderdim: (ii) bir □45 X + bir çekme laması mı, yoksa (iii) 3 parçalı pimli X mi?
  - R3 çerçeve koşusu Deniz'de (12-12).
- **İ-58:** yapıldı. K-79 iki sıra, adım 40, 20 mm efektif.
- **İ-59:** `ozet.json`'a "eksik_kalemler" satırı eklendi. Kaba blokları modele eklemek 12-12 işi.
- **İ-60:** `ozet.json`'a "yuk_zarfi_notu" eklendi: ihlal değil, seçenek bedeli.
- **İ-65:** İÇ'te uç pay 0,5 (15,5), yan pay 1,0 (10,0).

**Renderlar (KONSEPT/TASLAK):**
- `cad/cikti/SK-a/A/SK-a_A_{H1750_izo,katli_izo,mandal_yakin}.png`
- `cad/cikti/SK-a/B/…`, `cad/cikti/SK-b/A/…`, `cad/cikti/SK-c/A/…`
- Karşılaştırma: `cad/cikti/konsept-senkron-karsilastirma.png`
- STEP: `cad/cikti/SK-*/<A|B>/step/` (set H1750, set H1010, katlı ünite)

## 3. Analiz (Deniz)
Kaynak: `analiz/sonuclar/konsept_senkron.md` (script `analiz/konsept_senkron.py`, §13 kapalı form + cerceve.py 3D set; KABA, TAHMİN'ler orada).
- **≤ 25 kg fizibilite (750 kg @ H1750):** çelik S350 iç □ teleskop alt sınır **30,9–36,0 kg → RED**; Al 6082-T6 iç □ **18,9–22,9 kg** (kaynaklı 19,9–24,9) → mümkün. Çelikte ≤ 25 kg yalnız H1000 ≤ 375–625 kg / H1250 ≤ 500 kg. Zarf 16/11 teleskop L: L60×4 S_b 0,80, L100×5 1,83 → RED; 500 kg'da kazanç yok (K1a yükten bağımsız).
- **Konsept (a) Al □** (dikme □65×3/□58×3, X □45×2 pimli kesişim, kol □55×2,5 / □35×2, travers □40×2): H1750 oran 1,09 (S_b ≥ 3,27), λ_min 5,9, en zayıf dikme tepesi K4x; ünite ≈ 21 kg (pay ≈ 4 kg). Çelik □60×1,75: geçer ama 33,6 kg.
- **Serbest kayan X (mandalsız) RED:** oran 0,09, λ 1,3 (portal). X boyu kilitli olmalı. **Emre (a) yarım kollar (x 600 düğümü) mekanizma** → kollar dikme düğümlerinde üçgen.
- **(b) Makas RED:** lama 50×6 zayıf eksen Ncr 11,3 kN, statikte S_b < 1; kızak kuvveti H1000'de statik 24,5 / K3a 121 kN (açı 24°).
- **(c) Halat RED (yük taşırsa):** Ø5 S 1,36, mil Ø16×2 S 0,31 (Ø40×3 gerekir), uzama ≈ 40 mm → halat yalnız senkron; yük iç dikme mandalından.
- **Mandal:** köşe K3a 11,4 kN, kaçırma (traversli çiftte tek diş) 18,1 kN. Yaprak yay 20×2,5 / 20×4 eğilmede S 0,34 / 0,86 RED → çelik blok diş ≥ 22×10 (S 2,31), yay yalnız itici. Al t3 pencere: **köşe başına 2 diş şart**; p ≥ 40, h_w 10–14 (p ≥ 2,2·h_w); p 25'te kaçırma S 1,33 RED → sık kademe için iki sıra yarım adım kaydırılmış pencere (p 40 → 20 mm efektif). p ≤ 15 mm'de "kayma" K3a zarfında.
- BX 1150 → 1270 (dikme uçta dışarıda): oran 1,094 → 1,091, etkisiz.
- **DÜZELTME (ikinci koşu, pencere 22 mm):** alt sınır çelik 750/H1750 **34,4–38,5 kg** (çelikte ≤ 25 kg hiçbir H/yükte yok), Al **19,5–23,6** (kaynaklı 21,3–25,8). (a) Al seti dikme □70×3/□63×3 ile 1,09 / 21,4 kg.
- **K-78 varyantları (lama uzun kenar, üst bant z ≥ H−20):** üst bant bağlantısı K4x'te ≈ 4 kN basınç → ▭50×15 / ▭40×20 RED, **▭100×20×2,5 Al tek parça** şart. V1 (uçta dışarıda, □45 X + lama 25×3): H1750 oran 1,04, λ 8,1, ≈ 21,5 kg. V2 (köşe içi, lama X + lama): lama 25×3 RED (0,83), **lama 30×4: 1,06, λ 9,4, ≈ 23,8 kg** (□70×3 dikmeyle 1,09, ≈ 24,5).
- **Emre CAD f000b68:** SK-a A aynen 0,56, SK-a B aynen 0,43 → RED. Düzeltme: üst kol/travers ▭100×20×2,5; X ucu ve kol alt düğümü kaçıklığı (62/57) ≤ 20 mm ya da dikme □75×3 (A) / □70×3 (B); B'de pimsiz X □55×2,5. Düzeltilmiş: A 1,06–1,12 (≈ 17–19 kg), B 1,15 (≈ 21–22 kg).
- **Mandal (K-79):** 2 diş = aynı sıranın karşı iki yüzü; köşede 4 diş gövdesi (sıra A ±y, sıra B ±x, 20 mm kaydırılmış), her konumda 2'si taşır. Aynı sırada ardışık iki diş önerilmez (tolerans → tek diş taşır).

## 4. Çelişki tablosu (Kerem)
Soru: **teleskop (senkron) + ünite ≤ 25 kg + kenara kadar yük + dış zarf uç ≤ 16 / yan ≤ 11 (66 palet) + 750 kg @ H1750 + S_b ≥ 3,0** birlikte sağlanabiliyor mu?
**Cevap: HAYIR — iki bağımsız nedenle** (mevcut hesaplarla, konsept CAD'inden bağımsız):
- **(N1) Zarf ↔ teleskop ↔ burkulma:** 16/11 bandına sığan iç içe teleskop L'nin en iyisi L100×5 → S_b **2,30 / 2,06 / 1,92 / 1,83** (H1000/1250/1500/1750). En alçak kademe bile < 3,0. Mutlak 19/13'te (yerleştirme payı 0) L100×6 → 3,71 / 3,32 / 3,09 / **2,94** (H1750 RED). Kaynak: Deniz 12-09 `analiz/sonuclar/ddl8_teleskop.json` (t ≤ 5 yan 11 mm yığınıyla sınırlı; ince L sınıf 4, ρ 0,68).
- **(N2) Kütle ↔ çelik:** aynı L100×5 dikme 16,2 kg × 2 = **32,4 kg** (yalnız dikmeler > 25). Zarfı tamamen serbest bırakıp eleman bazında en hafif kare boru seçilse bile çelik S350GD ünite **34,4 kg** (iyimser alt sınır, 750 kg H1750; kötümser 38,5 — Deniz DÜZELTME pencere 22 mm; çelikte ≤ 25 kg hiçbir H/yükte yok) → RED. Kaynak: Deniz 12-11 `analiz/konsept_senkron.py alt` (bfd4526; dikme □60×1,75, X/kol dahil, birleşim payı TAHMİN).

| # | Esneyen şart | S_b @H1750 (dikme) | Ünite kg (alt sınır) | Kapılar | Kazanç / bedel | Kaynak |
|---|---|---|---|---|---|---|
| R0 | — (hepsi) | 1,83 (L100×5 çelik) | dikme çifti 32,4 → > 25 | **RED** (N1 + N2) | — | ddl8_teleskop.json |
| R1 | 750 → 500 kg | **aynı** (Deniz 12-11 500 kg ile yeniden koştu: belirleyici K1a 2,5 kN z400, yükten bağımsız) | iç □ çelik 30,9 → 28,7 (iyimser) | **RED** | Kazanç yok denecek kadar az; ticari bedel −%33 kapasite | konsept_senkron.json |
| R2 | H1750 → H1500 / H1000 | 1,92 / 2,30 (16/11) | çelik 29,9 / 25,3 | **RED** | En alçak kademe bile RED → H sınırı çözüm değil | aynı |
| R3 | Zarf 16/11 → mutlak 19/13 (pay 0) | 2,94 (L100×6), H1500 3,09 ✓ | dikme çifti 38,8 | **RED** (kütle; H1750) | H1500'e kadar burkulma açılır; yerleştirme payı 0 → 66 palet sahada riskli | ddl8_teleskop.json |
| R4 | Malzeme → Al 6082-T6 (zarf 16/11 içinde) | ≈ 1,83 × 70/210 ≈ **0,6** (E/3, aynı kesit, TAHMİN; Deniz: koşulmadı, RED) | — | **RED** | Zarf içinde Al işe yaramaz (rijitlik) | el hesabı |
| R5 | **Zarf/yük zarfı serbest + Al 6082-T6 □ teleskop** | ≥ 3,0 (alt sınır tasarımı; kritik K4y) | **19,5** iyimser / **23,6** kötümser (kaynaksız); kaynaklı 21,3 / 25,8 (Deniz DÜZELTME) | **GEÇER** (alt sınır) | 25 kg ancak Al + kare boru ile; dikme □65×3 Al dış ≈ 65 mm → zarf/yük kenarı esner (R6/R7) | konsept_senkron.json |
| R6 | R5 + dikme **uçta dışarıda** (x −70…0, y 0…65; yan zarf 11 korunur, yük kenara kadar ✓) | K-78 V1 (□45 X + uzun kenar lama 25×3): oran 1,04 (S_b ≥ 3,12), λ 8,1 | **≈ 21,5** (Deniz V1); Emre CAD R3 **17,8** (eksikler hariç) + 2–3 → **≈ 20–21 (TAHMİN)**; ama katlı **1303 > 1150** (dikme zeminden z −144 → tek başına 1154; 3 kademe gerekir) ve X □55×2,5 iki katman 111 mm > 70 mm uç bandı (AÇIK) | GEÇER (zarf + katlı hariç) | Dorse boyu: 13 620 / (1200 + 2·e) → e ≤ 81 mm ile **10 sıra = 30 set / 60 palet (−6 palet, −%9,1)**; ende 3 sıra aynı | §22.2-1 hesabı; Emre R3 |
| R7 | R5 + dikme **köşede içeride** (≈ 70 × 70 köşe cebi; 66 palet ✓) | K-78 V2 (lama X 30×4 + lama): oran 1,06, λ 9,4 | **≈ 23,8** (Deniz V2, lama 30×4); Emre CAD R3 **16,1** (eksikler hariç) + 2–3 → **≈ 18–19 (TAHMİN)**; katlı **1149** ✓, zarf 15,5/10,0 ✓ | GEÇER (yük zarfı hariç) | Kutu yük köşe cebine girmez → yük ya boyda 1200 → **1060 (−%12)** ya da ende 800 → 660 (−%17) geri çekilir (TAHMİN, yük dikdörtgen); köşe kolonu 5,15 L | geometri; Emre R3 |
| R8 | 25 kg TOPLAM → 2 modül (çelik) | R3'e bağlı | ≈ 39–60 (çelik) | zarfta yine RED (N1); iç □ çelikte 31–36 kg → 2 modül 15–18 kg | Kütle kapısını açar, burkulma kapısını açmaz; +1–2 kg bağlantı (TAHMİN) | Deniz 12-11 mesajı; paket B 59,6; DD-L8 53,3 |
| R9 | Dikme teleskopsuz (DD-L8 v0.2b L80×80×8 tek parça) + senkron kayar bilezik/X | 3,50 ✓ (DD-L8 v0.2b, Deniz 12-10) | **53,3** (CAD) | Sami (1)(2) esner | Zarf + kenara kadar + 66 palet + 750 kg H1750 korunur; tek ünite ≥ 2 modül | K-71, skor tablosu |

Bütçe (Deniz ilk koşu, R5 Al 750 kg/H1750; düzeltmeden önce): dikme 2 × 4,2 = 8,3 (□65×3 / iç □58×3) · X 2,9–5,9 (□35–55×2–2,5) · kollar 3,9 · ek + mekanizma 3,8 (TAHMİN) = 18,9–22,9 kg. Çelikte yalnız dikmeler 13,5 kg, kalan 11,5 kg'a X + kol + ek (≥ 14,3) sığmaz. Çelikte ≤ 25 kg yalnız H1000 ≤ 625 kg / H1250 ≤ 500 kg (iyimser).
**Mandal yükü (Deniz ön sayı):** köşe başına K3a **11,4 kN** (φ_K 3,65 × eksantrik 1,70) dikme eksenel kuvvetinin tamamı mandaldan geçer → S 2 için **22,8 kN** (f_u modunda 28,5 kN). Tek 20×2,5 yay çeliği dil yetmez; Al cidarda ezilme (25 × 3 mm yüzey → ≈ 300 MPa) Al için fazla → **mandal yükü çelik bir yuva/bilezik parçasına aktarılmalı** (TAHMİN, Deniz ~03:00 kesit).

**Okuma:** S_b'yi belirleyen yük değil (R1), yükseklik de değil (R2); **ince dış zarfın teleskop kesitini sınırlaması** (N1). Kütleyi belirleyen ise **çelik** (N2): 25 kg ancak Al kare boru teleskopla, o da 16/11 bandına sığmaz (R4). Yani Sami'nin dört 12-10 kararıyla 12-08 kararı (kenara kadar yük + 66 palet) **aynı anda** sağlanamaz; birinden vazgeçilmeli.
Kayıt: Deniz'in alt sınır taraması iyimser/kötümser kabuller içerir (ideal kafes, X kesişimi pimli, mekanizma payı TAHMİN). Gerçek konseptte mekanizma (traverse, mil, mandal, dengeleme yayı) için **+2…4 kg TAHMİN**. Gece sonu tablosu (R6/R7): Deniz K-78 çerçeveleri ve Emre CAD (f000b68) + Deniz düzeltmeleri → **uçta dışarıda 21,5–25, köşe içi 19–24 kg**: 25 kg her iki yerleşimde **sınırda**, 12-12 CAD düzeltmesiyle doğrulanmadan söz verilmez. Not: Emre'nin yerleşim kodu A = köşe içi (seçenek 2), B = uçta dışarıda (seçenek 1); Deniz V1 = uçta dışarıda, V2 = köşe içi.

## 5. Sami'ye seçenekler (Kerem) — [SAMİ KARARI] K-77
12-10'daki dört kararın (senkron teleskop, ≤ 25 kg ünite, tık kilit, sık kademe) **hepsi** korunuyor; 12-08'deki iki şarttan (yük kenara kadar, 66 palet) **biri** esniyor (seçenek 1–2) ya da 12-10'dan ikisi esniyor (seçenek 3). Güvenlik (S_y ≥ 2, S_b ≥ 3) hiçbir seçenekte esnemez.

| | 1 Dikme uçta dışarıda (DIŞ) | **2 ★ Dikme köşede içeride (İÇ)** | 3 Teleskopsuz dikme + senkron bilezik |
|---|---|---|---|
| Dikme | Al 6082-T6 □65×3 / iç □58×3 teleskop, kısa ucun dışında (x −70…0, y 0…65) | Aynı kesit, ayak izinin köşesinde (≈ 70 × 70 cep) | Çelik L80×80×8 tek parça (DD-L8 v0.2b), bilezik senkron kayar |
| Esneyen şart | **66 → 60 palet/dorse (30 set, −%9,1)**; uç zarfı 16 → ≈ 70–75 mm | **Yük kenara kadar değil:** yük boyda 1200 → ≈ 1060 (−%12) ya da ende 800 → 660 (−%17) | **Ünite ≤ 25 kg** (≈ 53 kg → 2–3 modül) ve "bütün elemanlar teleskopik" (dikme sabit boy) |
| Korunan | Yük kenara kadar, yan zarf 11, 750 kg @H1750, ≤ 25 kg, senkron, tık | 66 palet, zarf 16/11, 750 kg, ≤ 25 kg, senkron, tık | Zarf 16/11, kenara kadar, 66 palet, 750 kg @H1750 (S_b 3,50) |
| Ünite kütlesi | CAD R3 17,8 + eksik 2–3 ≈ 20–21; 3 kademe dikme + X çözümüyle artar (TAHMİN 22–25) | CAD R3 **16,1** + eksik 2–3 ≈ **18–19** (TAHMİN; Deniz V2 kapalı form 23,8 üst sınır) | 53,3 kg (CAD) |
| Katlı boy / hacim | R3 **1303 mm ✗** / 148 L (≤ 1150 için 3 kademe dikme + 3 parçalı çapraz kol) | R3 **1149 ✓** / 135 L | 1136 / 84 L (orta ek H1750 RED açık) |
| Artı | Tek kişi gerçekten 1 ünite taşır; Sami'nin bütün 12-10 kararları; alt palet hacmi tam; analiz yolu açık (kapalı □, sınıf ≤ 3) | Dorse sayısı aynı; zarf aynı | En olgun tasarım (3 gece analiz), 66 palet + kenara kadar |
| Eksi | Dorsede −6 palet; Al ekstrüzyon kalıbı + çelik mandal kovanı (Al–çelik yalıtım); Al maliyet ≈ ×2 €/kg (TAHMİN); 25 kg payı 0–6 kg — mekanizma ağırlaşırsa aşılır | Her palette yük hacmi −%12…17 (dorse başına toplam hacim seçenek 1'den de düşük: 66 × 0,88 ≈ 58 eşdeğer palet < 60) | Tek kişi kurulum için modül taşıma; Sami'nin 12-10 (1)(2) kararlarına ters |
| Gece (TAHMİN) | 3–4 gece konsept → CAD → FEA | Aynı | 1–2 gece (bilezik senkron + mandal) |

**Önerim (gece sonu, R3 sonrası): 2 ★ (İÇ).** İlk önerim 1 idi; koyduğum şart ("DIŞ > 25 kg ya da katlı > 1150 çıkarsa 2'ye dönülür") R3 CAD'inde tetiklendi: DIŞ katlı 1303 (dikme zeminden başladığı için tek başına 1154; 3 kademe teleskop + 3 parçalı çapraz kol gerekir → parça, mandal ve kütle artar) ve DIŞ'ta X □55×2,5 uç bandına sığmıyor. İÇ: 66 palet, zarf 16/11, katlı 1149, en hafif (≈ 18–19 kg TAHMİN), senkron zinciri en kısa. Bedeli: her palette köşe kolonu → yük boyda ≈ 1060 (−%12); dorse başına eşdeğer ≈ 58 palet hacmi, DIŞ'ın 60'ına yakın (−%3). Sami yük hacmini dorse sayısından önemli görürse 1 (DIŞ) 12-12'de 3 kademe fizibilitesiyle yeniden açılır.
**Kaldıraç olmayanlar (Sami'ye bilgi):** 750 → 500 kg (S_b kazancı 0), H1750 → H1500 (16/11'de H1000 bile RED), Al'i ince zarfa koymak (S_b ≈ 0,6).
