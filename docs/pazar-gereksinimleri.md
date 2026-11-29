# Pazar Gereksinimleri

Amaç: Ürünün dünyada nerede kullanılabileceğini anlamak ve bunu tasarım gereksinimlerine çevirmek.

## Saha bilgisi — Sami ile görüşme (2026-11-29)
Kaynak: Sami (depoda çalışıyor, süreçleri biliyor). Karar karşılıkları `docs/kararlar.md` 2026-11-29 satırlarında.
- Ana senaryo: **standart tek katlı dorsede** üst üste konamayan paletlerin çift katlı taşınması. Çift katlı dorse yoksa bugün başka çözüm yok; kalan paletler o seferde gidemiyor.
- Ürünü kullanacak işletme çok palet sevk eder (en az bir dolu dorse, 33+ palet).
- Paletler dorsede **yan yana, boşluksuz** dizilir; yüksek palet yine yüksek bir paletin yanına konur ki devrilmesin/savrulmasın → **form kilidi**.
- İki palet aparatla birlikte **streç filmle sarılır** → tek yük birimi gibi davranır.
- **Son sıra** (kapı tarafı) dorsedeki **taban–tavan arası sıkıştırmalı destek direkleriyle** desteklenir.
- **Kurulum** forkliftle yapılır; forklift kullanıcısı hataları (çarpma, eksantrik/eğik bırakma, düşürme, sürtme) gerçek ve tasarımda dikkate alınmalı.
- Depoda istifleme: raf sistemleri zaten var → depo modeli kapsam dışı.

## Tasarım gereksinimlerine çeviri
| Gereksinim | Kaynak | Tasarıma etkisi |
|---|---|---|
| Form kilitli yükleme ana yük durumu | Sami saha bilgisi; EN 12195-1 form kilidi | Yatay ivme komşu paletler/duvar üzerinden; serbest duran 0,8 g durumu (LC6H) ana boyutlandırıcı olmaktan çıkar → kütle düşmeli (TAHMİN, hesaplanacak) |
| Son sıra destek direği ile | Sami | Son sıra için ayrı bir "aparat tek başına" durumu gerekmez; direğin temas ettiği yükseklik/yer kontrol edilmeli |
| Kurulumda devrilmeme + forklift hatası dayanımı | Sami | Kurulum yük durumları (yatay çarpma, eksantrik bırakma, düşürme) ana boyutlandırıcı olabilir; poka-yoke ve ayak/pençe tasarımı |
| Ünite ≤ 12 kg | Sami (K 2026-11-28) + faydalı yük hesabı | 66 ünite/dorse: 12 kg → 0,8 t, 30 kg → 2,0 t |
| Toplam yükseklik dorse iç yüksekliğine sığmalı | Ar-Ge (dorse iç yüksekliği ≈ 2,7 m TAHMİN, doğrulanmalı) | H = 1,75 m'de üst palet ≈ 0,9 m'yi aşamaz (TAHMİN); tipik palet yükseklikleri Sami'den alınacak |
| Hafif ama hacimli yük | Ar-Ge çıkarımı (66 palet × kütle dorse faydalı yükünü aşmamalı) | 750 kg üst yük gerçek kullanım dağılımıyla gözden geçirilebilir (Sami kararı) |

## Konumlandırma — kriz/esneklik aracı (Sami, 2026-11-29)
Tipik kullanım: dolu dorseye birkaç (ör. 5) fazla paleti aynı seferde sığdırmak. Ürün arada bir, acil durumda kullanılır.
| Sonuç | Tasarıma etkisi |
|---|---|
| Aparat çoğu zaman depoda bekler, arada bir kullanılır | **Katlanmış kompaktlık ve istiflenebilirlik** (boş setlerin üst üste/yan yana düzgün saklanması) önemi artar |
| Kullanıcı süreci aylarca unutabilir, eğitim olmayabilir | **Kılavuzsuz kurulum**: renk kodu, etiket, poka-yoke, yanlış takılamayan pimler kritik |
| Uzun bekleme sonrası çalışmalı | Pim/teleskop sıkışmaması, korozyon (Sendzimir + kenar koruması), tutsak pim kaybolmaz |
| Az sayıda set (ör. 5–10) yeter | Set fiyatı daha az kritik; tek seferde güvenilirlik ve hız daha kritik |
| Dorsede yalnız birkaç istif çift katlı | **Üst palet her yönde komşulu olmayabilir** → form kilidi kısmi. Mühendislik yükleme kuralı önerisi (Sami kararı): çift katlı istifler dorsenin önünden başlayarak tam sıra (enine 3 palet) yüklenir, arkası üst seviyede de destek direğiyle kapatılır; ya da aparat "üst kat bir yönde komşusuz" durumu için boyutlandırılır |
| **Sami kararı (2026-11-29):** dorselerde ≥ 6 destek direği var; personel çift katlıyı yüksek paletin yanına koyar; tek tip üründe palet yükseklikleri eşleştirilir | Form kilidi üst seviyede de yükleme pratiğiyle sağlanır → seçenek (a). Kullanım kılavuzu/etikette yükleme kuralı olarak yazılmalı |
| Faydalı yük kaygısı azalır (5 istif × 2 ünite × 30 kg ≈ 0,3 t) | 12 kg hedefinin gerekçesi yine tek kişi taşıma ve kurulum hızı |

## Değer önerisi (Faz 4 için not)
33 → 66 palet/dorse: ikinci sefer yok → yakıt, CO₂, şoför ve rampa zamanı tasarrufu. Rakamla desteklenmeli (sefer maliyeti, emisyon; kaynaklı).

## Rakipler (ön not, 2026-11-29; ayrıntılı tarama yapılmadı)
- Çift katlı dorseler (CTV 66 EUR palet perdeli dorse, Kögel, Wistra Autodeck) — araç yatırımı gerektirir. Kaynak: https://transport-online.de/news/ctv-entwickelt-doppelstock-beladung-fuer-66-euros-im-curtainsider-192881.html
- Depo istif çerçeveleri / katlanır istif rafları (ör. DENIOS EUR palet çerçevesi) — sabit yükseklik, depo odaklı.

## Patent taraması (ön not)
Palet istif çerçeveleri 1960'lardan beri patentli (ör. US3438343A, US3994241A). Temel fikir yeni değil; ayırt edici olan mekanizma ayrıntıları (teleskopik + katlanır + renk kodlu kademe). Hukuki görüş değildir; patent vekiline danışılmalı (Sami kararı, para harcama yasağı).

## Model varyantı önerileri
- SmartDeck Transit (ana model): form kilitli dorse yüklemesi, son sıra destek direğiyle.
- Depo modeli: kapsam dışı (Sami, 2026-11-29).
