# V4: halat boyunun yükseklik kademesine göre ayarı

Tarih: 2026-11-29 (3. vardiya, analiz-optimizasyon). Durum: **öneri**. Kalite denetiminden geçmedi, karar Sami'nin.
Hesap: `python3 analiz/halat_ayar.py` → `analiz/sonuclar/halat_ayar_V4.csv`, `halat_secenek_V4.csv`, `halat_kayan_baglanti_V4.csv`.
Halat değerleri (Ø8 6x36, MBL ≈ 45 kN, WLL = MBL/5, A = 26 mm², E_oran = 0,5, 0,26 kg/m, T0 = 1000 N) **TAHMİN**. Tedarikçi sertifikasıyla doğrulanacak.

## 1. Problem (hesap)
Kısa uçtaki halat X, A dikmesinin altını (z = 100) karşı B dikmesinin tepesine (H − 60) bağlıyor. Pim-pim boyu H ile değişiyor:

| H (mm) | 1000 | 1125 | 1250 | 1375 | 1500 | 1625 | 1750 |
|---|---|---|---|---|---|---|---|
| Renk | beyaz | sarı | turuncu | kırmızı | mavi | yeşil | siyah |
| Halat pim-pim (mm) | 1129 | 1225 | 1326 | 1431 | 1538 | 1648 | 1760 |
| Önceki kademeden fark (mm) | – | 96 | 101 | 105 | 108 | 110 | 112 |

- Toplam ayar aralığı **631 mm**. Standart M10–M12 gergi tokasının stroku yaklaşık 100–150 mm (TAHMİN), yani **yalnız gergi tokası yetmez**.
- T0 = 1000 N ön gerilmenin elastik uzaması yalnız 0,4–0,6 mm. Yeni halatın yapısal uzaması ise 2,8–8,8 mm (%0,25–0,5, TAHMİN). Fabrikada **ön germe (pre-stretch)** yapılmazsa ön gerilme ilk taşımalarda kaybolur.
- Tasarım halat kuvveti (LC2s hariç) H1750'de 7,56 kN, H1000'de 5,25 kN. Uç ve stop bağlantılarının en az 2 × 7,56 = **15,1 kN** tutması gerekir (F/MBL = 0,17).
- Halat X kısa uçta rijitliği düşürüyor. V4'te tepe yatay ötelemesi 12,8 mm (LC3y+, H1750), V2'de ≤ 1,8 mm (`analiz/sonuclar/V4_H1750.csv`). Pim boşlukları bu değere dahil değil.

## 2. Seçenekler

| | S1: Renk kodlu stoplu halat + keyhole yuva + diz kilidiyle ön gerilme | S2: Kısa halat + zincir kuyruk + tırnaklı kanca + M10 gergi tokası | S3: Sabit boy halat + dikmeyle kayan alt bağlantı |
|---|---|---|---|
| Nasıl çalışır | Halat üzerinde fabrikada preslenmiş 7 stop (pim renkleriyle aynı). İlgili renkteki stop, dikmedeki anahtar deliği yuvasına takılır. Ön gerilmeyi üst başlığın diz kilidi kapanırken verir; tolerans disk yay paketiyle alınır. | Halat L(H1000) boyunda. Ucuna ≈ 650 mm G80 Ø6 zincir eklenir. Kanca doğru baklaya takılır, gergi tokası çevrilerek gerilir. | Halat L(H1000) boyunda sabit. Alt ucu dikme üzerinde kayan kovana bağlanır, kovan perforasyona pimlenir. |
| Ayar donanımı (kg/halat, TAHMİN) | 0,385 | 0,85 | 0,35 |
| Ünite kütlesi farkı (modeldeki 0,35 kg uç donanımına göre, TAHMİN) | **+0,07 kg** | +1,0 kg | 0 |
| Ek parça / kaynak (ünite) | 2 / 2 | 4 / 0 | 2 / 0 |
| Kurulum adımı (ünite) | **2** (stop takma; kilitleme zaten adım) | 4 (kanca + toka ×2) | 2 |
| Poka-yoke | **Güçlü.** Stop rengi pim rengiyle aynı. Yanlış stop takılırsa halat ya gözle görülür biçimde gevşek kalır ya da diz kilidi kapanmaz (hata kendini gösterir). | Orta. Boyalı bakla işareti var, ama yanlış bakla toka ile kısmen telafi edilebilir ve hata gizlenebilir. | Orta (kovan pimi renkli deliğe) |
| Ana risk | Stop konumu toleransı ±1–2 mm. Ön germe şart. Stop tutma kuvveti (≥ 15,1 kN) test edilmeli. | Toka titreşimle gevşeyebilir (kontra somun ya da emniyet teli gerekir). Her kurulumda ≈ 30–60 s/halat ek süre (TAHMİN). | **Yapısal olarak RED** (aşağıda) |

