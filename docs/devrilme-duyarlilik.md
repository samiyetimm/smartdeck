# Devrilme, kayma, ayak/pençe kuvvetleri ve φ = 2,75 duyarlılığı (V2, V3, V4)

Tarih: 2026-11-29 (3. vardiya, analiz-optimizasyon). Durum: **analiz sonucu**. Kalite denetiminden geçmedi.
Tüm sayılar script çıktısıdır:
- `python3 analiz/devrilme.py` → `analiz/sonuclar/devrilme.csv`, `devrilme_ayak_kuvvetleri.csv`
- `python3 analiz/duyarlilik.py` → `analiz/sonuclar/devrilme_phi275.csv` (≈ 2,5 dk)
- `python3 analiz/pim_burcu.py` → `analiz/sonuclar/pim_burcu_V4.csv` (Ek)

Bu scriptler çerçeveyi kendileri yeniden çözer. Paylaşılan `<V>_H<H>.csv` dosyalarını okumazlar, çünkü bu dosyalar başka işler tarafından yeniden yazılabiliyor (bu vardiyada V2/V3_H1750.csv başka bir süreç tarafından değiştirildi).

## Kabuller (TAHMİN)
- Alt palet 25 kg, ağırlık merkezi (AG) 72 mm. Alt palet yükü iki senaryo: 0 kg (en kötü) ve 500 kg (AG: alt palet tahtası + H/2).
- SmartDeck 2 ünite: `ozet_<V>.json` → BOM kg. AG: alt palet tahtası + H/2.
- Üst yük 750 kg (palet dahil). AG, üst palet tahtasının 500 mm üstünde: zeminden 144 + H + 144 + 500.
- Eksantriklik e_y = 133 mm, e_x = 200 mm. Üst yükün payı kadar toplam AG'yi kaydırır.
- Devrilme oranı = (b/2 − e)/(c·h_G), c_z = 1 (EN 12195-1 mantığı). Oran ≥ 1 ise istif kendi başına devrilmez.
- μ (ahşap–galvanizli çelik) = 0,20 (TAHMİN).

## 1. Tüm istif zeminde (bağlama yok): V4

Oran ≥ 1 olan **hiçbir hücre yok**. V2 ve V3 aynı sonucu veriyor: üç varyantta oran aralığı 0,22–0,76 (0,5 g dahil tüm durumlar).

**Yanal (y, b = 800), alt palet yükü 0 kg**

| H (mm) | h_G (mm) | b/2h | 0,5 g | 0,6 g | 0,8 g | 2° eğim | Üstten bastırma gereken Fv (kN): 0,5 / 0,6 / 0,8 g |
|---|---|---|---|---|---|---|---|
| 1000 | 1674 | 0,166 | 0,33 | 0,28 | 0,21 | 4,8 | 16,1 / 21,0 / 30,6 |
| 1125 | 1791 | 0,155 | 0,31 | 0,26 | 0,19 | 4,4 | 17,8 / 23,0 / 33,4 |
| 1250 | 1909 | 0,146 | 0,29 | 0,24 | 0,18 | 4,2 | 19,5 / 25,1 / 36,1 |
| 1375 | 2027 | 0,137 | 0,27 | 0,23 | 0,17 | 3,9 | 21,2 / 27,1 / 38,8 |
| 1500 | 2145 | 0,130 | 0,26 | 0,22 | 0,16 | 3,7 | 22,9 / 29,1 / 41,5 |
| 1625 | 2263 | 0,123 | 0,25 | 0,20 | 0,15 | 3,5 | 24,6 / 31,2 / 44,3 |
| 1750 | 2380 | 0,117 | 0,23 | 0,19 | 0,15 | 3,3 | 26,3 / 33,2 / 47,0 |

**Boyuna (x, b = 1200), alt palet yükü 0 kg**

| H (mm) | b/2h | 0,5 g | 0,6 g | 0,8 g | 2° eğim | Fv (kN): 0,5 / 0,6 / 0,8 g |
|---|---|---|---|---|---|---|
| 1000 | 0,249 | 0,50 | 0,42 | 0,31 | 7,1 | 8,1 / 11,3 / 17,8 |
| 1375 | 0,206 | 0,41 | 0,34 | 0,26 | 5,9 | 11,5 / 15,4 / 23,2 |
| 1750 | 0,175 | 0,35 | 0,29 | 0,22 | 5,0 | 14,9 / 19,5 / 28,7 |

