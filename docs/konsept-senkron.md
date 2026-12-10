# Senkron Teleskopik Mekanizma — Konsept Çalışması (2026-12-11 gecesi)

Sahibi: Kerem Yıldız (Baş Mühendis). Emre (Konseptler) ve Deniz (Analiz) kendi bölümlerini doğrudan ekler ya da mesajla gönderir; diğer bölümler Baş Mühendis'in.
Kaynak kararlar: `docs/kararlar.md` 2026-12-10 [SAMİ, canlı] 4 satır (senkron teleskop, ünite ≤ 25 kg, tık kilit, sık kademe); şartname §23 (taslak).
Durum: **KONSEPT / TASLAK** — bu dosyadaki hiçbir görüntü CLAUDE.md "Çizim teslim standardı" anlamında çizim değildir.

## 1. Referans — çift katlı dorse ara kat sistemleri (Kerem)
Yöntem: web araması 2026-12-11 (WebSearch/WebFetch). Yalnız sayfada okunan değerler yazıldı; sayfada olmayan "bulunamadı". Üretici kataloğu PDF'lerine (ray kesit çizimleri) ulaşılamadı.

| # | Sistem / kaynak | Kademe adımı | Kilit tipi | Taşıma | Çalıştırma |
|---|---|---|---|---|---|
| R1 | Ancra Lift-A-Deck II ([Overdrive](https://www.overdriveonline.com/trucking-gear/ancra-lift-a-deck-ii-adjustable-deck/)) | **1 inç (25,4 mm)** kademe ("positioned in 1-in. increments") | sayfada yok | kiriş başına **2200 lb (≈ 998 kg)** | duvar raylarında yukarı-aşağı kayar |
| R2 | Ancra Vers-A-Deck ([CCJ](https://www.ccjdigital.com/ancras-decking-system/), [HDT](https://www.truckinginfo.com/products/vers-a-deck-captive-decking-system-offers-versatility)) | bulunamadı | bulunamadı | kiriş WLL **3000 lb**; 4 kirişli düzende **750 lb kargo/kiriş** | kullanılmayınca tavana yakın saklanır (forklift açıklığı) |
| R3 | Kinedyne K2 Kaptive Beam ([Kinedyne](https://kinedyne.com/k2-kaptive-beam-double-decking-system)) | bulunamadı | **çelik kilit pençeleri + yaylı tetik mekanizması**, ayar aleti ile açılır | bulunamadı | Al alaşım ray, sürtünme düşük |
| R4 | Doleco ConnectedDeck ([HDT](https://www.truckinginfo.com/news/doleco-takes-trailer-double-decking-systems-to-a-new-level)) | bulunamadı | **tek çekişle bir taraf açılır**; kilit **forkliftin yukarı itmesine karşı** tasarlanmış | bulunamadı | yüksüz platform elle **13 s**'de konumlanır, indirme kuvveti **< 10 lb (≈ 44 N)**, kendini tavana kaldırır (dengeleme) |
| R5 | allsafe JUNGFALK katalog ([PDF](https://kfz-anzeiger.com/wp-content/uploads/2023/03/allsafe_jungfalk_1611.pdf)) | sistem rayı **25 mm** bağlama noktası aralığı; uçak rayı **25,4 mm** | KIM kirişte bir uç yaylı, boy ayarlı | bağlama noktası 300–2500 daN; KIM kiriş 300–650 daN (ara kat için olduğu yazmıyor) | ATD tek sıra ortak yükseklik / iki sıra kiriş başına ayrı |
| R6 | Schmitz Cargobull yükseklik değişken dorse, 2009 ([transport-online](https://transport-online.de/news/schmitz-cargobull-hoehenvariabler-trailer-4684.html)) | bulunamadı | yalnız "çapraz destekler yana katlanır ve kilitlenir" | **600 kg/çapraz kiriş, 400 kg/palet** (33 ek EUR palet) | — |
| R7 | Patent US11208028 "Remotely adjustable captive beam system" ([Google Patents](https://patents.google.com/patent/US11208028)) | sayı yok ("20 ya da 30" yuva/ray) | **yaylı döner mandal**: yay parmağı yuvaya iter; braket hafif indirilince parmağın düz yüzü **yuva alt kenarına oturur, yükü ray taşır**; ara yuvaları kamla atlar; yalnız yüksüzken hareket | — | motorlu, tek operatör uzaktan |
| R8 | Patent US8757944 "Adjustable decking system for supporting freight" ([Google Patents](https://patents.google.com/patent/US8757944)) | sayı yok ("eşit aralıklı yuvalar") | **3 parmaklı yaylı kilit** braket üzerinde pimde döner, yay parmakları raydaki 3 yuvaya iter; alt uçtaki **tırnakla** yaya karşı çevrilip açılır | — | elle ya da uzaktan |

**Çıkarımlar (SmartDeck'e uygulanışı):**
1. **Kademe adımı:** okunan iki değer 25 mm / 25,4 mm (R1, R5). Bizde dikme kademe deliğinde EN 1993-1-8 köprü şartı p1 ≥ 2,2·d0 (Ø14,5 → ≥ 32 mm; §13, denetim 11-29 B1) 25 mm'yi yuvarlak delikle engeller → **K-74: 50 mm** (16 kademe H1000…H1750); 25 mm ileride dikdörtgen yuva + iki mandal yarım adım kaydırmalı (vernier) ile.
2. **Kilit tipi:** sektörde ortak çözüm **yaylı döner dil/parmak, yük yuva alt kenarına** (R3, R7, R8). Sami'nin "tık" tarifiyle birebir: açarken parmak ara yuvaları kamla atlar ve kendiliğinden girer (R7), açma tırnakla yaya karşı (R8). → §23.5.
3. **Senkron/tek kişi:** R4'te bir taraf tek çekişle açılıp platform elle 13 s'de ayarlanıyor ve dengelenmiş (< 44 N) → §23.2-5 kaldırma kuvveti hedefi; dengeleme yayı SmartDeck'te de seçenek.
4. **Kapasite karşılaştırma:** dorse kirişleri 750 lb–2200 lb/kiriş (R1, R2), palet başına 400 kg (R6). SmartDeck 750 kg/palet bu sistemlerin palet başı değerinin ≈ 1,9 katı (R6'ya göre) — bizim yükümüz daha ağır, bu da çelişkinin (§4) kaynağı. Fark: dorse sistemi yükü **dorse duvarına** (sabit, rijit ray) aktarır; SmartDeck kendi dikmesini taşır.
5. Bulunamayan: E-track / decking ray yuva adımı (inç) resmi değeri, mandal dil ölçüleri. Üretici teknik föyü (PDF) erişilirse eklenir.

## 2. Konseptler (Emre)
(Emre ekleyecek)

## 3. Analiz (Deniz)
(Deniz ekleyecek)

## 4. Çelişki tablosu (Kerem)
(yazılıyor)

## 5. Sami'ye seçenekler (Kerem)
(yazılıyor)