### S3 neden reddedildi (çerçeve modeli, H = 1750)
Halatın sabit boyda kalabilmesi için X alt bağlantısının yükselmesi gerekir. Bu durumda dikmenin altında çaprazsız bir bölme kalır.

| X alt bağlantısı z (mm) | Halat boyu (mm) | SF akma | Kritik | Tepe ötelemesi (mm) |
|---|---|---|---|---|
| 100 (V4) | 1760 | 2,14 | Dikme A1 / LC6H ex−ey− y−0,8g | 12,8 |
| 400 | 1495 | **0,89** | Dikme B2 / LC6H ex−ey+ y+0,8g | 26,1 |
| 850 (H1000 halatı) | 1129 | **0,37** | Dikme A1 / LC6H ex+ey+ y+0,8g | 87,3 |

## 3. Öneri
**S1 (renk kodlu stoplu halat).** Kütle etkisi en düşük (+0,07 kg TAHMİN), kurulum adımı en az ve renk kodu pim etiketleriyle birleşiyor. Ancak üç ön koşulu var:
1. Halat fabrikada ön gerilmeli (pre-stretched) olmalı ve stoplar ön germeden sonra preslenmeli.
2. Diz kilidinde 3–5 mm stroklu disk yay paketi olmalı (yapısal uzama ve tolerans için, TAHMİN). Kilit kapalıyken T0 ≈ 1 kN vermeli.
3. Kuyruk (en fazla 631 mm) katlanmış hâlde ve kullanımda klipsle toplanmalı (takılma ve forklift riski).

S2 yedek seçenek olarak kalsın: endüstride bilinen parçalar, ama +1 kg ve +2 adım getiriyor. **S3 reddedildi.**

## 4. Prototip test önerisi (halat)
- Stop çekme testi: 5 numune, en az 15,1 kN, kopma değeri kaydedilsin.
- Ön gerilme kaybı: 1.000 km taşıma ya da sarsma masası sonrası halat kuvveti (yük hücresi ya da frekans yöntemi).
- Kısa uç yatay rijitliği: H1750'de tepeye 2 kN yanal itme ve öteleme ölçümü. Modeldeki 12,8 mm (5,9 kN'da) ile karşılaştırılsın.
- Yanlış stop takma denemesi: 5 kullanıcı ile hatanın fark edilip edilmediği.

## 5. Açık noktalar
- Modelde halat uç donanımı 0,35 kg/halat (TAHMİN). S1 seçilirse BOM'a +0,035 kg/halat ve 2 kaynak eklenecek.
- Katlanmış görselde üst başlık yarımları "X çapraz" renginde çiziliyor (`cad/geometri.py` → `katlanmis_tel`, grup adı). CAD tarafında düzeltilmeli.
- Üst başlık uç pimleri `varyant_analiz.py` uç pimi kontrolüne dahil değil (grup `ust_baslik`). Kalite denetçi bakmalı.
