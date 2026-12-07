# Ağırlık karar paketi — v0 dondurmadan önce (Sami S-3)

Sahip: Elif Demir (malzeme-metalurji), 2026-12-08 gecesi. Emniyet bölümü: Deniz Arslan (yapisal-analiz). Geometri/kütle ölçümü: Emre Kaya (mekanik-tasarim, paket B modeli).
**Durum: karar girdisi. Onaylı değildir** (Al seçeneklerinin çerçeve koşusu sürüyor, Ayşe denetimi yok). Hesaplar fiziksel testin yerini tutmaz.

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
| 1 | Al 6082-T6 bacak □60/54/48×2,5 + kol □40/35,6×1,7 | **51,6** (−8,0) | 51,6 | ≈ 71–72 / 1117 (Emre: değişmez) | **koşu sürüyor** (§4) | 0 | ≈ 265 (+%10) + 2 ekstrüzyon kalıbı ≈ 2–6 k€ tek sefer | Al–Zn kaplı çelik pim: Zn feda olur, C2–C3'te kabul; C4–C5'te (tuzlu yol) POM/EPDM yalıtım pulu, **paslanmaz pim yasak**. Al teleskop: sert anodize + POM pabuç (galling). Al −25 °C'de gevrekleşmez | +2 (bacak çatalı 52 → ≥ 62, Deniz koşusu, model); dikme resimleri beklemez |
| 2 | Al X □68/61,2/54,4×2,9 (Ø16 çelik burç) + bacak + kol | **≈ 45–46** (−14) | ≈ 46 | ≈ 76 / 1117 (Emre: katlı B y 275 → 293) | **koşu sürüyor** (§4); X boyutu rev B referansına göre, paket B'de yeniden doğrulanmalı | 0 | ≈ 340 (+%40) + 3 kalıp ≈ 3–9 k€ | 1 ile aynı + her kademe deliğinde burç–Al teması (yalıtım). X uç kulağı: çelik uç parçası (dil t8 korunur) önerilir; Al yassılatma/kaynak yok (HAZ %50) | +3–4 (X uç parçası, K-43 X sınırlayıcı yeniden, A/B X varyantları); uç arayüzü korunursa dikme resimleri beklemez |
| 3 | Çelik, **4 taşıma modülü** (mevcut mafsallardan): A dikme grubu ≈ 15,2 · B ≈ 15,2 · X çifti 14,3 · bacak ×2 + kol 15,0 | 59,6 | **≈ 15,2** (A–B arasındaki tek bağ X makası; X sökülünce ek pimsiz ayrılır, Emre/arayüz B-1) | modül başına; en uzun 1117 değişmez (dikme) | **Mevcut mafsallardan ayrılırsa değişmez; yeni ara ek olursa → Deniz §4** | **+6–7 pim/ünite** (X 4 uç SD-PM-10 + bacak alt burç 2 + kol park 1 TAHMİN), ≈ +60–70 s/ünite (Emre TAHMİN); modül-yön poka-yoke gerekir | ≈ 250 (+%5: tutamak, tutsak pim) | 0 ile aynı; sık sökülen pim/delikte Zn aşınması → ZM310 ya da pim burcu | +1 (tutsak pim, taşıma tutamağı, etiket) |
| 3' | Çelik, 3 modül (Emre önerisi): dış dikmeler + pençe + kovan 17,5 · X 14,3 · bacak+kol 15,0 (+ iç boru/başlık 12,9 ayrı) | 59,6 | 17,5 | ≈ 1010 / 962 / 742 | 3 ile aynı | +6 pim + iç boru çıkarma (SD-PM-01) | ≈ 250 | 3 ile aynı | +1 |
| 4a | **1 + 3**: Al bacak+kol, çelik dikme+X, 3 modül: A 15,2 · B 15,2 · X+bacak+kol ≈ 21,3 | **51,6** | **≈ 21,3** | ≈ 72 / 1117 | 1'in koşusu + 3 kuralı | +6–7 pim/ünite (3 ile aynı pimler; yalnız torba birleşik) | ≈ 275 | 1 ile aynı | +2 |
| 4b | 2 + 3: Al X+bacak+kol, 3 modül: A 15,2 · B 15,2 · X+bacak+kol ≈ 15,4 | ≈ 45–46 | ≈ 15,4 | ≈ 76 / 1117 | 2'nin koşusu + 3 kuralı | +6–7 pim/ünite | ≈ 350 | 2 ile aynı | +3–4 |
| 5 | İnce dış dikme DD-L8 (teleskopsuz L80×80×8 + X çekme laması, Deniz 12-07) | ≈ 61 (TAHMİN, CAD yok) | dikme L ≈ 21 (2054 mm boy; orta ekle 2 × ≈ 11) | ≈ 150 / 2054 (orta ekle ≈ 1060) | **Kaba GEÇER (konsept)** S_b 3,70 / 3,95 / 3,74; şartlı: iki yüzde X lama zorunlu, forklift K1a payı %23, orta ek ve lama ucu tasarlanmadı | teleskop pimi yok; bilezik 2/ünite + 4 lama/set; lama takılmadan yükleme yok (sıra kilidi) | ≈ 245 (sıcak haddeli L + parça galvanizi EN ISO 1461) | 8 mm L Sendzimir olmaz → parça sıcak daldırma; dış yüz sürtünme (komşu palet, çatal) Zn aşındırır. −25 °C: **S355J2** (EN 10025-2) t 8 için yeterli (EN 1993-1-10, bellekten). Al L elenir: zarf 9–10 mm'de kanat sınıf 4 (Deniz S3 Al RED) | **+6–10** (yeni konsept, v0 sıfırlanır; "tüm elemanlar teleskopik" ilkesinden sapma = Sami kararı) |