**Alt palet yükü 500 kg ile** (yanal / boyuna, 0,5 g): H1000 → 0,51 / 0,76, H1750 → 0,35 / 0,52. Hâlâ < 1.

### Bulgular
1. **SmartDeck istifi taşımada kendi başına hiçbir H kademesinde ve hiçbir ivmede (0,5 / 0,6 / 0,8 g) devrilmeye karşı güvenli değil.** Yanal kritik ivme yalnız 0,12–0,17 g (b/2h). Bu değer forkliftle istifi bir bütün olarak taşırken frenlemede de aşılabilir.
2. 2° zemin eğimi tek başına sorun değil (oran 3,1–7,1).
3. Üstten bastırmalı (top-over) bağlamayla devrilmeyi önlemek için gereken düşey kuvvet 16–47 kN (yanal). Bu kuvvet üst paletten SmartDeck'e iner ve LC2'deki φ = 2 düşey yükten (14,7 kN) **büyüktür**. Mevcut LC listesinde böyle bir durum **yok**.
4. Sonuç: taşımada istif **form kilitli** (araç duvarı ya da komşu yüke dayalı) ya da **doğrudan bağlamayla** (çapraz/döngü bağlama, alt palete değil araca) sabitlenmeli. Kullanım kılavuzuna ve etikete "istif bir bütün olarak forkliftle taşınmaz" uyarısı yazılmalı. **[SAMİ KARARI]:** kullanım senaryosu (yalnız depoda istif mi, taşımada da mı?). Taşıma da kapsamdaysa yeni LC önerilir: "LC8 bağlama ön gerilmesi". Fv değeri bağlama yöntemine göre baş mühendis tarafından tanımlanmalı.

## 2. SmartDeck + üst palet, alt palet üstünde, ayak ankrajı (AK1) YOK: V4

Taban, ayak eksenleri arası mesafedir (755 × 1155 mm).

| H (mm) | h_G (mm) | Yanal b/2h | Yanal 0,5 / 0,6 / 0,8 g | Boyuna b/2h | Boyuna 0,5 / 0,6 / 0,8 g |
|---|---|---|---|---|---|
| 1000 | 1580 | 0,159 | 0,32 / 0,27 / 0,20 | 0,246 | 0,49 / 0,41 / 0,31 |
| 1375 | 1945 | 0,130 | 0,26 / 0,22 / 0,16 | 0,200 | 0,40 / 0,33 / 0,25 |
| 1750 | 2309 | 0,109 | 0,22 / 0,18 / 0,14 | 0,168 | 0,34 / 0,28 / 0,21 |

- **Devrilme:** ankrajsız SmartDeck tüm kademelerde devrilir (oran 0,14–0,49).
- **Kayma:** μ = 0,20 < 0,5 g. Ankrajsız SmartDeck tüm ivmelerde alt palet üstünde **kayar**.
- **AK1 pençesi (alt palete ankraj) zorunludur.** Bu sonuç şartname §6A'yı doğruluyor.
- Sağlama: rijit cisim yaklaşımıyla ayak çekmesi (yanal 0,8 g, ankrajlı) H1750'de −8,14 kN çıkıyor. Çerçeve modeli −8,55 kN veriyor, fark %5. Çerçeve, eksantrik yükü 6 noktaya dağıttığı ve SmartDeck öz ağırlığını rijit hesap ihmal ettiği için biraz daha büyük.

## 3. Ayak / pençe kuvvetleri (çerçeve modeli, tasarım LC'leri, LC2s hariç)

Ayak başına değerler (kN). Kalkma çekmedir; AK1 tasarım çekmesi = SF 2 × kalkma.

