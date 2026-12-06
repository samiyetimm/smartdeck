# Çalışma Yöntemi Önerisi — "Gece başına tek, bitmiş teslim" ve Prototip v0

| Alan | Değer |
|---|---|
| Yazan | Kerem Yıldız (Baş Mühendis), 2026-12-06 |
| Görevi veren | Sami, Selin Aydın üzerinden |
| Durum | **ÖNERİ.** CLAUDE.md, `docs/gorevler.md` ve `docs/kararlar.md` değiştirilmedi. Sami onaylarsa ilk gece (2026-12-07 00:21) uygulanır |
| Kaynaklar | `docs/inceleme-2026-12-0{2..6}.md`, `docs/entegrasyon/2026-12-06.md`, `docs/vardiya-notu.md`, `docs/genel-yapi.md`, `docs/arayuzler.md` a2.1, `git log` (70 commit), `cad/cikti/**/resim/*.pdf` (10 PDF, 36 sayfa), Selin'in 12-06 token ölçümü |

## Sami için özet (10 satır)
1. **Teşhis:** 6 gecede 30 parça resmi ÇİZİM oldu, bugün yalnız **7'si geçerli (%23)**. Net ilerleme **gecede ≈ 1,2 geçerli parça**. İç boru SD-DK-02 6 gecede 5 revizyon gördü (A→E).
2. Kök neden 1: **çizim analizden önce ya da onunla aynı anda yapılıyor.** 12-06'da Emre rev D'yi 23 dakikada çizdi. Deniz paket B'yi 64. dakikada buldu ve çizim aynı gece geçersiz oldu.
3. Kök neden 2: **hiçbir şey dondurulmuyor.** 6 gecede şartname 6 sürüm çıktı (v1.3→v1.8), son 2 gecede 18 karar alındı (K-25…K-42), ve her biri çizim geçersiz kıldı.
4. Kök neden 3: **kapsam dağınık, koordinasyon ağır.** Gece 868k token harcanıyor, bunun ≈ %45–50'si geçerli çıktıya dönüşmüyor (TAHMİN).
5. **Önerim (seçenek B): "Dondur → Çiz → Denetle".** Önce bir grubun geometrisi Deniz'in CAD koşusuyla dondurulur, sonra çizilir. Her gece 1 hedef ve 2 ajan çalışır, Kerem sonda 10 dakikalık kapı yapar. Yeni bulgu v0'ı değil v1'i değiştirir.
6. **Prototip v0 envanteri:** 37 kalem, 7 iş paketi. Bugünkü ilerleme **%39** (eski resim emeği sayılırsa) ya da **%24** (yalnız tam geçerli adımlar).
7. **v0 bitiş, araçlar kapalı:** nominal **2026-12-13**, kayıp gece payıyla **2026-12-16**. Paket: resim seti, BOM, kesim listesi. STEP ve FEA yok.
8. **v0 bitiş, ağ izni açılırsa:** v0 + STEP + kritik FEA nominal **2026-12-18**, payla **2026-12-21**. Araç değişimi v0 bitmeden yapılmaz.
9. Gece başına token ≈ 400–530k (bugün 868k, ≈ −%45, TAHMİN).
10. **Senden 12-07 00:21'e kadar:** S-1 yöntem (A / **B** / C), S-2 paket B + etiket, S-3 v0 dondurma ve Al malzemenin v1'e ertelenmesi. **12-09'a kadar:** S-4 ağ/paket izni.

