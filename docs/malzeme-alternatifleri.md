# Malzeme alternatifleri — çelik dışı ve yüksek mukavemetli seçenekler (eleman bazında)

Elif Demir (malzeme-metalurji), 2026-12-05 gecesi. Görev: Sami kararı 2026-12-03 (`docs/kararlar.md`), vardiya notu madde 4.
**Durum: ön çalışma, denetim bekliyor** (Ayşe Koç bu gece çalışmadı; Deniz Arslan'ın çerçeve doğrulaması yok) — "onaylı" değildir (CLAUDE.md kural 2).
Hesap: `analiz/malzeme_alternatif.py` → `analiz/sonuclar/malzeme_alternatif.{csv,json}` (koşuldu, 0,8 s).

> **Kısa cevap.** Malzeme tek başına üniteyi 12 kg'a indiremez. En iyi gerçekçi melez (Al 6082 X + bacak + kol, çelik dikme) **≈ 41 kg**, tam Al **≈ 37–39 kg** (referans 55,3 kg). Al kazancının bedeli **dış ölçü büyümesi** (E 1/3; X □50→□66, bacak □50→□60, dikme □70→□84), yani kompaktlık (öncelik 2) ile hafiflik (öncelik 3) çatışıyor. GFRP ve S550/S700 boru elenir. Karar Sami'nin: §7.

---

## 0. Referans ve kriter girdisi

Referans: V2 rev B, S350GD+Z275 Sendzimir boru (EN 10346), ünite **55,3 kg** (CAD, rapor-2026-12-04).

| Grup | Kütle (kg, CAD) | Kesit (dış×et, kademe) | Belirleyici kriter (kaynak) | Mevcut pay (kapasite/hedef) |
|---|---|---|---|---|
| Dikme dış + iç | 12,43 + 7,62 (boru 15,72) | □70×2 / □65×2 | LC-F3 forklift yan darbesi: eğilme + basınç, 2. mertebe (S_b 3,38 / 3,0); pim P8 Ø16 servis | 1,126 / pim 1,109 (revB_detay §3-4) |
| Başlıklar SD-DK-03 | 3,84 | t3 levha, kovan | kök momenti 3,7 kN (C-7), kaynaklı levha | — (Deniz kontrolü bekliyor) |
| X diyagonal | 13,66 (boru 13,01) | □50/45/40 × 2,5 | LC-K4 basınç → burkulma (E·I); pim P10 servis | 1,172 / pim 1,026 (v13_ozet §1) |
| Bacaklar | 12,35 (boru 12,24) | □50/45/40 × 2,5 (X ile aynı set, S6) | LC-K4 | 1,78 / pim 1,44 **TAHMİN** (kuvvet oranı 9,75/6,96) |
| Yatay kol | 2,26 (boru 1,97) | □40/35 × 1,5 | LC-K1b yanal 1 kN eğilme (dayanım) | 1,128 (revB §4) |
| Pençe SD-AY-02 | 2,44 | t8–t10 levha | 19,2 kN çekme (dayanım) | — |
| Pimler | 0,88 | Ø10, Ø16 C45 | ezilme/eğilme | — |

Kriter girdisi Deniz'in yayımlı sonuçlarından (v13_ozet, revB_detay) alındı. Deniz'den eleman bazında tablo (`analiz/sonuclar/eleman_kriter.md`) istendi; bu gece **gelmedi** → yukarıdaki sınıflama benim okumam (dikme/X/bacak: burkulma + dayanım birlikte, kol: dayanım, pim bölgesi: yatak). Gelince §2 yeniden koşulur.

---

## 1. Malzeme verileri

| Malzeme | E (GPa) | ρ (kg/m³) | f tasarım (MPa) | f HAZ (MPa) | E/ρ (göreli) | f/ρ (göreli) | Kaynak |
|---|---|---|---|---|---|---|---|
| S350GD+Z275 (ref) | 210 | 7850 | 350 (fu 420) | 350 | 1,00 | 1,00 | EN 10346; E, ρ: EN 1993-1-1 3.2.6 |
| S550GD+Z/ZM | 210 | 7850 | 550 (fu 560) | 550 | 1,00 | 1,57 | EN 10346 |
| S700MC | 210 | 7850 | 700 (fu 750–950) | ≈ 700 (TAHMİN, düşük ısı girdisi) | 1,00 | 2,00 | EN 10149-2; kaynak EN 1993-1-12 |
| EN AW-6082 T6 | 70 | 2700 | fo 250, fu 290 | **125 (ρ_haz 0,50)** | 0,97 | 2,08 | EN 1999-1-1 Tablo 3.2b (EP/O, t ≤ 5), 3.2.5 — **bellekten, metin okunmadı → DOĞRULANMADI** |
| EN AW-6061 T6 | 70 | 2700 | fo 240, fu 260 | 115 (0,48) | 0,97 | 2,00 | aynı (bellekten) |
| EN AW-7020 T6 | 70 | 2780 (TAHMİN) | fo 290, fu 350 | 205 (0,71) | 0,94 | 2,34 | aynı (bellekten) |
| EN AW-7075 T6 | 71 | 2810 | fo ≈ 460 **TAHMİN** | kaynaklanmaz | 0,94 | 3,67 | EN 1999-1-1 kapsamı dışı; EN 755-2 değeri okunmadı |
| GFRP pultrüzyon E23 | 23 → tasarım 20,7 | 1900 TAHMİN | 240 → tasarım 130 | — | 0,41 | 1,53 | EN 13706-3 E23 (bellekten); tasarım çarpanları (0,9 sünme/ısı; 0,7/1,3) CEN/TS 19101 kavramı, **TAHMİN** |

Okuma: Al'ün **özgül rijitliği çeliğe eşit** (E/ρ ≈ 0,97), özgül dayanımı 2 kat. Burkulma belirleyici elemanda Al ancak **dış ölçü büyütülürse** hafifler (I ∝ b³t). Dış ölçü sabitse kütle değişmez ya da artar.

---

## 2. Eleman bazında yeniden boyutlandırma (hesaplı)

Yöntem (`analiz/malzeme_alternatif.py`): her teleskop kademesi için E·I ≥ E·I_ref/r_bk, f_eff·W ≥ f_ref·W_ref/r_M, pim yüzü t·f_b·(d_burç/d) ≥ t_ref·f_ref/r_p, yerel burkulma sınıf 3 (çelik c/t ≤ 42ε, şartname G5; Al β ≤ 22ε kaynaksız / 18ε kaynaklı, EN 1999-1-1 Tablo 6.2, bellekten; GFRP b/t ≤ 16 TAHMİN), teleskop b_{k+1} = b_k − 2t − 1,0. Al'de pim delikli iki yüz ile diğer iki yüz farklı kalınlıkta olabilir (ekstrüzyon kalıbı). Referans payları her malzemeye eşit uygulanır; adil karşılaştırma için çelik de aynı paylarla yeniden boyutlandırıldı ("S350 opt").
Zarf sınırı: dış ölçü ≤ 1,00 / 1,25 / 1,50 × referans (kompaktlık bedeli).

### 2.1 Boru kütlesi (kg/ünite) — en iyi uygun kesit
| Grup (ref kg) | S350 opt | S550GD | S700MC | 6082-T6 | 6061-T6 | 7020-T6 | 7075-T6 | GFRP E23 |
|---|---|---|---|---|---|---|---|---|
| Dikme (15,72) | 15,28 (70×1,9) | 18,26 (70×2,3)¹ | 20,45 (70×2,6)¹ | aynı zarf UYGUN DEĞİL; **13,19** (82×4,3, kaynaklı HAZ) / **11,27** (84×3,5, kaynaksız) | 13,91 / 11,27 | 13,85 / 12,49 | 14,42 (80×4,7, kaynaksız) | UYGUN DEĞİL (×1,5'te bile) |
| X (13,01) | 12,47 (50×2,4) | 11,60 (50×2,2); 10,20 (52×1,8) | 11,60; 11,19 | ×1,25'te UYGUN DEĞİL; ×1,5: **6,78** (66×2,8, burçlu) / 7,64 (66, pim yüzü 3,4 / yan 3,1, burçsuz) | 6,57 / 7,66 | 7,40 | 8,88 | UYGUN DEĞİL |
| Bacak (12,24) | 9,18 (50×1,8)² | 8,73 | 9,62 | aynı zarf UYGUN DEĞİL; **5,18** (60×2,5) | 5,18 | 5,69 | 6,78 | UYGUN DEĞİL |
| Yatay kol (1,97) | 1,80 (40×1,3) | 1,92 | 2,05 | **0,87** (40×1,9, aynı zarf) | 0,91 | 0,86 | 1,03 | 1,24 (48×3,8, ×1,25) |

¹ S550/S700 aynı dış ölçüde **daha ağır**: c/t ≤ 42ε sınıf 3 sınırı (ε = √(235/fy)) yüksek mukavemette et kalınlığını aşağıdan sınırlıyor (S700'de □70 için t ≥ 2,6). Sınıf 4 (etkin kesit, EN 1993-1-3/1-5) kabul edilirse kazanç olabilir ama perfore, delikli, darbeye açık ince cidar için önermem.
² Bacak hafiflemesinin çoğu malzemeden değil, mevcut 1,78 payından (X ile aynı boru seti kararı S6). Bu pay çelikte de alınabilir (−3,1 kg) ama ayrı boru seti = parça çeşidi +3 (Kerem kararı).

### 2.2 Her grup için okuma
- **Dikme:** Al ancak □84 (+%20) ile ve **kaynaksız** (manşon/kulak cıvatalı ya da kenetli) hafifler: −4,5 kg. Kaynaklı manşonda HAZ (fo 250 → 125) kritik kesitte eti 4,3 mm'ye çıkarıyor: kazanç −2,5 kg. Dikme zaten katlı paketin kalın elemanı; □84 katlı kesiti büyütür. Kaynaklı rev B detaylarının tamamı (SD-BK-03 manşon, SD-BK-05 kutu çatal, SD-DA-01 L kılıf) yeniden tasarım ister. **Öneri: dikme çelik kalsın.**
- **X:** Al'de E·I eşdeğerliği için □66 (+%32) gerekiyor; ×1,25 zarfta çözüm yok. Kazanç büyük (−6,2 kg) ama kompaktlığa en çok dokunan değişiklik. Pim P10 (1,026) servis payı sıfıra yakın: burçsuz Al'de pim yüzü 3,4 mm olmalı; Ø10 pime Ø16 dış çaplı çelik burç (d_b/d = 1,6) ile 2,8 mm yeter (−0,9 kg, ama her kademe deliğine burç: maliyet + yalıtım).
- **Bacak:** Al'in en iyi adayı: □60 (+%20), −7,1 kg (çelik opt'a göre −4,0 kg). Ancak bacak alt kademesi forklift çatalı bölgesinde (§3.4).
- **Yatay kol:** Al **aynı zarfta** −1,1 kg; kompaktlık bedeli yok. Dayanım belirleyici olduğu için Al'in özgül dayanımı doğrudan işliyor. **En risksiz ilk adım.**
- **Başlık, pençe, pimler:** kaynaklı levha + darbe + ezilme. Al 6082 kaynaklı levhada kütle oranı (2,70/7,85)·(350/125) = 0,96 → kazanç yok. **Çelik kalsın.** Pençe ve başlık duvarı için S700MC levha: eğilmede t ∝ 1/√f → kütle × 0,71 → ≈ −1,1 kg (TAHMİN, pençe 2,44 + başlık duvar payı). Galvaniz sorunu: S700MC için EN 10346 kaplamalı sınıf yok → çinko lamel (EN ISO 10683) ya da ZM levha alternatifi TAHMİN; sıcak daldırma yasak (karar 2026-11-29).
- **GFRP:** E ≈ 21 GPa ile hiçbir burkulma elemanında ×1,5 zarfta bile çözüm yok; yalnız yatay kol 1,24 kg (×1,25, kalın et 3,8). Pim yatağı zayıf (yatak dayanımı ≈ 75 MPa TAHMİN, kırılgan, çentik), teleskopta lif aşınması, UV/sünme, forklift darbesinde görünmeyen hasar. **Elenir.**
- **7xxx:** 7020 burkulma belirleyici elemanda 6082'den ağır (ρ yüksek, E aynı), HAZ dayanımı iyi (ρ_haz 0,71) ama gerilmeli korozyon çatlağı (SCC) hassasiyeti ve kaynakta özel prosedür. 7075 kaynaklanmaz, EN 1999-1-1 tasarım kapsamı dışında. **Elenir** (6082 yeterli; 7020 yalnız kaynaklı Al dikme seçilirse tekrar bakılır).

---

## 3. Kalitatif ölçütler (aday × konu)

| Konu | S350GD (ref) | S550GD / S700MC | Al 6082-T6 / 6061-T6 | Al 7020 / 7075 | GFRP |
|---|---|---|---|---|---|
| Kaynak / HAZ | sorunsuz | S700MC: düşük ısı girdisi, EN 1993-1-12; Sendzimir kaplama kaynakta yanar → onarım | **ρ_o,haz 0,50 (6082), 0,48 (6061)** — kaynak kritik kesitten uzak olmalı; tercihen kaynaksız (cıvata/perçin/ekstrüzyona entegre kulak). Çelik–Al kaynak yapılamaz | 7020 ρ 0,71; 7075 kaynaklanmaz | yapıştırma/cıvata; kaynak yok |
| Pim yatağı / burç | 1,5·t·d·f_y; P10 1,026 sınırda | f_y ile artar ama ince et yerel burkulmayla sınırlı | f_o 250 < 350 → pim yüzü kalınlaşır (ekstrüzyonda yalnız delikli iki yüz kalın yapılabilir) ya da çelik burç (Ø16/Ø10); burç ile Al arasında yalıtım | aynı | zayıf; metal burç şart |
| Teleskop aşınma / galling | Zn–Zn kayma, soğukta/kirde sıkışma; boşluk ≈ 0,02 mm (R-11, §5) | aynı | **Al–Al kayma: yüksek yapışma/galling riski** (bilinen Al davranışı) → sert anodize (≥ 25 µm TAHMİN) ya da POM/UHMW-PE kayar pabuç şart; pabuç boşluğu da belirler (avantaj) | aynı | lif açılması, toz |
| Forklift darbesi / tokluk (−25 °C) | **EN 10346 GD sınıflarında çentik darbe garantisi yok** (bellekten, mevcut risk) | S700MC: EN 10149-2 çentik darbe şartı var (değer bellekten okunmadı, DOĞRULANMADI) | YMK yapı, gevrek geçiş yok, −25 °C sorun değil. Elastik enerji/kütle 4,5× çelik (f²/Eρ, script). Ezilme indeksi f·t²: kol 902 (çelik 746), X 1960 (2118), **bacak 1562 (2118) → %26 düşük**: bacak alt kademesinde çatal çarpması kalıcı ezik riski | 7075 çentik hassas | gevrek, görünmeyen hasar |
| Korozyon (EN ISO 9223: soğuk depo C2–C3, yoğuşma; tuzlu yol/kıyı C4–C5 — sınıf eşlemesi TAHMİN) | Z275: kesik kenar, delik kenarı ve kazınmış iç dikişte kırmızı pas; yoğuşmada beyaz pas | S700MC kaplamasız gelir → kaplama zinciri ayrı | 6082/6061 doğal pasif, C4–C5'te çukurcuk korozyonu; anodize ya da toz boya. **Çelik–Al galvanik:** çinko kaplı çelik pim Al'e karşı daha anodik (çinko feda olur, Al korunur) → Zn/ZnNi kaplı pim kabul edilebilir; **paslanmaz pim + Al + klorür** risklidir → yalıtım burcu/pul (EN 1999-1-1 Ek D, bellekten) | 7xxx SCC (özellikle kaynaklı 7020, 7075-T6) | iyi; UV bozunumu |
| Yorulma (taşıma titreşimi, kurulum çevrimi) | EN 1993-1-9 detay kategorileri; kaynaklı kulaklar sınırlayıcı | aynı detay kategorisi (yüksek fy yorulmada kazandırmaz) | **EN 1999-1-3 kaynaklı detay kategorileri çeliğin ≈ 1/3'ü** (E oranı; TAHMİN genel kural) → kaynaksız Al tercih; pim deliği detayı | 7075 çentik hassas | sünme + yorulma birlikte, veri azlığı |
| Maliyet (ham, TAHMİN) | 1,85 €/kg (repo BOM) — boru ≈ 93 €/ünite | 2,3–2,8 €/kg | 4,5–5 €/kg + **özel kalıp** (≈ 4 profil ailesi × 1–3 k€, TAHMİN) + anodize/pabuç | 6–9 €/kg | ≈ 8 €/kg + kalıp |
| Tedarik (standart profil) | Sendzimir kare boru yaygın; EN 10305-5 toleransı özel | S550GD boru sınırlı; S700MC kare boru az sayıda üretici (TAHMİN) | **standart kare Al boru var ama perforasyon, kalın pim yüzü, iç kayar pabuç yuvası için özel ekstrüzyon** gerekir — avantaj: entegre kulak/ray | sınırlı | standart kare profil var, delik sonradan |

---

## 4. Eleman bazında öneri

| Eleman | Öneri | Gerekçe | Kütle etkisi (boru, kg/ünite) |
|---|---|---|---|
| Yatay kol | **6082-T6 ekstrüzyon** □40×1,9 / □35,2 (aynı zarf), kayar pabuç, Zn/ZnNi pim | dayanım belirleyici, kompaktlık bedeli yok | −1,1 |
| Bacak | **6082-T6** □60×2,5 / 54 / 48, alt kademede darbe pabucu (TAHMİN +0,1 kg) | E·I eşdeğerliği □60 ile; en büyük kazanç | −7,1 (çelik opt'a göre −4,0) |
| X diyagonal | **seçenekli:** kompaktlık önce → çelik (gerekirse S550GD □52×1,8, −2,8 kg); hafiflik önce → 6082-T6 □66×2,8 + çelik burç | Al için □66 (+%32) zarf | çelik S550: −2,8 · Al: −6,2 |
| Dikme dış/iç | **çelik S350GD kalsın** | kaynaklı rev B detayları, P8 pim, en büyük zarf etkisi; Al ancak kaynaksız □84 ile −4,5 kg | 0 |
| Başlık SD-DK-03, pençe | çelik; ikinci adım S700MC levha (TAHMİN −1,1 kg) | kaynaklı levha + darbe + pençe 19,2 kN | 0 / −1,1 |
| Pimler | çelik (C45, Zn/ZnNi kaplı) | Al/GFRP pim söz konusu değil | 0 |
| Kaplama | çelik: Z275 → **ZM310** (Zn-Mg; aşınma/kesik kenar daha iyi, bellekten); Al: sert anodize (teleskop) / toz boya (renk kodu) | korozyon + galling | — |

---

## 5. Bütün senaryolar (ünite kütlesi, hesaplı + TAHMİN bağlantı payı)

Bağlantı parçaları çelik kalır; Al boruda kaynak yerine cıvata/perçin/kenet için bağlantı kütlesine +%15 (TAHMİN). Başlık 3,84 + pençe 2,44 + pimler 0,88 sabit.

| Senaryo | Ünite (kg) | Zarf etkisi | Boru maliyeti (TAHMİN, kalıp hariç) | Artı | Eksi / risk |
|---|---|---|---|---|---|
| S0 çelik ref V2 rev B | **55,5** (CAD 55,3) | katlı 232×261×1117 = **67,6 L** (Emre, CAD) | 93 € | onaylı yönteme yakın, tedarik kolay | ağır |
| S0' çelik, mevcut paylar kullanıldı | 51,3 | yok | 85 € | malzeme değişmeden −4,2 kg | bacak ayrı boru seti (parça çeşidi +3), paylar sıfıra iner |
| S1 S550GD tüm borular | 53,1 | yok | 107 € | aynı süreç | sınıf 3 sınırı → dikme ağırlaşır; **önerilmez** |
| **A: Al bacak + kol, çelik X + dikme** | **46,4** | bacak □60: x +≈10 → ≈ 70,6 L (+%4, TAHMİN) | 92 € | X ve dikme rev B aynen, kaynaklı detaylar değişmez; 2 Al profil ailesi | bacak darbe ezilmesi; çelik–Al pim yalıtımı; Al kalıp |
| **B: Al X + bacak + kol, çelik dikme** | **40,8** | X □66: iki X katmanı x'te yan yana → x +32 → ≈ **77 L (+%14)** (Emre) | 100 € | −14,5 kg; dikme ve köşe detayları korunur | katlı kesit büyür; X kulak çatal açıklığı 52 → yeniden; X burçları; 3 Al profil ailesi |
| C: tam Al 6082 (dikme kaynaksız) | 37,4 | dikme □84 ile x, y +14 → ≈ **85 L (+%26)** (Emre) | 124 € | en hafif | rev B dikme detaylarının hepsi yeniden; köşe başlığı/forklift darbesi Al'de; en büyük zarf |
| C': tam Al, dikme kaynaklı (HAZ) | 39,4 | dikme □82 → ≈ 84 L (TAHMİN) | 132 € | kaynaklı imalat korunur | HAZ + yorulma riski en yüksek |
| (her senaryoya) S700MC pençe + başlık | −1,1 (TAHMİN) | yok | + | | S700MC kaplama zinciri |

**12 kg hedefi:** malzemeyle ulaşılamaz (en iyi 37 kg = 3,1×). Kalan fark yük sınıfı (LC-K forklift yükleri), kademe sayısı ve topoloji kararlarıyla kapanır (vardiya notu madde 2 yol haritası).

---

## 6. Teleskop boşluğu R-11 (0,02 mm) — malzeme görüşü (3 gecedir açık soru)

- Z275 = 275 g/m² iki yüz toplam → yüz başına ≈ 20 µm (EN 10346, bellekten). Sendzimir şeritten borunun iç yüzü de kaplı → boşluğun her iki tarafında 2 × 20 µm, çapta **−0,08 mm**. Emre zincirindeki 0,02 mm minimum bu kaybı içeriyor (entegrasyon 2026-12-02).
- 0,02 mm çap boşluğu çinko–çinko kaymada **kabul edilemez**: kir, beyaz pas (yoğuşmalı soğuk depo) ve buzlanma tek başına boşluğu kapatır; çinko yumuşak, kayma altında yapışma/sıvanma (galling) yapar.
- Öneri (sıra ile): (1) iç boru nominal dışını 0,5 mm küçült (□65 → □64,5; kademe 5,0 → 5,5) → min çap boşluğu ≈ 0,5 mm, maks ≈ 2,4 mm (kusur/oynama Deniz kontrol eder, §13.8 δ_max); (2) iç boru üst ucuna + dış boru alt ucuna **POM/UHMW-PE kayar pabuç** (et 1,0, TAHMİN) → çinko–çinko teması kalkar, boşluk pabuçla belirlenir, oynama azalır; (3) Z275 → ZM310 (Zn-Mg kaplama daha sert, aşınma ve kesik kenar korozyonu daha iyi; bellekten, tedarikçi verisiyle doğrulanmalı); (4) dikmede drenaj deliği (taban plakasında Ø8 var) ve test T-14.6/5 kayma testi −25 °C + ıslak.
- Seçmeli eşleştirme önermem (seri imalatta yedek parça değişebilirliğini bozar).
Boyut kararı Kerem'in (arayüz I-01), etki kontrolü Deniz'in.

---

## 7. Sami'ye sunulacak karar

**Soru:** Kompaktlıktan (katlı kesit) ne kadar verilerek kütle kazanılsın?
1. **A (önerim, düşük risk):** Al 6082 bacak + yatay kol; X ve dikme çelik. 55 → **≈ 46 kg** (−9 kg), katlı hacim ≈ +%4. Dikme ve köşe çizimleri değişmez; bacak □60 ve bacak kulak çatalı 52 → ≥ 62.
2. **B (hafiflik önce):** Al X + bacak + kol, dikme çelik. **≈ 41 kg** (−14,5 kg), katlı hacim 67,6 → ≈ 77 L (+%14). X kulakları/BK-05 yeniden tasarım ya da X ucuna çelik uç parçası (cıvatalı, yalıtımlı).
3. C tam Al (≈ 37 kg, ≈ 85 L) **önermem**: dikme rev B kaynaklı detaylarının hepsi yeniden, HAZ ve yorulma riski, maliyet en yüksek.
Elenen: GFRP (rijitlik/pim/darbe), 7xxx (SCC, kaynak), S550/S700 boru (sınıf 3 sınırı nedeniyle aynı zarfta kazanç yok).

Karar öncesi doğrulanması gerekenler:
- Deniz: seçilen senaryoyla çerçeve yeniden koşusu (Al'de bacak E·I %56'ya iniyor → kuvvet dağılımı ve λ_cr,sis değişir); eleman kriter tablosu.
- Emre (ofiste cevapladı, TAHMİN): katlı zarf 67,6 L → A ≈ 70,6 L, B ≈ 77 L, C ≈ 85 L; y ve z boyları kesitten etkilenmez. X □66 için kulak çatalı iç açıklığı 52 → ≥ 68 (kulak/BK-05 kutusu +16, kaçıklık momenti artar) ya da uca □50 eşdeğeri uç parçası; Al ucu yassılatma önerilmez (çatlak + HAZ) — malzeme görüşüm de aynı.
- Ayşe: EN 1999-1-1 değerlerinin (Tablo 3.2b, 6.2, Ek D) metinden doğrulanması; ben bu ortamda standart metnini okuyamadım.
- Test: Al bacak alt kademesine forklift sürtme/çarpma (ezik) testi; Al–çelik pim yatağı servis testi (P10); kayar pabuçlu teleskop −25 °C kayma testi.
- Para harcanmaz: ekstrüzyon kalıbı, numune ve fiyat talebi Sami'ye öneri olarak (CLAUDE.md kural 3).

## Kaynaklar
EN 10346 (sürekli daldırma kaplı çelik yassı mamul), EN 10149-2 (termomekanik haddelenmiş yüksek mukavemetli çelik), EN 1993-1-1 / 1-3 / 1-8 / 1-9 / 1-12, EN 1999-1-1 (Tablo 3.2b, 6.2, Ek D) / 1-3, EN 755-2, EN 13706-3, CEN/TS 19101, EN ISO 9223, EN ISO 12944-2, EN ISO 10683. **Bu ortamda hiçbir standart metni açılamadı; değerler bellekten aktarıldı ve "bellekten / DOĞRULANMADI" işaretli.** Proje içi: `analiz/sonuclar/v13_ozet.md`, `analiz/sonuclar/revB_detay.md`, `docs/rapor-2026-12-04.md`, `docs/entegrasyon/2026-12-02.md`.