| Varyant | H | Kalkma Rz,min | Basınç Rz,max | Yatay maks. | Yatay kuvvette belirleyici LC | AK1 tasarım çekmesi (SF 2) |
|---|---|---|---|---|---|---|
| V2 | 1000 | −5,63 | 9,76 | 1,95 | LC6H x | 11,3 |
| V2 | 1750 | −8,55 | 12,68 | 1,90 | LC7a forklift y | 17,1 |
| V3 | 1000 | −5,63 | 9,76 | 1,95 | LC6H x | 11,3 |
| V3 | 1750 | −8,55 | 12,68 | 1,95 | LC7a forklift y | 17,1 |
| V4 | 1000 | −5,63 | 9,76 | **3,16** | LC6H y | 11,3 |
| V4 | 1750 | −8,55 | 12,68 | **3,06** | LC6H y | 17,1 |

Tüm kademeler `devrilme_ayak_kuvvetleri.csv` içinde. Kalkma, H ile doğrusal artıyor: 1000 → 1750 için −5,63 → −8,55 kN. Bu değer kesitlerden bağımsız; her üç varyantta aynı.

- **V4'te ayak yatay kuvveti %62 daha büyük** (3,16 kN, V2'de 1,95). Halat yalnız çekme taşıyor: yanal kuvvet tek diyagonalden tek ayağa iniyor, ön gerilme de ayaklara dağılıyor. AK1 pençesi ve palet tahtası vida/tırnak bağlantısı V4 için 2 × 3,16 = **6,3 kN** yatay + 17,1 kN çekme için boyutlandırılmalı.
- Palet tahtası (ahşap) tarafının taşıma gücü hesaplanmadı. Pençe tırnaklarının tahta altını kavraması ve tahta çivilerinin çekme kapasitesi **prototip testinde** ölçülmeli. EPAL tahtası ve çivileri 17 kN'u lokal olarak taşıyamayabilir (TAHMİN, doğrulanmadı).

## 4. φ = 2,75 duyarlılığı (yaprak yaylı araç)

Her iki liste de yeniden çözüldü. φ yalnız LC2 ve LC6D'yi (eksantrik + φ g) değiştiriyor. LC6H (1 g düşey + 0,8 g yatay) etkilenmiyor.

| Varyant | H | LC2 SF akma: φ 2,0 → 2,75 | LC6D SF akma: φ 2,0 → 2,75 | LC6D SF burkulma: φ 2,0 → 2,75 | LC6D SF kademe pimi (φ 2,75) | Tüm LC min SF akma: φ 2,0 / 2,75 | Min SF burkulma: φ 2,0 / 2,75 | İzinli yük (kg): φ 2,0 / 2,75 |
|---|---|---|---|---|---|---|---|---|
| V2 | 1750 | 8,60 → 6,22 | 5,23 → 3,76 | 11,26 → 8,19 | 3,19 | 2,23 / 2,23 | 3,37 / 3,37 | 837 / 837 |
| V2 | 1000 | 6,96 → 5,06 | 4,51 → 3,28 | 33,46 → 24,34 | 3,19 | 2,80 / 2,80 | 15,61 / 15,61 | 1049 / 1049 |
| V3 | 1750 | 7,90 → 5,67 | 4,68 → 3,30 | 9,26 → 6,74 | 3,19 | 2,07 / 2,07 | 3,89 / 3,89 | 777 / 777 |
| V3 | 1000 | 6,72 → 4,88 | 4,32 → 3,13 | 32,86 → 23,90 | 3,19 | 2,71 / 2,71 | 17,24 / 17,24 | 1017 / 1017 |
| V4 | 1750 | 6,43 → 5,03 | 4,36 → 3,30 | 10,23 → 7,66 | 2,99 | 2,14 / 2,14 | 4,01 / 4,01 | 802 / 802 |
| V4 | 1000 | 5,28 → 4,12 | 3,76 → 2,87 | 34,98 → 25,51 | 3,03 | 2,49 / 2,49 | 20,08 / 20,08 | 932 / 932 |

### Bulgular
1. φ = 2,75'te düşey dinamik durumların SF'si yaklaşık %27 düşüyor (2,0/2,75 = 0,73). Yine de en kötü LC6D değeri SF akma 2,87 (V4, H1000), SF burkulma 6,74 (V3, H1750), SF kademe pimi 2,99. **Hepsi ≥ 2 / ≥ 3.**
2. Belirleyici durum değişmiyor. Her varyantta min SF, LC6H'den (yanal 0,8 g + eksantrik) geliyor. **φ = 2,75 tasarımı ve etiket yüklerini değiştirmiyor.** V2, V3 ve V4 φ = 2,75'te de uygun.
3. Kütleyi yatay ivme varsayımı (0,8 g iki yönde) belirliyor, φ belirlemiyor. 12 kg tartışmasında kaldıraç φ değil, C_Y_TASARIM (yön sabitleme).
4. Sınır: düşey dinamik ile yatay ivme aynı anda alınmadı (sartname §5.4). Kalite denetçi bu kombinasyonun gerekip gerekmediğine bakmalı.