### Sami'nin kararı S-1 (3 seçenek)
| | Seçenek | Gece/token (TAHMİN) | v0 bitiş (araç kapalı) | Artı | Eksi |
|---|---|---|---|---|---|
| A | Gece = tek parça grubu, 2 ajan, **dondurma yok** | 450–550k | belirsiz (12-15…12-20) | Hemen başlar, kural değişikliği az | Analiz yeni bulgu verdikçe döngü sürer. Kök neden 1 ve 2 çözülmez |
| **B** | **Dondur → Çiz → Denetle + v0/v1 kuralı** (önerim) | **400–530k** | **12-13 (P80 12-16)** | Döngüyü kırar. Her gecenin çıktısı kalıcıdır, ilerleme yüzdesi ölçülebilir | Bilinen küçük bulgular v0'da kalır (v1 listesi). Dondurma geceleri çizim üretmez |
| C | Tek ajan gecesi (Emre), haftada 1 analiz + denetim + entegrasyon gecesi | 250–330k | 12-18…12-22 | En ucuz yol | Hatalar haftada bir yakalanır ve toplu revizyon gerekir. Kalite kapısı gecikir |

---

## 1. Teşhis: döngü nerede kırılıyor (sayılarla)

### 1.1 Çizim geçerlilik defteri (parça no bazında, `docs/inceleme-*`)
| Gece | ÇİZİM olan | Sonradan geçersiz kılan | Bugün geçerli |
|---|---|---|---|
| 12-01 | 5: DK-01, DK-02, DA-01, AY-01, BK-02 (rev A) | v1.3 kesit bazı (12-02) | 0 |
| 12-02 | 5: DA-00, DK-01, DK-02, BK-03, DA-01 (rev B) | M-4a halka z3 (12-04), K-26 (12-05), K-34 (12-06) | 1 (DA-01) |
| 12-03 | 3: DB-00, BK-05, BK-03-1 | M-4a, BK-05 rev C sırtsız (12-04), K-34 | 1 (BK-03-1) |
| 12-04 | 6: DK-03A/B, XC-00/01/02/03 | K-28 Ø12, K-29 burç (12-05), K-34/K-37 kovan (12-06) | 0 |
| 12-05 | 7: KL-01/02/11/12/13 rev A, DK-02 rev C, BK-03 rev C | K-28 (KL rev B), K-26/K-34 (DK-02) | 1 (BK-03 rev C) |
| 12-06 | 4: KL-02/11/12/13 rev B (KL-01 ve DK-02 rev D taslak) | — | 4 |
| **Toplam** | **30** | **23 geçersiz (%77)** | **7 (%23)** |

- Gece başına net geçerli çizim: 7 / 6 gece = **1,2 parça no**. 12-06 gecesinin neti ≈ 0: 4 yeni çizim geçerli oldu, K-34/K-37 ile 4 eski (DK-01, DA-00, DB-00, DK-03A/B) geçersiz kaldı.
- SD-DK-02 iç boru revizyonları: A □55×2 → B □65×2 → C (Ø10,5 başlık deliği) → D □64,5×2,5 → E □63,4×2,5 (bekliyor). Kesit 4 kez değişti.
- Ayşe'nin denetim yükü de boşa gidiyor. 12-06'da denetlenen 10 parçanın 2'si (KL-13 rev A, XC seti) zaten geçersiz revizyonlardı.

### 1.2 Kök nedenler
| # | Kök neden | Kanıt | Etkisi |
|---|---|---|---|
| K1 | **Sıra ters.** Çizim, analiz kesiti bağlamadan önce ya da aynı gece paralel yapılıyor | 12-06: Emre 23 dakikada bitirdi (DK-02 rev D), Deniz 64. dakikada paket B'yi buldu. 12-05: KL rev A çizildi, aynı gece K-28 Ø12 ile rev B'ye düştü | Geçersiz çizimin ≈ yarısı aynı gece ya da ertesi gece düşüyor |
| K2 | **Dondurma noktası yok.** Gereksinim, yük durumu ve analiz modeli sürekli kayıyor | Şartname v1.3→v1.8: 6 gecede 6 sürüm. K-25…K-42: 2 gecede 18 karar. Sami kararları: LC-K4 "olası", H1750 250 kg. Analiz–model uyuşmazlığı: X □50/45/40 ↔ gerçek 44/38 (K-41) | Her karar bir kesit ya da delik değiştiriyor → 23 geçersiz çizim |
| K3 | **Kapsam dağınık, koordinasyon ağır.** 3–4 ajan aynı anda, gecede 5–8 konu | Açık kalemler birikiyor: R-17, R-20, R-21 üç gecedir hesapsız. 12-06'da 7 ofis görüşmesi, 5 defter eki commit'i, 94 satırlık entegrasyon raporu | Token: aşağıda |