Notlar: €/set yalnız ham malzeme + kaplama/işlem (çelik ≈ 2,0 €/kg ortalama, Al ≈ 5 €/kg, 12-05 tablosu), işçilik ve kalıp hariç: **TAHMİN, eleme amaçlı**. Kalıp ve numune bedeli Sami'ye öneridir (kural 3).

## 3. Okuma
1. **Kütle hedefi ile taşıma hedefi ayrı şeyler.** Al ünite toplamını %13–24 düşürür ama elle taşıma sınırına yaklaştırmaz (45 kg ≫ 25). Modül ayrımı toplamı değiştirmez, en ağır parçayı 59,6 → ≈ 15 kg'a indirir.
2. **Dikme grubu bütün seçeneklerde çelik ve aynı** (0–4). Al dikme yalnız □92 kaynaksız ile anlamlıydı (12-05, önerilmedi). Bu yüzden K-46 dondurmasının dikme kısmı ağırlık kararından bağımsız. Tek istisna seçenek 5 (dış dikme), o da ayrı bir konsept kararı.
3. **Al bacak + kol (1) en ucuz kazançtır:** −8 kg, katlı zarf değişmez, X ve dikme arayüzü değişmez. Riski forklift bölgesinde Al bacak alt kademesinin ezilmesi (f·t² %26 düşük, 12-05), bu yüzden darbe pabucu ve test gerekir.
4. **Al X (2) ek −6 kg getirir** ama paket B'nin en hassas elemanına (X: K-43 boşluk, A/B varyantı, pim ezilmesi) dokunur ve katlı hacmi +5 L büyütür.
5. **Dış dikme (5) hafifletmez** (≈ 61 kg, katlı hacim ×2). Bu seçenek yük zarfı (kenara kadar yük) kararıdır, ağırlık kararı değildir. Burada yalnız karşılaştırma için yer alıyor.

## 4. Emniyet (Deniz Arslan)
Deniz bu bölümü ve tablodaki seçenek 1/2/4a/4b emniyet hücrelerini doğrudan günceller (Elif ile anlaşma, 2026-12-08).
_Deniz dolduracak: Al bacak + kol ve Al X + bacak + kol için paket B çerçevesi, K-47 gerçek δ, H1000/H1500/H1750; min S / S_b, belirleyici üye ve LC. Modül ayrımı için yeni ara ek varsa hesap._

## 5. Açık / doğrulanacak
- A–B ayrılabilirliği Emre tarafından teyit edildi (B-1: ray yok, tek bağ X). Modül taşımada iç boru dikmede kalır (pim halkası takılı, taşıma kilidi gerekir: TAHMİN).
- Al değerleri (EN 1999-1-1 fo, HAZ, Tablo 6.2) ve el kaldırma kg değerleri bellekten: Ayşe standart metninden doğrulamalı.
- Test (öneri): Al bacak çatal ezilme; Al–çelik pim yatağı; POM pabuçlu teleskop −25 °C ıslak kayma; modül pimlerinde 500 söküm çevrimi aşınması (TAHMİN çevrim sayısı).

## 6. Sami'ye karar önerisi (karar Sami'nin)
**Soru: "tek kişi taşır" nasıl sağlansın?**
- **(a) Çelik + modül (0 + 3).** 59,6 kg toplam, en ağır parça ≈ 15 kg. Artı: emniyet değişmez, v0 hemen dondurulur (+1 gece tutamak/pim), maliyet ≈ +%5. Eksi: toplam ağır (set 119 kg; dorsede 33 set taşınıyorsa ≈ 3,9 t); kurulum +6–7 pim/ünite (≈ +1 dk/ünite).
- **(b) Al bacak + kol + modül (4a). Önerim bu.** 51,6 kg, en ağır parça ≈ 21 kg (ya da 4 modülle ≈ 15). Artı: −8 kg/ünite (set −16 kg), katlı zarf ve dikme/X arayüzü aynı, dikme resim seti bu gece başlayabilir. Eksi: 2 Al ekstrüzyon kalıbı (Sami onayı ile fiyat sorulur), Al–çelik yalıtım detayı, bacak darbe testi, Deniz koşusu GEÇER çıkmalı (+2 gece).
- **(c) Al X + bacak + kol + modül (4b).** ≈ 45–46 kg, en ağır parça ≈ 15,4 kg. Artı: en hafif. Eksi: X yeniden açılır (K-43 sınırlayıcı, A/B varyantı), katlı +5 L, 3 kalıp, +3–4 gece, maliyet ≈ +%45.

Kaynaklar: `docs/malzeme-alternatifleri.md` rev 1, `analiz/sonuclar/malzeme_alternatif.csv`, `cad/cikti/V2/paketB/ozet_paketB.md`, `analiz/sonuclar/dis_dikme_fizibilite.md`, `analiz/sonuclar/paketB_v0.md`, ofis görüşmeleri 2026-12-08 (Emre: grup kütleleri, modüller, katlı zarf; Deniz: modül kuralı, DD-L8 ifadesi). HSE sayfaları yukarıda bağlantılı. Standart metinleri (EN 1999-1-1, ISO 11228-1, EN 1005-2, EN 1993-1-10, EN 10025-2) bu ortamda okunmadı.
