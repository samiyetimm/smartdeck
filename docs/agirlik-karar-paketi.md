# Ağırlık karar paketi — v0 dondurmadan önce (Sami S-3)

Sahip: Elif Demir (malzeme-metalurji), 2026-12-08 gecesi. Emniyet bölümü: Deniz Arslan (yapisal-analiz). Geometri/kütle ölçümü: Emre Kaya (mekanik-tasarim, paket B modeli).
**Durum: karar girdisi. Onaylı değildir** (Al seçeneklerinin çerçeve koşusu yapıldı — §4, Deniz 12-08; FEA ve Ayşe denetimi yok). Hesaplar fiziksel testin yerini tutmaz.

> **Kısa cevap.** Malzeme tek başına "tek kişi taşır" sınırına (≈ 25 kg, aşağıda) inemez. En hafif gerçekçi Al melezi ≈ 45 kg. 25 kg'ın altına **yalnız üniteyi taşıma modüllerine ayırmak** iner. Bu ayrım mevcut pimli mafsallardan yapılırsa emniyeti değiştirmez ve çelikte de çalışır. Bütün seçeneklerde (5 hariç) **dikme grubu çelik ve aynı kalır**: dikme grubunun resim seti ağırlık kararını beklemek zorunda değil.

## 1. "Tek kişi taşır" ölçütü