### 1.3 Token dağılımı (2026-12-06, ölçülen + TAHMİN)
| Kalem | Token | Pay | Not |
|---|---|---|---|
| Emre (model + 5 sayfa) | 307k | %35 | Ölçülen. Bunun ≈ %20'si protokol okuma, 3 defter eki ve mesaj (TAHMİN) |
| Deniz (analiz) | 204k | %23 | Ölçülen. Bunun ≈ %20'si protokol (TAHMİN) |
| Ayşe (denetim) | 183k | %21 | Ölçülen. Bunun ≈ %30'u geçersiz revizyonların denetimi (TAHMİN, KL-13 rev A ve XC) |
| Kerem (entegrasyon) | 174k | %20 | Ölçülen. Tamamı koordinasyon, inceleme ve karar |
| **Toplam** | **868k** | | + Selin ana oturum |
| ↳ Koordinasyon, defter ve entegrasyon | ≈ 275k | **≈ %32** | TAHMİN. Ortak dosyalar ≈ 360 kB: şartname 109 kB, arayüzler 38 kB, kararlar 38 kB, Emre defteri 53 kB |
| ↳ Aynı gece ya da ertesi gece geçersizleşen iş | ≈ 120k | **≈ %14** | TAHMİN. DK-02 rev D çizimi, eski revizyon denetimleri |
| ↳ Kalıcı çıktıya giden | ≈ 470k | **≈ %54** | TAHMİN |

---

## 2. Prototip v0 kalan iş envanteri