## Ek: dikme kademe pimi, burç ile Ø14 → Ø10 denemesi (V4)
`analiz/pim_burcu.py`. Dikme kuvvetleri: basınç 12,68 kN, çekme (kalkma) 8,55 kN.

| Pim | İç boru t | Dış boruda burç (3 mm) | SF pim (min) | Ligament a (mm) | Gereken a, çekme, SF 2 | Ünite kütle farkı (kg) | Sonuç |
|---|---|---|---|---|---|---|---|
| Ø14 (mevcut) | 2,0 | yok | 2,32 | 10,5 | 15,8 | 0 | **ligament yetersiz** |
| Ø12 | 2,0 | var | 1,99 | 12,5 | 14,4 | +0,53 | RED |
| Ø12 | 2,5 | var | 2,48 | 12,5 | 13,2 | +1,44 | RED (ligament) |
| Ø10 | 2,0 | var | 1,66 | 14,5 | 13,1 | +0,84 | RED (iç boru ezilmesi) |
| Ø10 | 2,5 | var | 2,07 | 14,5 | 11,9 | **+1,79** | uygun, ama ağır |

- Burç yalnız dış borunun ezilmesini artırıyor. İç boru boydan boya perfore olduğu için onun ezilmesi değişmiyor. Ø10 ancak iç boru t = 2,5 ile geçiyor ve bu **+1,79 kg/ünite** getiriyor. **Ø14 → Ø10 kütle kazandırmıyor, önerilmez.**
- **Yeni bulgu (V2, V3 ve V4'ün hepsini etkiliyor):** Ø14,5 delik ve 25 mm adımda iki delik arası ligament 10,5 mm. Ayak kalkmasında (8,55 kN, SF 2) EN 1993-1-8 Tablo 3.9 A tipi koşul 15,8 mm istiyor. **Mevcut dikme pim detayı bu koşulu sağlamıyor.** 1,5·fy·d·t ezilme formülü bu geometride geçersiz, yani SF_pim_kademe = 2,32 iyimser.
  - Düzeltme: dikmede yalnız renk kodlu kademe delikleri (adım 125 mm, 2 yüz). Ligament 110,5 mm olur, model nominaline göre +0,67 kg/ünite. Yanlış deliğe takma da imkânsızlaşır (poka-yoke). Ara çözüm: adım 62,5 mm (H adımı 125'i bölmeli; 50 mm adım 125 mm kademeleri veremez).
  - Kütle modeli (`geometri.perf_orani`) delik kütlesini nominal Ø10,5 ile alıyor. Ø14 pimli dikmede gerçek delik Ø14,5 olduğundan dikme kütlesi ünite başına 0,75 kg fazla sayılıyor (muhafazakâr). Yukarıdaki +0,67 kg bu fazlanın içinde kalıyor.

## Prototip test önerisi (bu belge kapsamı)
1. AK1 pençesi + EPAL tahtası çekme testi: ≥ 17,1 kN ayak başına (V4: + 6,3 kN yatay eşzamanlı), 3 farklı palet (yeni, kullanılmış, onarılmış).
2. Dikme kademe pimi çekme testi: Ø14, 25 mm adım ve 125 mm adım numuneleri. Ligament yırtılma yükü ölçülsün, hedef ≥ 17,1 kN.
3. Eğik düzlem / tilt-table testi (EN 12195-1 Ek): tam istif, H1750, bağlamasız devrilme açısı. Tahmin: tan⁻¹(0,117) ≈ 6,7°. Ardından form kilitli + bağlamalı konfigürasyon 0,8 g eşdeğer açıda.
4. Sarsma / yol testi (yaprak yaylı araç): φ = 2,75 varsayımının ölçülmesi için üst palet altında ivmeölçer.