| Kaynak | Değer | Durum |
|---|---|---|
| HSE (UK) elle kaldırma risk filtresi ([sayfa](https://hse.gov.uk/MSD/manual-handling-risk-filters.htm), [INDG143](https://www.hse.gov.uk/pubns/indg143.htm)) | Bel hizası, gövdeye yakın: erkek **25 kg**, kadın **16 kg**; kollar uzanık ya da omuz üstü/diz altında daha düşük (10/7 kg'a kadar) | Şartlar sayfadan doğrulandı: iki el, iyi kavrama, dengeli duruş; sıklık en fazla 1 kaldırma/2 dk; bükülme yok; **taşıma en fazla ≈ 10 m**. Kg değerleri sayfada yalnız diyagramda → **bellekten, DOĞRULANMADI** |
| HSE ekip kaldırma (aynı rehber) | 2 kişi ≈ tek kişi değerlerinin toplamının 2/3'ü → erkek ≈ 33 kg | **bellekten, DOĞRULANMADI** |
| ISO 11228-1 / EN 1005-2 (makine) referans kütle | 25 kg (genel çalışan nüfus, ideal koşul) | **bellekten, metin okunmadı** |
| NIOSH kaldırma denklemi yük sabiti | 23 kg | **bellekten, metin okunmadı** |

Okuma: 25 kg **ideal koşul tavanıdır**. Katlı ünite 1117 mm boyunda ve 232 × 275 mm kesitte, gövdeden uzak tutulan bir yük. Pratik hedef olarak **en ağır elle taşınan parça ≤ 25 kg** (tercihen ≤ 16 kg: kadın ve uzanık kol durumu) öneriyorum (TAHMİN, şartname hedefi Kerem/Sami). Bugünkü 59,6 kg'lık ünite iki kişilik ekip filtresini de (≈ 33 kg) aşıyor.

## 2. Seçenek tablosu (ünite = yarım set; set = 2 ünite)

Taban: paket B modeli (Emre, `cad/cikti/V2/paketB/ozet_paketB.md`): A dış 7,17 · B dış 7,19 · iç boru 2 × 4,57 · başlık 1,85 + 1,86 · pim halkası 0,70 · pençe 2,44 · X kolu 2 × 7,13 · bacak 2 × 6,21 · yatay kol 2,54 = **59,56 kg**. Al kütleleri `analiz/malzeme_alternatif.py` (rev 1) kesitleri + çelik bağlantı payı × 1,15.

| # | Seçenek | Ünite kg | En ağır elle taşınan kg | Katlı L / en uzun mm | Emniyet (Deniz) | Kurulum adımı farkı | Maliyet €/set (TAHMİN) | Korozyon / galvanik / −25 °C | v0 takvim (gece, TAHMİN) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Çelik paket B | **59,6** | **59,6** (ünite bütün); sökülebilir en ağır parça X kolu 7,1 | 71,3 / 1117 | H1000–H1500 GEÇER (paketB_v0); H1625/1750 K-43 bekliyor | 0 | ≈ 240 (ref) | S350GD+Z275; GD sınıfında −25 °C çentik darbe garantisi yok (mevcut risk); kesik kenar pası | **0** (dondur) |
| 1 | Al 6082-T6 bacak □60/54/48×2,7/2,5/2,5 (Deniz: dış kademe β sınırı) + kol □40/35,6×1,7 | **51,7** (−7,9) | 51,7 | ≈ 71–72 / 1117 (Emre: değişmez) | **GEÇER H1000–H1500** (0 ile aynı zarf): min S_b 3,65 / 3,32 / 2,65 (H1000 Al kol basınçta / H1500–1750 çelik X); Al kol eğilme 2,29 (çelik 2,79); H1625/1750 RED (X, K-43) — §4 | 0 | ≈ 265 (+%10) + 2 ekstrüzyon kalıbı ≈ 2–6 k€ tek sefer | Al–Zn kaplı çelik pim: Zn feda olur, C2–C3'te kabul; C4–C5'te (tuzlu yol) POM/EPDM yalıtım pulu, **paslanmaz pim yasak**. Al teleskop: sert anodize + POM pabuç (galling). Al −25 °C'de gevrekleşmez | +2 (bacak çatalı 52 → ≥ 62, Deniz koşusu, model); dikme resimleri beklemez |
| 2 | Al X □68/59,6/51,2, pim yüzü 3,7 / yan 2,9, burçsuz (Deniz: pim yüzü ≥ 3,3) + bacak + kol | **≈ 46** (−13,8) | ≈ 46 | ≈ 76 / 1117 (Emre: katlı B y 275 → 293) | **Şartlı GEÇER H1000–H1625**: üyeler min S_b 3,65 / 3,61 / 3,20 (H1625, dikme); Al X α 6,98 / 4,48 / 3,48 → **X'in K-43 sorununu çözer**. Şartlar: X pim yüzü t ≥ 3,3 (2,9'da P3 1,78 < 2 RED; burçsuz 3,7 önerilir) ve X uç kaçıklığı değişmez (+9 mm → dikme 2,67 RED). H1750: dikme 2,96 RED (0 ile aynı, dikme sınırlayıcı gerekir) — §4 | 0 | ≈ 340 (+%40) + 3 kalıp ≈ 3–9 k€ | 1 ile aynı + her kademe deliğinde burç–Al teması (yalıtım). X uç kulağı: çelik uç parçası (dil t8 korunur) önerilir; Al yassılatma/kaynak yok (HAZ %50) | +3–4 (X uç parçası, K-43 X sınırlayıcı yeniden, A/B X varyantları); uç arayüzü korunursa dikme resimleri beklemez |
| 3 | Çelik, **4 taşıma modülü** (mevcut mafsallardan): A dikme grubu ≈ 15,2 · B ≈ 15,2 · X çifti 14,3 · bacak ×2 + kol 15,0 | 59,6 | **≈ 15,2** (A–B arasındaki tek bağ X makası; X sökülünce ek pimsiz ayrılır, Emre/arayüz B-1) | modül başına; en uzun 1117 değişmez (dikme) | **Değişmez** (mevcut mafsallardan; X uç deliği aşınması Δ 1,0 → dikme/X S −%0,1, etkisiz). **Şart:** X uç pimi takılmadan yükleme = portal, S ≤ 1,44 RED → tutsak pim + poka-yoke — §4 | **+6–7 pim/ünite** (X 4 uç SD-PM-10 + bacak alt burç 2 + kol park 1 TAHMİN), ≈ +60–70 s/ünite (Emre TAHMİN); modül-yön poka-yoke gerekir | ≈ 250 (+%5: tutamak, tutsak pim) | 0 ile aynı; sık sökülen pim/delikte Zn aşınması → ZM310 ya da pim burcu | +1 (tutsak pim, taşıma tutamağı, etiket) |
| 3' | Çelik, 3 modül (Emre önerisi): dış dikmeler + pençe + kovan 17,5 · X 14,3 · bacak+kol 15,0 (+ iç boru/başlık 12,9 ayrı) | 59,6 | 17,5 | ≈ 1010 / 962 / 742 | 3 ile aynı | +6 pim + iç boru çıkarma (SD-PM-01) | ≈ 250 | 3 ile aynı | +1 |
| 4a | **1 + 3**: Al bacak+kol, çelik dikme+X, 3 modül: A 15,2 · B 15,2 · X+bacak+kol ≈ 21,3 | **51,6** | **≈ 21,3** | ≈ 72 / 1117 | 1 ile aynı (GEÇER H1000–H1500) + 3 şartı (X uç pimi poka-yoke) | +6–7 pim/ünite (3 ile aynı pimler; yalnız torba birleşik) | ≈ 275 | 1 ile aynı | +2 |
| 4b | 2 + 3: Al X+bacak+kol, 3 modül: A 15,2 · B 15,2 · X+bacak+kol ≈ 15,4 | ≈ 45–46 | ≈ 15,4 | ≈ 76 / 1117 | 2 ile aynı (şartlı GEÇER H1000–H1625) + 3 şartı | +6–7 pim/ünite | ≈ 350 | 2 ile aynı | +3–4 |
| 5 | İnce dış dikme DD-L8 (teleskopsuz L80×80×8 + X çekme laması, Deniz 12-07) | ≈ 61 (TAHMİN, CAD yok) | dikme L ≈ 21 (2054 mm boy; orta ekle 2 × ≈ 11) | ≈ 150 / 2054 (orta ekle ≈ 1060) | **Kaba GEÇER (konsept)** S_b 3,70 / 3,95 / 3,74; şartlı: iki yüzde X lama zorunlu, forklift K1a payı %23, orta ek ve lama ucu tasarlanmadı | teleskop pimi yok; bilezik 2/ünite + 4 lama/set; lama takılmadan yükleme yok (sıra kilidi) | ≈ 245 (sıcak haddeli L + parça galvanizi EN ISO 1461) | 8 mm L Sendzimir olmaz → parça sıcak daldırma; dış yüz sürtünme (komşu palet, çatal) Zn aşındırır. −25 °C: **S355J2** (EN 10025-2) t 8 için yeterli (EN 1993-1-10, bellekten). Al L elenir: zarf 9–10 mm'de kanat sınıf 4 (Deniz S3 Al RED) | **+6–10** (yeni konsept, v0 sıfırlanır; "tüm elemanlar teleskopik" ilkesinden sapma = Sami kararı) |

Notlar: €/set yalnız ham malzeme + kaplama/işlem (çelik ≈ 2,0 €/kg ortalama, Al ≈ 5 €/kg, 12-05 tablosu), işçilik ve kalıp hariç: **TAHMİN, eleme amaçlı**. Kalıp ve numune bedeli Sami'ye öneridir (kural 3).

## 3. Okuma
1. **Kütle hedefi ile taşıma hedefi ayrı şeyler.** Al ünite toplamını %13–24 düşürür ama elle taşıma sınırına yaklaştırmaz (45 kg ≫ 25). Modül ayrımı toplamı değiştirmez, en ağır parçayı 59,6 → ≈ 15 kg'a indirir.
2. **Dikme grubu bütün seçeneklerde çelik ve aynı** (0–4). Al dikme yalnız □92 kaynaksız ile anlamlıydı (12-05, önerilmedi). Bu yüzden K-46 dondurmasının dikme kısmı ağırlık kararından bağımsız. Tek istisna seçenek 5 (dış dikme), o da ayrı bir konsept kararı.
3. **Al bacak + kol (1) en ucuz kazançtır:** −8 kg, katlı zarf değişmez, X ve dikme arayüzü değişmez. Riski forklift bölgesinde Al bacak alt kademesinin ezilmesi (f·t² %26 düşük, 12-05), bu yüzden darbe pabucu ve test gerekir.
4. **Al X (2) ek −6 kg getirir** ama paket B'nin en hassas elemanına (X: K-43 boşluk, A/B varyantı, pim ezilmesi) dokunur ve katlı hacmi +5 L büyütür.
5. **Dış dikme (5) hafifletmez** (≈ 61 kg, katlı hacim ×2). Bu seçenek yük zarfı (kenara kadar yük) kararıdır, ağırlık kararı değildir. Burada yalnız karşılaştırma için yer alıyor.

## 4. Emniyet (Deniz Arslan)
Kaynak: `analiz/agirlik_paketi.py` → `analiz/sonuclar/agirlik_paketi.md` (ayrıntı, json'lar). Yöntem §13, paket B zinciri (gerçek pim geometrisi, t_cor, tam LC, LC-K4 olası; **K-47 gerçek δ_max**, Al toleransı ±0,35 ile δ bacak 2,20 / X 2,28). Dikme her seçenekte çelik. Seçenek 0 bu scriptle yeniden koşuldu: paketB_v0 ile birebir. Al değerleri bellekten (DOĞRULANMADI).

| Seç. | H1000 / 750 | H1500 / 750 | H1750 / 250 | Belirleyici | Hüküm |
|---|---|---|---|---|---|
| 0 | 4,81 (dikme) | 3,32 (X) | **2,65 (X)**, dikme 2,97 | LC-K4 sürtme | GEÇER ≤ H1500 |
| 1 | 3,65 (Al kol basınç); kol eğilme 2,29 | 3,32 (X) | **2,65 (X)** | LC-K4; kol LC-K1b | GEÇER ≤ H1500 (0 ile aynı) |
| 2 | 3,65 (Al kol); X 6,98 | 3,61 (dikme); X 4,48 | **2,96 (dikme)**; X 3,48 | LC-K4 | üyeler GEÇER ≤ H1625 (3,20); pim yüzü ≥ 3,3 şartı |
| 2, X uç +9 mm | — | — | **2,67 (dikme)** | LC-K4 | RED → X ucu çelik parça, kaçıklık aynı |
| 3 modül | = 0 | = 0 | = 0 (aşınma duyarlılığı 2,644) | — | değişmez + poka-yoke şartı |
| 5 DD-L8 | 3,70 | 3,95 | 3,74 | LC-K1a forklift | Kaba GEÇER (konsept) |

Bulgular:
1. **Al bacak + kol (1):** etiket zarfı değişmez. λ_sis H1000 36 → 14 (≥ 3), kaza 2,38 → 1,82 (≥ 1), Al kol eğilme payı %15 (2,29). Kademe pimi Hertz (P10) çelik E ile 0,91–1,08; çelik pim – Al duvar E* (105 GPa) ile × 1,41 → 1,28–1,52 GEÇER.
2. **Al X (2) X'in boşluk sorununu (K-43) sınırlayıcısız çözer** (X □68 Al E·I > □50/44/38 çelik): H1625 750 kg üyelerde GEÇER (dikme 3,20, X 3,94). Kalan belirleyici dikme: H1750 2,96 (çelikle aynı) → dikme sınırlayıcı (δ ≤ 2,1) her seçenekte gerekir. **X kademe pimi:** pim yüzü 2,9'da ULS ezilme P3 1,78 < 2,0 **RED** → pim yüzü ≥ 3,3 (burçsuz 3,7 önerilir: P3 2,28). Ø16 çelik burç da çözer ama p1 28 → ≥ 36 (delik zinciri değişir). **Al X ucu büyütülemez:** çatal +9 mm (e_y +9) → dikme H1750 2,67; X ucuna bugünkü arayüzlü çelik uç parçası.
3. **Al borularda kaynak yok:** HAZ mukavemeti yeter (S_HAZ X 5,05, bacak 6,00, kol 4,87) ama dış kademeler β 21,4–22,0 → kaynaklıda sınıf 4. Bacak dış kademe t 2,5 sınıf 3 sınırında (pay 0) → **t 2,7 önerisi** (Elif).
4. **Modül (3):** ayrım mevcut pimlerden → çerçeve aynı. Sık sökülen X uç deliği Δ 0,5 → 1,0 mm aşınsa tepe kayması 5 mm (φ0·H'nin %66'sı) ama S değişmez (2,645 → 2,644; belirleyici LC-K4 kuvveti). Asıl risk: **X pimsiz yükleme = portal, S ≤ 1,44** → tutsak pim + "X takılı değilse pençe/üst palet kilitlenmez" poka-yoke zorunlu; aşınma sınırı Ø11,0 (muayene, TAHMİN).
5. **FEA yapılmadı** (bu gece): Al X kademe pim bölgesi ve çelik uç parçası–Al boru cıvatalı birleşimi → İP-9 listesine (TAHMİN el hesabı). Test önerisi: Al X basınç (maks boşluk, ≈ 31,5 kN), Al pim yüzü servis ezilmesi, modül pimi 500 çevrim aşınma.

**Emniyet sıralaması:** 2 (4b) > 0 = 1 = 3 (4a). Hafiflik ile emniyet burada çatışmıyor: Al X hem −6 kg hem H1625'i açıyor; bedeli kompaktlık (+5 L), X pim yüzü/uç parçası tasarımı ve maliyet.

## 5. Açık / doğrulanacak
- A–B ayrılabilirliği Emre tarafından teyit edildi (B-1: ray yok, tek bağ X). Modül taşımada iç boru dikmede kalır (pim halkası takılı, taşıma kilidi gerekir: TAHMİN).
- Al değerleri (EN 1999-1-1 fo, HAZ, Tablo 6.2) ve el kaldırma kg değerleri bellekten: Ayşe standart metninden doğrulamalı.
- Test (öneri): Al bacak çatal ezilme; Al–çelik pim yatağı; POM pabuçlu teleskop −25 °C ıslak kayma; modül pimlerinde 500 söküm çevrimi aşınması (TAHMİN çevrim sayısı).

## 6. Sami'ye karar önerisi (karar Sami'nin)
**Soru: "tek kişi taşır" nasıl sağlansın?**
- **(a) Çelik + modül (0 + 3).** 59,6 kg toplam, en ağır parça ≈ 15 kg. Artı: emniyet değişmez, v0 hemen dondurulur (+1 gece tutamak/pim), maliyet ≈ +%5. Eksi: toplam ağır (set 119 kg; dorsede 33 set taşınıyorsa ≈ 3,9 t); kurulum +6–7 pim/ünite (≈ +1 dk/ünite).
- **(b) Al bacak + kol + modül (4a). Önerim bu.** 51,6 kg, en ağır parça ≈ 21 kg (ya da 4 modülle ≈ 15). Artı: −8 kg/ünite (set −16 kg), Deniz koşusu GEÇER (H1000–H1500, 0 ile aynı zarf), katlı zarf ve dikme/X arayüzü aynı, dikme resim seti beklemez. Eksi: 2 Al ekstrüzyon kalıbı (Sami onayı ile fiyat sorulur), Al–çelik yalıtım detayı, bacak darbe testi; H1625/1750 için K-43 sınırlayıcı yine gerekir.
- **(c) Al X + bacak + kol + modül (4b).** ≈ 45–46 kg, en ağır parça ≈ 15,4 kg. Artı: en hafif; **Al X (□68, E·I büyük) X'in K-43 sorununu çözer → H1625 750 kg sınırlayıcısız GEÇER (Deniz, dikme 3,20)**; H1750 dikme 2,96 RED kalır (dikme sınırlayıcısı ya da H1500/1625 sınırı). Eksi: X yeniden çizilir (A/B varyantı, kaynaksız Al, çelik uç parçası kaçıklık aynı), katlı +5 L, 3 kalıp, +3–4 gece, maliyet ≈ +%45. **Etiket 1,625 m'ye çıkarmak önemliyse (c) öne geçer.**

Kaynaklar: `docs/malzeme-alternatifleri.md` rev 1, `analiz/sonuclar/malzeme_alternatif.csv`, `cad/cikti/V2/paketB/ozet_paketB.md`, `analiz/sonuclar/dis_dikme_fizibilite.md`, `analiz/sonuclar/paketB_v0.md`, ofis görüşmeleri 2026-12-08 (Emre: grup kütleleri, modüller, katlı zarf; Deniz: modül kuralı, DD-L8 ifadesi). HSE sayfaları yukarıda bağlantılı. Standart metinleri (EN 1999-1-1, ISO 11228-1, EN 1005-2, EN 1993-1-10, EN 10025-2) bu ortamda okunmadı.
