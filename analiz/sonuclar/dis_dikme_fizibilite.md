# İnce dış dikme fizibilitesi — Deniz Arslan, 2026-12-07 (Sami canlı)

**Script:** `python3 analiz/dis_dikme_fizibilite.py` → `analiz/sonuclar/dis_dikme_fizibilite.json` (her sayı buradan).
**Soru:** Alt yük palet kenarına kadar istiflenince (Sami, kararlar 12-07) dikme ayak izinin dışına alınabilir mi? Dorse sınırları: kısa uçta x ≤ 15 mm (19,1'in toleranslı hali, TAHMİN), uzun kenarda y ≤ 10 mm (§21.1). Hedef S ≥ 2,0, S_b ≥ 3,0 (§13.2; §19.3-1 gereği dikme her durumda basınç üyesi → 3,0).
**Durum:** kaba fizibilite (el hesabı + §13.1.4 kapalı form; PyNite/FEA koşulmadı). ONAYSIZ; Ayşe denetimi yok. Fiziksel testin yerini tutmaz.

## 1. Sonuç (kısa)
1. **Teleskopik ince dış dikme: RED.** 15/10 mm'ye iç ve dış parça birlikte sığınca her kat çok ince kalıyor: yassı boruda iç boru 10–12 mm derinlikte, iç içe L'de levha ≤ 4,5 mm. Yassı boru, lap lama ve Al seçenekleri S_b 0,3–0,7. İç içe çelik L'de yerel burkulma (sınıf 4, EN 1993-1-5 etkin genişlik) ile S_b 1,0–1,4. Yerel burkulma yok sayılırsa 3,2–3,7 çıkıyor, ama bu üst sınır güvenilmez: FEA ve test olmadan kullanılamaz.
2. **Çaprazsız portal (rijit üst kiriş, mafsallı taban, K = 2): bütün seçeneklerde RED** (en iyisi 0,7–1,4). x yönündeki (dorse boyu) stabilite iki yüzde **çekme lamasıyla (X)** sağlanmak zorunda.
3. **Form kilidi (komşu sıra) hesaba katılmadı.** Kurulumda ve forklift durumlarında (LC-K) komşu yok (§14.3, §14.4). Taşımada bile kısmi sıra, son sıra ve alçak yük durumlarında garanti yok.
4. **Kaba hesapla uygulanabilir tek yol: TELESKOPSUZ tek parça köşe L 80×80×8** (köşeyi dıştan sarar). Yükseklik L üzerinde kayan, pimli ve renk kodlu oturak bileziğiyle ayarlanır. İki yüzde X lama vardır. S_b **3,70 / 3,95 / 3,74** (H1000 / H1500 / H1750, belirleyici LC-K1a forklift). t7 ile 3,29 / 3,51 / 3,33 (en hafif geçen, pay %10). Ünite ≈ **61 kg** (t8) / 57 kg (t7), TAHMİN. Paket B 59,56 kg. Bedeli: katlı boy ve hacim yaklaşık iki katına çıkar ve CLAUDE.md'deki "tüm elemanlar teleskopik" ilkesinden sapılır (**[SAMİ KARARI]**).

## 2. Kesit karşılaştırması (mod ii = iki yüzde X lama, K = 1; mod i = portal, K = 2)
S_b = min α (§13.1.4), sırasıyla H1000 / H1500 / H1750; bütün LC'ler (§3). "Etkin" = EN 1993-1-5 etkin kesitle (bağlayıcı), "brüt" = yerel burkulma yok sayılarak (üst sınır, bilgi amaçlı).

| Seçenek | kg/m | Dikme çifti kg/ünite | Derinlik x/y (mm) | I_min (10³ mm⁴) | ρ (yerel) | Mod ii etkin | Mod ii brüt | Mod i portal | Belirleyici | Teleskop / kademe | Hüküm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 yassı boru 15×200×2 / iç 10×195×1,5 | 5,69 | 24,4 | 15/0 | 11 | 0,33 | 0,34 / 0,28 / 0,26 | 0,94 / 0,72 / 0,56 | 0,17 / 0,10 / 0,08 | K1a (x) | İç-dış boru; iç derinlik 10 | **RED** (zayıf eksen x) |
| S1 yassı boru 19×200×3 / iç 12×193×2 | 8,17 | 35,1 | **19**/0 | 19 | 0,44 | 0,69 / 0,56 / 0,53 | 1,46 / 1,16 / 0,99 | 0,33 / 0,20 / 0,16 | K1a (x) | aynı | **RED**, 15'e de sığmaz |
| S2 lap: 2 lama 200×7 üst üste kayan | 10,99 | 47,1 | 15/0 | 6 | 1,0 | 0,70 / 0,44 / 0,32 | aynı | 0,25 / 0,12 / 0,09 | K4y | 2 lama + kılavuz + pim; bindirme dışında tek lama | **RED** |
| S3 iç içe köşe L 100×100×4 çelik | 6,15 | 26,4 | 9/9 | 312 | 0,56 | 1,26 / 1,05 / 1,00 | 4,07 / 3,36 / 3,19 | 0,40 / 0,27 / 0,23 | K1a (x) | Dış L + iç L, 1 mm boşluk; pim eksen x, S-levhada | **RED** (yerel burkulma) |
| S3 iç içe köşe L 120×100×4,5 çelik (slab sınırı) | 7,61 | 32,7 | 10/10 | 444 | 0,52 | 1,75 / 1,46 / 1,39 | 4,75 / 3,93 / 3,73 | 0,55 / 0,38 / 0,32 | K1a (y) | aynı; y yığını 10,0 (pay 0) | **RED** (brüt geçer, etkin geçmez → FEA ile bile riskli) |
| S3 iç içe köşe L 100×100×4,5 Al 6082-T6 | 2,38 | 10,2 | 10/10 | 349 | 0,44 | 0,64 / 0,54 / 0,51 | 3,20 / 2,62 / 2,46 | 0,21 / 0,14 / 0,12 | K1a (x) | aynı | **RED** (E/3; zarf kalınlığı sınırlı olduğu için Al'ın kalınlık avantajı kullanılamıyor) |
| S4 teleskopsuz köşe L 70×70×8 | 8,29 | 34,1 | 14/9 | 198 | 1,0 | 2,77 / 2,95 / 2,79 | aynı | 1,08 / 0,70 / 0,58 | K1a (x) | Teleskop yok; kayar bilezik | RED |
| **S4 teleskopsuz köşe L 80×80×7** | 8,41 | 34,5 | 13/8 | 265 | 1,0 | **3,29 / 3,51 / 3,33** | aynı | 1,28 / 0,83 / 0,70 | K1b uç (H1000), K1a (x) | aynı | GEÇER (en hafif, pay %10) |
| **S4 teleskopsuz köşe L 80×80×8 (öneri)** | 9,55 | 39,2 | 14/9 | 299 | 1,0 | **3,70 / 3,95 / 3,74** | aynı | 1,44 / 0,94 / 0,78 | K1a (x) | aynı | **GEÇER** (pay %23) |

Neden teleskop olmuyor (hesabın özü): iç içe iki kat zarfta en az 2t + 1 mm yer tutar. Uzun kenarda 2t + 1 ≤ 10 → t ≤ 4,5. b/t ≥ 20 olan L kanadı sınıf 4'tür: ρ 0,44–0,56, etkin I yaklaşık %20'ye iner. Tek kat (teleskopsuz) L'de t = 8 sığar: (80 − 8)/7,96 = 9 → ρ = 1.

## 3. Yük durumları (köşe dikmesi, 750 kg, W = 7,36 kN; hepsi şartnameden)
| LC | N (kN) | Moment kaynağı | Kaynak |
|---|---|---|---|
| LC6D φ = 2, eksantrik (köşe payı 0,444) | 6,53 | Oturak kaçıklığı | §5.4 |
| LC-K2b köşeye bırakma (%60 × 1,5) + 0,1 g | 7,2–7,6 | Kaçıklık | §14.4 |
| LC-F1y form kilidi 0,25 g (devirme) | 5,5–6,0 | Kaçıklık | §14.1 |
| LC-K4y / K4x sürtme 3,7 kN, z = H + 60 | 6,7–10,2 / 5,1–7,4 | 3,7 × 60 mm + lamadan gelen eksenel kuvvet | §14.4 |
| LC-K1a forklift 2,5 kN, z = 400, x ve y | 1,84 | 2,5·0,4·(H − 0,4)/H (z 0…H basit mesnet) | §14.4 |
| LC-K1b 1,0 kN dikme ucunda (S4: oturağın 1810 − H üstünde konsol) | 1,84 | 1,0 × (1810 − H) | §14.4 |
| LC-T 0,8 g fren (form kilitsiz) | — | Kapsam dışı (§14.1 kaldırdı) | — |

S4 L80×80×8, H1750: LC6D 6,10 · K2b 5,50 · F1y 9,23 · K4y 5,35 · K4x 6,19 · **K1a 3,74**. H1000'de K1b uç konsolu 3,70 (`.json`).

## 4. Yardımcı elemanlar (öneri konfigürasyonu)
| Eleman | Kontrol | Sonuç |
|---|---|---|
| Kısa uç X lama 40×3 S355MC, Ø10 pim deliği | T = 3,7·L_d/800; brüt fy / net fu/1,25 (G2) | S 5,07 / 3,82 / **3,38** (H1000/1500/1750) GEÇER |
| Uzun kenar X lama 30×3 | T = 3,7·L_d/1200 | S 4,12 / 3,35 / **3,03** GEÇER |
| Uzun kenar üst basma köşebendi L60×40×4, 1200 (ortada 2 pimli ek) | N 3,7 kN, e0 L/200 + 1 | α 7,77 GEÇER (Ncr 52 kN) |
| Oturak bileziği pimi 2 × Ø10 tek kesme (S-levha t8) | P1 / P3 / tek bindirme sınırı, f_u modları /1,25 | S 3,91 GEÇER (N_max 10,2 kN) |
| Ankraj (köşe kavrama) kalkması | K4y: 3,7·(H + 60)/800 | 8,37 kN/köşe (H1750) → S = 2 için ≥ 16,7 kN. §16'daki 19,2 kN şartının içinde |
| Üst palet oturak basıncı (80 × 80 ped) | 6,62 kN / 6400 mm² | 1,03 MPa ≤ 1,25 (§14.4-2) GEÇER |
| Alt palet tahtası basıncı | Dikme ayağı zemine basar (palet dışı) | Alt palet basınç yolu yok (dikme zemine iner, kavrama yalnız yanal tutma ve ankraj için) |

## 5. Öneri konfigürasyonu "DD-L8" ve ünite kütlesi (TAHMİN, CAD yok)
- 4 köşede tek parça L 80×80×8 vardır (S350GD ya da S355; sıcak haddelenmiş L standart profil, EN 10056-1; 8 mm'de Sendzimir yok, sonradan galvaniz gerekir: Elif). Boy zeminden z = 1810'a kadar, 2054 mm. Ayak zemine basar. z = 0'da köşe kavrama yanal tutma ve ankraj sağlar.
- Kısa uçta S-levha x −11…−3. Bilezik duvarları 3 + 3 mm, pim başları gömme → **x 14 mm**. Uzun kenarda L-levha y −9…−1 → **y 9 mm**.
- Yükseklik ayarı L'de kayan oturak bileziğiyle yapılır: bilezik yalnız S-levhayı sarar. 2 × Ø10 pim (eksen x), 125 mm adım, renk kodlu delikler. Bilezik 80 × 80 köşe pedini ve köşe başlığını taşır, z ≥ H − 20 aralığında kalır.
- İki yüzde X çekme laması vardır: kısa uçta 40×3, uzun kenarda 30×3. Her H için renk kodlu delik vardır (v4-halat-ayar S1'deki fikrin lama sürümü). Uzun kenar üstünde L60×40×4 basma çubuğu bulunur (ünite başına 2 × 600, ortada 2 pimli ek). Üst palet yalnız köşe oturaklarına basar, köşebent oturaktan 5 mm aşağıdadır (TAHMİN).
- Kısa uç üst kirişi: yassı boru 15×80×2 (x zarfında).

| Kalem (ünite) | kg |
|---|---|
| 2 dikme L80×80×8 × 2,054 m | 39,2 |
| Orta katlanma eki 2 × 1,0 + oturak bileziği 2 × 1,2 | 4,4 |
| Kısa uç X lama 40×3 × 2 | 3,8 |
| Uzun kenar X lama 30×3 (set 4 → ünite 2) | 3,1 |
| Üst köşebent L60×40×4, 2 × 0,6 m | 3,6 |
| Kısa uç üst kiriş 15×80×2 | 1,7 |
| Köşe kavrama 2 × 1,5 | 3,0 |
| Pim, yay, kulak | 2,5 |
| **Toplam** | **≈ 61,3** (t7 ile ≈ 56,7) — paket B 59,56 |

**Dorseye sığma:** boyda 11 × (1200 + 2 × 14) = **13 508 ≤ 13 620** (palet toleransına 112 mm). Ende 3 × (800 + 2 × 9) = **2454 ≤ 2480**. Komşu iki L-levha arasında 26,7 − 18 ≈ 8 mm kalır.
**Katlı (TAHMİN):** teleskop yok. Katlanmasız en uzun boy 2054 mm. Orta katlanma ekiyle ≈ 1060 mm. Hacim ≈ 800 × 175 × 1060 ≈ **150 L** (paket B 71,3 L / 1117).
**Kurulum:** teleskop pimi yok. Bileziği renkli deliğe pimlemek 2 adım/ünite, X lamaları takmak 4 lama/set. Uzun kenar lamaları iki üniteyi bağlar, iki ünite yerleşince takılır. Lama boyu renk kodlu olduğu için yanlış delik gevşek kalır ve görünür (poka-yoke, TAHMİN). Lama takılmadan istif yüklenmemeli; bu bir sıra kilidi şartıdır (Zeynep).

## 6. Riskler
1. **Forklift yüzü:** dorseye arkadan boyuna yüklemede çatal kısa uçtan girer. Dikme ve lamalar her yüklemede çatal arabasının önündedir. LC-K1a payı %23 (t8) / %10 (t7). Sert çarpma (180–225 J, LC-K1c) için koruma yok. Çatal arabası ile palet yüzü arası 14 mm'lik zarfın içinde temas (itme) olur.
2. **14 / 9 mm içinde bağlantılar:** orta katlanma eki (L-levhada yarım bindirme + gömme pim, z ≈ 900'de M ≈ 0,5 kN·m) ve lama uç bağlantıları (L-levha 8 + lama 3 = 11 > 10 → lama L-levhaya yarıktan, aynı düzlemde bağlanmalı) henüz tasarlanmadı. Hesap yok; Emre'nin detayı ve FEA gerekiyor.
3. **Korozyon ve aşınma:** dış yüzde sürtünme var (komşu palet, streç, çatal). 8 mm L Sendzimir değil, parça galvanizi gerekir (§13.7-3'teki yasak yalnız teleskop borular için). Gömme pim başları ezilebilir.
4. **Konsept sapması:** teleskopik değil, katlı hacim yaklaşık 2 kat. CLAUDE.md ilkesi ve §8 katlı ölçü hedefi için **[SAMİ KARARI]**.
5. **Varsayım duyarlılığı:** oturak kaçıklığı (35/33 mm) ve K1a mesnet modeli TAHMİN. Kaçıklık iki katına çıkarsa (oturak noktası 75/75 → e ≈ 70 mm; script ile koşuldu) H1750'de LC-K2b 5,50 → 3,51'e iner. Bütün H'lerde min 3,38 (H1000 K1b), yani hâlâ ≥ 3,0. Kesin sonuç için PyNite tam çerçeve (lama + dikme + kavrama) ve FEA (bilezik, katlanma eki) gerekiyor.

## 7. Seçenekler (Sami'ye)
| | A. DD-L8 teleskopsuz dış L | B. Köşe çentik şartı (yük köşede 80 × 80 boş; §21.2, mevcut iç dikme) | C. Teleskopik iç içe dış L t4,5 (FEA + test ile kanıt) |
|---|---|---|---|
| Yük kenara kadar | Evet | Hayır (köşe çentiği) | Evet |
| Dorse 11 sıra | Evet (14/9 mm) | Evet | Evet (10/10 mm, pay 0) |
| S_b (H1750) | 3,74 (kaba) | Paket B (H1500'e kadar geçer) | 1,39 etkin / 3,73 brüt → **bugün RED** |
| Ünite kütlesi | ≈ 61 kg | 59,56 | ≈ 52 (dikme çifti 32,7 + §5'teki diğer kalemler, TAHMİN) |
| Katlı | ≈ 150 L, 1060 / 2054 | 71,3 L / 1117 | ≈ 100 L / 1100 (TAHMİN) |
| Ana risk | Forklift yüzü, 9 mm'de ek detayları | Saha kuralına uyulmaması | Yerel burkulma, güvenlik kanıtı yok |

**Önerim:** A, ama yalnız ön tasarım olarak ve iki şartla: (1) orta ek ve lama uçları için detay hesabı ve FEA, (2) prototipte K1a (2,5 kN × 3 yan itme, z 400) ve eksantrik basınç testi. Bunlar tamamlanana kadar B (çentik etiketi) geçerli kalır.

## 8. Varsayımlar / TAHMİN'ler
- Dikme z = 0'da yanal tutulu (kavrama), z = H'de lama düğümü. K = 1. Taban mafsallı. Ayak zemine basar.
- Kusur: e0 = H/200 ve teleskop kırığı 0,248·(δ/L_ov)·H. S3 için δ 2,0 / L_ov 250, S4 ek için δ 0,5 / L_ov 150 (TAHMİN). Kusur zayıf asal yönde, en kötü işarette alındı. Bütün eğilme Ncr,min ile büyütüldü (muhafazakâr).
- Oturak yükü 80×80 pedin merkezinde, yakalama payıyla 7,5 mm içeri kaymış (T-14.2'nin ±15'inin yarısı).
- Yerel burkulma: EN 1993-1-5 §4.4, düzgün basınç ρ'su bütün LC'lerde kullanıldı (eğilmede muhafazakâr). Al için çelik formülü ve kaynaksız T6 alındı (HAZ yok sayıldı, iyimser).
- Yük paylaşımı: K4 kuvveti tek lamaya gider. Portalda kesme y'de 2, x'te 4 dikmeye paylaşılır.
- Kütle kalemleri el hesabı. Bilezik, ek, kavrama ve pim kalemleri TAHMİN.
- Dorse x bütçesi 15 mm: 19,1 mm eşiğinden palet boy toleransı payı düşülerek alındı (TAHMİN; EN 13698-1 toleransı doğrulanmadı).

## 9. Test önerisi (Ayşe'ye)
- T-DD1: L80×80×8 dikme, z 0…1750 mesnetli, z = 400'de 2,5 kN × 3 = 7,5 kN yan itme (x ve y). Kalıcı şekil değiştirme ve bilezik pimi sökülebilirliği ölçülür.
- T-DD2: Oturak bileziğinden eksantrik basınç: 7,6 kN × 3 (e 35/33).
- T-DD3: X lama + renk kodlu delik: H1750'de 3,7 kN × 2 tepe itmesinde ötelenme ve gevşeklik.