**Puanlama.** M model %25 (paket B'ye güncel = ●, eski = ◐), R resim %40 (geçerli ÇİZİM = ●, eski ya da taslak = ◔ ve %30 kredi alır, yok = ○), A analiz %15 (doğrulandı = ●, kaba/TAHMİN/şartlı = ◐), D denetim %20 (geçerli revizyonda Ayşe = ●).

**v0 kapsamı.** Dikme, başlık, X, kol/bacak, pim, pençe, etiket, ünite ve set montaj resmi, BOM, kesim listesi. STEP ve FEA ayrıca senaryo B'de ele alınır. Kalemler eşit ağırlıklı (37 kalem); kalem puanı = Σ adım ağırlığı × kredi.

| İP | Parça / kalem | M | R | A | D | % | Not |
|---|---|---|---|---|---|---|---|
| İP-1 | SD-DK-01 dış boru □70×2,5 | ◐ | ◔ | ◐ | ○ | 32 | rev B □70×2 geçersiz (K-34) |
| İP-1 | SD-DK-02 iç boru □63,4×2,5 | ◐ | ◔ | ◐ | ○ | 32 | rev B/C/D geçersiz; rev E |
| İP-1 | SD-DA-01 L kılıf L73×73×3 | ● | ● | ◐ | ● | 92 | rev B geçerli, dış ölçü 70 değişmedi (TAHMİN) |
| İP-1 | SD-AY-01 taban plakası | ● | ◔ | ◐ | ○ | 44 | ayrı parça resmi yok |
| İP-1 | SD-BK-03 manşonlu kulak rev C | ● | ● | ● | ● | 100 | rev C + Ayşe 12-06 şartlı |
| İP-1 | SD-BK-03-1 yarım manşon | ● | ● | ◐ | ● | 92 | rev B geçerli (TAHMİN) |
| İP-1 | SD-BK-03-3 X alt kulağı (yeni, K-29) | ● | ○ | ◐ | ○ | 32 | resim yok |
| İP-1 | SD-BK-05 kaçık kutu çatal rev C | ● | ◔ | ◐ | ○ | 44 | rev A resmi; R-20 açık |
| İP-1 | SD-DA-00 A dikmesi kaynaklı grup | ◐ | ◔ | ◐ | ○ | 32 | rev B geçersiz |
| İP-1 | SD-DB-00 B dikmesi kaynaklı grup | ◐ | ◔ | ◐ | ○ | 32 | rev B geçersiz |
| İP-2 | SD-DK-03A köşe başlığı A | ◐ | ◔ | ○ | ○ | 24 | kovan □72×3 → □70×2,5 (K-37); R-17 hesapsız |
| İP-2 | SD-DK-03B köşe başlığı B | ◐ | ◔ | ○ | ○ | 24 | aynı |
| İP-2 | SD-DK-03-2 iç tapa □55×3 | ● | ◔ | ◐ | ○ | 44 | □60 → □55 (K-26) |
| İP-3 | SD-XC-00 X alt montajı | ◐ | ◔ | ◐ | ○ | 32 | K-28/29/34 ile geçersiz; X α payı %0,4 |
| İP-3 | SD-XC-01 X dış kademe □50×2,5 | ● | ◔ | ◐ | ○ | 44 | Ø12,5 + ortalı burç |
| İP-3 | SD-XC-02 X orta kademe □44×2,5 | ● | ◔ | ◐ | ○ | 44 | Ø12,5 |
| İP-3 | SD-XC-03 X iç kademe □38×3,0 | ◐ | ◔ | ◐ | ○ | 32 | t2,5 → t3,0 + dil uç (K-34/39) |
| İP-4 | SD-KL-01 yatay kol dış + düğüm | ◐ | ◔ | ○ | ○ | 24 | düğüm RED → rev C manşon (K-38) |
| İP-4 | SD-KL-02 yatay kol iç + kovan | ● | ● | ◐ | ○ | 72 | rev B ÇİZİM, denetim bekliyor; İ-13 |
| İP-4 | SD-KL-11 bacak dış kademe | ● | ● | ● | ○ | 80 | rev B ÇİZİM, denetim bekliyor |
| İP-4 | SD-KL-12 bacak orta kademe | ● | ● | ● | ○ | 80 | rev B ÇİZİM, denetim bekliyor |
| İP-4 | SD-KL-13 bacak iç kademe + dil t8 | ● | ● | ◐ | ○ | 72 | rev B ÇİZİM (şartlı), denetim bekliyor |
| İP-5 | SD-PM-01 Ø16 dikme pimi | ● | ○ | ● | ○ | 40 | parça resmi yok |
| İP-5 | SD-PM-02 yay gövdesi Ø32 | ● | ○ | ◐ | ○ | 32 | |
| İP-5 | SD-PM-03 tutsak pim yayı | ● | ○ | ○ | ○ | 25 | yay şartnamesi yok |
| İP-5 | SD-PM-10 Ø10 tutsak pim | ● | ○ | ◐ | ○ | 32 | K-39 şartlı |
| İP-5 | SD-PM-12 V-yaylı buton kilidi | ● | ○ | ○ | ○ | 25 | R-21 hesapsız |
| İP-5 | SD-PM-13 Ø12 kademe pimi | ● | ○ | ● | ○ | 40 | |
| İP-6 | SD-AY-00 pençe grubu | ◐ | ○ | ○ | ○ | 12 | taslak |
| İP-6 | SD-AY-02 pençe | ◐ | ○ | ◐ | ○ | 20 | büküm RED → köşe lamı |
| İP-6 | SD-AY-03 bağlantı braketi | ○ | ○ | ○ | ○ | 0 | model yok |
| İP-6 | Köşe lamı (no atanmadı) | ○ | ○ | ○ | ○ | 0 | model yok |
| İP-7 | SD-U-00 ünite montaj resmi | ◐ | ○ | ◐ | ○ | 20 | montaj_urun.py TASLAK, paket B yok |
| İP-7 | SD-00 set montaj resmi (balon + liste) | ◐ | ○ | ◐ | ○ | 20 | |
| İP-7 | BOM (v0) | ◐ | ◔ | ◐ | ○ | 32 | rev B BOM eski |
| İP-7 | Kesim listesi (profil boy/adet) | ○ | ○ | ○ | ○ | 0 | |
| İP-7 | SD-ET-01 etiket + renk kodu | ◐ | ○ | ◐ | ○ | 20 | §19.2 geçici; H1125/H1250 eksik |

| İş paketi | Kalem | Bugün |
|---|---|---|
| İP-1 Dikme grubu | 10 | %53 |
| İP-2 Köşe başlığı | 3 | %31 |
| İP-3 X grubu | 4 | %38 |
| İP-4 Kol/bacak | 5 | %66 |
| İP-5 Pim ailesi | 6 | %33 |
| İP-6 Pençe | 4 | %8 |
| İP-7 Montaj ve listeler | 5 | %18 |
| **Toplam** | **37 kalem / 7 İP** | **%38,6** (katı sayımla, yalnız ● adımlar: **%24,1**) |

- Geçerli ÇİZİM 7 kalem, denetimli 3, dört adımı da tam olan 1 (SD-BK-03).
- STEP: 0/37. Senaryo B'de ayrı iş paketi İP-8 olur. FEA: 0, ayrı iş paketi İP-9 (X üst ucu, KL-01 düğümü, kovan R-17, dikme pim bölgesi A15).

---

## 3. Yöntem seçenekleri

| | A: Tek grup, 2 ajan, dondurmasız | **B: Dondur → Çiz → Denetle** | C: Tek ajan + haftalık toplu kontrol | (Referans) Bugünkü |
|---|---|---|---|---|
| Gece yapısı | Emre + Deniz ya da Emre + Ayşe, dönüşümlü | Dondurma gecesi: Emre + Deniz. Çizim gecesi: Emre çizer, Ayşe önceki gecenin setini denetler. Kerem sonda kapı | Emre tek başına 5 gece; 6. gece Deniz + Ayşe + Kerem | 3 ajan + Kerem entegrasyonu |
| Token/gece (TAHMİN) | 450–550k | 400–530k | 250–330k (kontrol gecesi ≈ 550k) | 868k |
| Süre/gece (TAHMİN) | 40–65 dk | 30–65 dk | 25–40 dk | 64 dk (Deniz) |
| Net geçerli çizim/gece (TAHMİN) | 2–4, ama düşme riski sürer | **4–8** (dondurulmuş geometri) | 4–8 üretim; ≈ %30'u kontrolde geri döner | 1,2 |
| Artı | Basit, kural değişikliği az | Kök neden K1 ve K2 kapanır, çıktı kalıcı, % ölçülebilir | En ucuz yol | Her şey paralel ilerler |
| Eksi | K1/K2 sürer: analiz bir şey bulunca yine geri dönülür | Bilinen küçük bulgular v0'da kalır (v1 listesi). 2 gece "çizimsiz" | Hata geç yakalanır, toplu revizyon gerekir, kalite kapısı haftalık kalır (CLAUDE.md C ile gerilim) | Döngü |

### Protokolü hafifletme (kalite kapısı düşmeden; bütün seçeneklerde)
| Kalan (değişmez) | Kısalan | Kalkan |
|---|---|---|
| CLAUDE.md çizim standardı A/B/C maddeleri; Kerem kontrolü ("kontrol eden"); Ayşe denetimi (kural 2); defter kaydı (kayıtsız iş bitmiş sayılmaz); KARAR yalnız Kerem; TAHMİN işareti | **Defter:** tek kayıt, ≤ 10 satır, gece sonunda yazılır. **Entegrasyon:** 2 ajanlı gecede ≤ 30 satırlık "gece kartı" (teslim, hüküm, % değişimi, yarının hedefi). **Başlangıç okuması:** ≤ 4 dosya (kendi son defter kaydı, gece kartı, `cad/parametreler.py`, şartnamenin ilgili §'si). **İnceleme:** yalnız gecenin teslimi | Aynı gece "defter eki" commit'leri (12-06'da 5 adet). Geçersiz revizyonların denetimi. Dondurma gecesi dışında şartname sürümü. Bir gecede birden fazla hedef |

---

## 4. Önerilen yöntem (B) ve takvim

### 4.1 Kurallar
1. **WIP = 1:** her gece tek hedef ve tek teslim. Hedef bitmezse ertesi gece aynı hedefe devam edilir, yeni hedef açılmaz.
2. **Sıra:** grup geometrisi önce Deniz'in `cad/parametreler.py`'den yaptığı koşuyla doğrulanır ve Kerem dondurma KARAR'ı verir. Ancak bundan sonra çizilir. Dondurulmamış bir şey çizilmez.
3. **v0/v1 kuralı:** dondurulmuş v0 geometrisi yalnız iki durumda değişir. (a) Prototip test personeli için güvenlik riski ya da prototipin üretilememesi veya monte edilememesi (çakışma). (b) Sami'nin talimatı. Diğer her bulgu v1 listesine yazılır (önerilen dosya `docs/v1-bulgular.md`). v0 için bulgu, test kapsamı veya etiket kısıtıyla yönetilir: ör. "v0 H1750 yalnız test 5 sonrası yüklenir".
4. **Bitti kriteri (gece):** hedef setin bütün sayfaları Kerem kapısında ÇİZİM, defter kaydı yazılmış, `docs/gorevler.md` yüzdesi güncellenmiş, commit edilmiş. Ayşe denetimi ertesi gece gelir; antet o güne kadar "denetim bekliyor" kalır.
5. **Ajan:** aynı anda 2 ajan. Kerem kapısı ikisi bitince 10–15 araç çağrısıyla yapılır (≈ 50–80k token).

### 4.2 Takvim — Senaryo 1: araçlar kapalı (yedek yol: numpy STL + matplotlib A3)
| Gece (00:21) | Hedef teslim | Ajanlar | "Bitti" kriteri | Beklenen % (TAHMİN) |
|---|---|---|---|---|
| **12-07** | **v0 geometri dondurma** (İP-1…İP-5): paket B `parametreler.py` + model, kütle, zarf, çakışma; Deniz CAD koşusu (kaçıklıklar CAD'den), R-17 kovan (< 2,0 ise önceden kararlaştırılmış □72×3'e dönülür, yeni döngü açılmaz), KL-01 manşon, R-20, R-21, H1125/H1250 | Emre + Deniz | Deniz tablosunda bütün üyeler GEÇER ya da önceden tanımlı yedek uygulanmış; çakışma 0; Kerem K-43 "v0 dondu" + şartname v1.9 (v0'ın son sürümü) | 39 → 50 |
| 12-08 | **İP-1 dikme grubu resim seti**: DK-01 rev C, DK-02 rev E, DA-00/DB-00 rev C, BK-03-3, BK-05 rev C, AY-01 (≈ 8 sayfa, mevcut scriptlerin revizyonu) | Emre + Ayşe (KL rev B + v0 analiz yöntemi denetimi) | 8 sayfa ÇİZİM; KL rev B denetlendi | 50 → 62 |
| 12-09 | **İP-2 + İP-3 başlık ve X seti**: DK-03A/B rev C, DK-03-2, XC-00/01/02/03 rev C (≈ 7 sayfa) | Emre + Ayşe (dikme seti denetimi) | 7 sayfa ÇİZİM; dikme seti denetlendi | 62 → 72 |
| 12-10 | **İP-6 pençe dondurma** + KL-01 rev C resmi: AY-02 + köşe lamı + AY-03 modeli; pençe ≥ 19,2 kN hesabı | Emre + Deniz | Pençe hesapları GEÇER; KL-01 rev C ÇİZİM; K-44 "pençe dondu" | 72 → 78 |
| 12-11 | **İP-5 + İP-6 resimleri**: pim ailesi (6 parça, aile tablolu 2–3 sayfa) + pençe seti (≈ 3 sayfa) | Emre + Ayşe (başlık, X ve KL-01 denetimi) | ≈ 6 sayfa ÇİZİM | 78 → 87 |
| 12-12 | **İP-7 montaj ve listeler**: SD-U-00 + SD-00 montaj resmi (balon + parça listesi), BOM v0, kesim listesi, SD-ET-01 | Emre + Ayşe (pim ve pençe denetimi) | Montaj resimleri ÇİZİM; BOM ile CAD kütle farkı ≤ %2 | 87 → 95 |
| **12-13** | **v0 kapanış**: montaj/BOM denetimi, düzeltmeler, "Prototip v0 resim seti" dizini (birleşik PDF + liste) | Ayşe + Emre (düzeltme) | 37/37 kalem ●●●● (A adımında ◐ kabul: v1 listesine bağlanmış ise) | 95 → 100 |
| 12-14…12-16 | Tampon: kayıp gece (11-29'da 2 vardiya kullanım sınırıyla düştü) ve düzeltme turları | — | — | — |

**v0 bitiş: nominal 2026-12-13, P80 2026-12-16** (2 kayıp gece ve 1 düzeltme turu varsayımıyla, TAHMİN).

### 4.3 Takvim — Senaryo 2: ağ/paket izni açılırsa (build123d + FreeCAD TechDraw + Gmsh/CalculiX)
- **Kural:** v0 resim seti yedek yolla tamamlanır. Araç değişimi v0'ın ortasında yapılmaz, çünkü aynı seti iki araçla çizmek döngüyü geri getirir.
- İzin 12-09'a kadar gelirse:

| Gece | Hedef | Ajanlar |
|---|---|---|
| 12-07…12-13 | Senaryo 1 ile aynı | — |
| 12-14 | Araç kurulumu ve doğrulama: build123d basit parça → STEP; CalculiX'te el hesabıyla karşılaştırma testi | Emre + Deniz |
| 12-15…12-17 | **İP-8 STEP** (37 kalem, gecede ≈ 12–15, TAHMİN) ‖ **İP-9 FEA** (X üst ucu, X α payı %0,4; KL-01 manşon; kovan R-17; dikme pim bölgesi A15) | Emre + Deniz |
| 12-18 | FEA ve STEP denetimi | Ayşe + Kerem |

**v0 + STEP + FEA bitiş: nominal 2026-12-18, P80 2026-12-21** (TAHMİN). FEA sonucu v0/v1 kuralına tabidir. RED yalnız test güvenliğini etkiliyorsa v0'a revizyon açılır (+1–2 gece). Aksi halde bulgu v1'e gider ve v0'ın test kapsamı daraltılır.
- İzin 12-12'den sonra gelirse STEP ve FEA, v1 takvimine geçer.

### 4.4 Sami'nin kararları — takvimdeki yeri
| No | Karar | Son tarih | Karar gelmezse (varsayılan) |
|---|---|---|---|
| S-1 | Yöntem A / **B** / C | **12-07 00:21 öncesi** | Bugünkü yöntem sürer (öneri: B) |
| S-2 | Paket B + etiket (entegrasyon 12-06 karar 1: a/b/c) | **12-07 00:21 öncesi** | (a) kabul edilir, 12-07 dondurma gecesi paket B ile koşar |
| S-3 | Prototip v0 dondurma (evet/hayır) + kütle kararı: Al bacak/kol (12-06 karar 2b) v1'e ertelenir mi | **12-07 00:21 öncesi** | Çelik ile dondurulur, Al v1'e kalır |
| S-4 | Ağ/paket izni (build123d, FreeCAD, Gmsh, CalculiX; açık kaynak, para yok) | **12-09** (senaryo 2'ye girmek için); 12-12'den sonra gelirse v1 | Senaryo 1 |
| S-5 | v0 sonrası, Sami'nin işleri (para/dış temas, ajanlar yapamaz): atölye teklifi, bileşen testleri (test 5, KL-2/KL-3), saha forklift ölçümü, 1:1 maket | v0 seti 12-13'te hazır olur; teklif isteği 12-14'ten itibaren | — |
| — | 1:1 karton/kontrplak maket (kurulum, eldiven, pim erişimi) | İstenirse 12-08'den itibaren: dikme ve X ölçüleri 12-07'de donar | — |

---

## 5. İlerleme ölçümü — `docs/gorevler.md` için önerilen yapı (Sami onaylarsa eklenir)

```
## İLERLEME — Prototip v0   (ağırlık: M 25 · R 40 · A 15 · D 20; 37 kalem eşit)
Toplam: %38,6 (2026-12-06) → hedef %100 (2026-12-13)
| İP | Kalem | Bugün | Hedef gece | Durum |
| İP-1 Dikme grubu | 10 | %53 | 12-07 dondur, 12-08 çiz, 12-09 denetim | açık |
| İP-2 Köşe başlığı | 3 | %31 | 12-09 çiz, 12-11 denetim | açık |
| İP-3 X grubu | 4 | %38 | 12-09 çiz, 12-11 denetim | açık |
| İP-4 Kol/bacak | 5 | %66 | 12-10 KL-01, 12-08 denetim | açık |
| İP-5 Pim ailesi | 6 | %33 | 12-11 çiz, 12-12 denetim | açık |
| İP-6 Pençe | 4 | %8 | 12-10 dondur, 12-11 çiz, 12-12 denetim | açık |
| İP-7 Montaj ve listeler | 5 | %18 | 12-12 çiz, 12-13 denetim | açık |
## BU GECE (gece kartı): hedef · ajanlar · bitti kriteri · okunacak 4 dosya · dokunulmayacaklar
```
- Yüzde gece sonunda Kerem kapısında güncellenir: adım ● olunca kalemin puanı eklenir.
- Geçersizleşen adım geri düşer (● → ◔). Böylece döngü % grafiğinde görünür olur.
- Ayrıca tek satırlık iki gösterge tutulur: "geçerli ÇİZİM / 37" ve "denetimli / 37". Bugün 7 / 37 ve 3 / 37.

---

## 6. Riskler ve planı bozan durumlar
| # | Durum | Olasılık (TAHMİN) | Ne olur (kural) |
|---|---|---|---|
| P-1 | 12-07 dondurmada R-17 kovan < 2,0 | orta | Önceden tanımlı yedek uygulanır: □72×3 (K-37). Aynı gece Emre modele işler; yeni karar gecesi açılmaz |
| P-2 | 12-07'de paket B CAD kaçıklıklarıyla S_b < 3,0 (H1750) | düşük–orta | H1750 v0'da "test 5 sonrası" etiketlenir; v0 en yüksek onaylı konum H1625 olur; geometri değişmez |
| P-3 | Dondurma sonrası analiz ya da denetim yeni RED bulur | orta | v0/v1 kuralı. Test güvenliği ya da imalat engeli ise yalnız o parça ve doğrudan komşuları revize edilir (+1 gece, takvim kayar). Değilse v1 listesine yazılır |
| P-4 | Pençe dondurması (12-10) RED: büküm ya da çekme | orta | Pençe v0'dan çıkarılmaz, çünkü kalkma güvenliği gerekir. 12-11 pençe tekrar dondurma gecesi olur, takvim +1 |
| P-5 | Kullanım sınırı yüzünden gece kaybı | orta (8 gecede 1) | Tampon 12-14…12-16. WIP = 1 olduğu için yarım iş kalmaz, aynı hedef ertesi gece sürer |
| P-6 | Sami S-2/S-3'ü 12-07'ye kadar vermez | — | Varsayılanlarla dondurulur (§4.4). Sonradan farklı karar gelirse v1 |
| P-7 | Ayşe denetim birikimi | düşük | Denetim her zaman bir gece geride kalır. 12-13 kapanış gecesi tamamen denetime ayrılmıştır |
| P-8 | Ağ izni v0'ın ortasında açılır | — | v0 araç değiştirmez (§4.3) |
| P-9 | Yeni gereksinim (yük durumu, H, malzeme) | düşük | Dondurma sonrası her gereksinim v1'e gider, Sami talimatıyla istisna yapılabilir |
