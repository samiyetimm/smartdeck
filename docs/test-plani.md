# Prototip Test Planı — SmartDeck V2 (v1.3 bazı)

| Alan | Değer |
|---|---|
| Sahibi | Ayşe Koç (kalite-test) |
| Sürüm | t1.1 — 2026-12-04 (T-09/T-10 şartname v1.5 §16'ya göre, yeni T-15; `docs/denetim-2026-12-04.md`). t1.0 — 2026-12-02 ilk sürüm |
| Durum | **ÖNERİ.** Test yaptırmak, kuruluşa başvurmak, para harcamak Sami'nin kararıdır. Hesaplar fiziksel testin yerini tutmaz. |
| Numune | En az 3 set prototip (2 ünite/set): set 1 statik + fonksiyon, set 2 dinamik/düşürme, set 3 darbe/kaza (yıkıcı). Rev B (□70/□65, Ø16 dikme pimi, manşonlu kulak) üzerinden. |
| Ölçüm altyapısı (TAHMİN) | 4 ayak altı yük hücresi (≥ 20 kN), dikme ve kolda strain gauge (≥ 8 kanal, ≥ 2 kHz), üst palete 3 eksenli ivmeölçer, yüksek hızlı video (≥ 240 fps, iniş hızı), komparatör (kalıcı ötelenme), pim çekme dinamometresi |

Genel kabul (aksi yazılmadıkça): göçme yok, üst palet düşmez, kalıcı tepe ötelenmesi ≤ H/500, pimler ≤ 200 N el kuvvetiyle sökülür (TAHMİN; ergonomi Zeynep), gözle çatlak yok, kaynak dikişlerinde penetrant ile çatlak yok.

## 1. Test listesi

| No | Test | Düzenek ve yük | Ölçüm | Kabul | Doğruladığı hesap |
|---|---|---|---|---|---|
| T-01 | Statik düşey yük (kat) | Tam sistem, H1000 / H1375 / H1750; üst palete 1,0 × izinli yük (750 kg), sonra 2,0 × (1500 kg), merkez ve e_x 200 / e_y 133 | Ayak kuvvetleri, dikme ve kol gerinimi, sehim | 1,0×: kalıcı şekil değiştirme yok; 2,0×: göçme yok (S_y ≥ 2,0) | LC1, LC6, S_y |
| T-02 | Burkulma rezervi | T-01 düzeneği, H1750, yük kademeli artırılır (en çok 3,0 × 750 kg = 2250 kg, güvenlik bölgesinde) | Yük–yanal sehim (Southwell) | Doğrusal olmayanlık başlangıcı ≥ 3,0 × izinli yük | S_b, λ_cr, §13 teleskop kırığı |
| T-03 | Devrilme / eğik düzlem | Yüklü istif, eğik düzlem ya da yatay çekme; EUMOS 40509 yöntemine **uyarlanmış** (uygulanabilirlik DOĞRULANMADI) | Devrilme açısı/ivmesi | Hesapla (0,12–0,17 g serbest istif) karşılaştırma; kabul değil, doğrulama | `devrilme.py`, LC-T |
| T-04 | Form kilitli yol testi (LC-F1) | Dorse, form kilitli 2 sıra istif, normal sürüş + fren; aparatta gerinim | Aparattan geçen yatay kuvvet payı (a_F eşdeğeri) | a_F,ölç ≤ 0,25 g (tasarım bazı) | LC-F1, LC-F2 |
| T-05 | Direk teması (LC-F3) | Tek dikmeye z = 400 / H/2 / H'de 1,84 kN yatay, sonra 2 × 1,84 kN | Kalıcı ötelenme, pim sökülebilirliği | 1,84 kN: elastik; 3,68 kN: göçme yok | LC-F3 (dikme 70 kararı) |
| T-06 | Soğuk ortam | T-01 1,0× ve T-14.1 fonksiyon testi −25 °C (iklim odası), pim/yay/kilit | Kilit kuvveti, yay geri dönüşü | Kilit fonksiyonu kaybı yok | Malzeme (Elif), yay |
| T-07 | Kurulum çevrimi / yorulma | 2000 kurulum–söküm çevrimi (5 yıl × 400, TAHMİN); her 250 çevrimde teleskop sürtünme kuvveti ve pim kuvveti | Teleskop kayma kuvveti, aşınma, galvaniz hasarı | Sıkışma yok; kayma kuvveti ≤ 150 N (TAHMİN); pim ≤ 200 N | Tolerans zinciri (denetim Ç-3), I-01 |
| T-08 | Forklift darbesi (LC-K1a / K1c) | (a) statik: z ≤ 400'de 2,5 kN ve 5,0 kN yatay itme, boş ve yüklü; (b) sarkaç darbe 180–225 J, z 400 (set 3) | Kalıcı şekil, devrilme, üst palet | (a) 2,5 kN elastik, 5,0 kN göçme yok; (b) göçme yok, üst palet düşmez | LC-K1a, LC-K1c |
| T-09 | Kulak–boru yüzü 1:1 (= T-14.6/6, şartname §16.2) | (a) SD-BK-03-2 X kulağı manşonlu □70×2 numunede, y yönü (θ 38,4°) çekme; (b) SD-BK-05 kutu–manşon +x yüzü, kol-2 pim noktasından moment çifti. Numune halka sacının et kalınlığı ölçülür, en ince numune raporlanır. ≥ 3 numune/tip | Göçme yükü, yük–yer değiştirme, halka yüz şekil değiştirmesi (komparatör) | (a) F_göçme ≥ 2 × 9,75 kN = 19,5 kN; (b) ≥ 2 × 5,4 kN eşdeğer çekme; kalıcı yüz çökmesi 1,0×'te yok | revB_detay X yüzü / BK-05 +x (el hesabı 2,15 / 2,17; tutarlı b0/t ile 2,05 / 2,07, denetim 12-04 Ç-2/Ç-3), Tablo 7.13 geçerliliği. Geçmezse rev C halka z 3 + taban kaynağı |
| T-10 | Pençe çekme (= T-14.6/7, şartname §16.1) | Pençe gerçek EUR palet köşesinde (EN 13698-1; ≥ 3 yeni + ≥ 3 kullanılmış), düşey çekme | Kopma / sıyrılma yükü, çivi sökülmesi | 19,2 kN'da (2 × 9,58) kalıcı şekil değiştirme yok; göçme ≥ 38,4 kN ya da ölçülen değerle §14.5-4 yeniden | LC-K4 kalkma (rev B, kaçıklık dahil), LC-K5 |
| T-11 | Forklift çarpma kuvveti (saha) | Depoda 3 operatör, olağan manevralar; yük hücreli dikme maketi z ≤ 400 | Tepe kuvveti dağılımı | 2,5 kN emsalinin (EN 15512 emsali, uygulanmaz) saha karşılığı | LC-K1a, K1b değerleri |
| T-12 | Başlık sürtme / itme (saha + lab) | (a) Lab: galvaniz Z275 – ahşap palet μ, kuru / ıslak / buzlu, EN 12195-1 Ek B yöntemi (DOĞRULANMADI); (b) Saha: yük hücreli köşe başlığı maketi, operatör paleti başlığa değerek indirir / çatalı çeker | μ; tepe yatay kuvvet | 3,7 kN zarfının ölçülen % 95 değerini kapsayıp kapsamadığı | LC-K4 (kütleyi en çok belirleyen TAHMİN) |
| T-13 | Eğik bırakma (LC-K2) | Saha videosu + yük hücreleri: ilk temas kenarı ve yük payı; lab: tek kola 11 kN ve 22 kN | Kol başına tepe kuvveti | 11 kN elastik, 22 kN göçme yok | LC-K2, K2b, K2c |
| T-14.1 | Pençe–dikme sıra kilidi (poka-yoke) | §2 | §2 | §2 | LC-K5 |
| T-14.6 | Oturtma / düşürme | §3 | §3 | §3 | LC-K3a φ_K, LC-K3b |
| T-15 | Kaynak sonrası teleskop kabulü (her prototip dikme grubu) | Kaynaklı SD-DA-00/DB-00 dış borusundan tam boy □65,3 geçer mastarı; iç boru H1000 ↔ H1750 elle kaydırma, dinamometre | Mastar geçer/geçmez, kayma kuvveti, doğrusallık (mm/1000) | Mastar tam boy geçer; kayma ≤ 150 N (TAHMİN) | Teleskop tolerans zinciri (denetim 12-04 Ç-1: doğrusallık + kaynak çarpılması zincirde yok) |

## 2. T-14.1 Sıra kilidi
Tanım (v1.4 önerisi, Kerem): pençe kilitli değilken iç boru H1000'den kalkamaz; pençe ancak B köşedeyken kilitlenir.
- **Düzenek:** tek ünite alt palet üzerinde, pençe açık; iç boruya yukarı çekme kuvveti uygulayan dinamometre.
- **Deneme:** (a) 3 operatör (1'i ürünü ilk kez gören) × 20 deneme, talimatsız kurulum; (b) kasıtlı zorlama: iç boruya 2 × operatör kuvveti = 500 N (TAHMİN) yukarı + 100 N yanal; kilide tornavida/çatal ucu ile zorlama; (c) kirli ortam (kum, buz) ve −25 °C (T-06 ile); (d) T-07 çevriminde her 250 çevrimde tekrar.
- **Ölçüm:** kilidin atlatılıp atlatılamadığı, kilit kuvveti, kilidin pençe kilitlendikten sonra açılma kuvveti.
- **Kabul:** **0 atlatma** (tüm denemeler); 500 N + 100 N'de kalıcı hasar yok; pençe kilitliyken kurulum adımı ek kuvvet istemez (≤ 50 N, TAHMİN); kilit durumu dışarıdan görünür (renk göstergesi, etiket okunabilirliği 1 m'den).
- Doğruladığı: LC-K5 (pençesiz M_stab/M_dev 0,03–0,64 < 1,5 → kurulum ancak kilitle güvenli).

## 3. T-14.6 Oturtma / düşürme (φ_K)
- **Amaç:** LC-K3a'da varsayılan φ_K = 3,65 (δ_eş 5 mm TAHMİN) değerini ölçmek. Hesapla çelik + ahşap φ 10,5 → ölçüm olmadan onay yok (`docs/denetim-2026-12-02.md` Y-1).
- **Düzenek:** Tam sistem (2 ünite + kollar, pençeli) alt EUR palet üzerinde, beton zemin; 4 ayak altında yük hücresi; her dikmede 2 strain gauge; yatay kol ortasında gerinim; üst palete ivmeölçer.
- **Yük tipleri:** (Y1) rijit: 750 kg beton/çelik blok palet üzerinde (en kötü); (Y2) tipik: 750 kg koli yükü streçli; (Y3) sıvı/kasa yükü (Can'ın pazar girdisine göre, isteğe bağlı).
- **Matris (set 2):** H1000 ve H1750 × Y1, Y2 × kontrollü düşüş h = 5, 10, 15 mm (vinç + çabuk açılır kanca, palet yatay) × 3 tekrar = 36 düşüş; ek: e_x = 200 eksantrik, h = 15, Y1, 3 tekrar; ek: gerçek forkliftle oturtma 10 tekrar (operatör "normal" ve "hızlı"), iniş hızı videodan.
- **Kaza (set 3, yıkıcı olabilir):** LC-K3b tek kenar düşmesi h = 50 mm (duyarlılık 100 mm), Y1, uzun ve kısa kenar, 2'şer tekrar.
- **Ölçüm:** φ_ölç = (Σ ayak tepe kuvveti) / (Σ ayak statik kuvveti); dikme/kol tepe gerinimi → gerilme; iniş hızı v; kalıcı ötelenme; pim sökme kuvveti.
- **Kabul:** h = 15 mm ve gerçek forklift oturtmada **φ_ölç (ortalama + 2σ) ≤ 3,65**; tepe gerilme ≤ f_y/2; kalıcı ötelenme ≤ H/500; pimler ≤ 200 N ile sökülür; çatlak yok. K3b: göçme yok, üst palet düşmez.
- **Aşılırsa:** elastomer ped (δ ≥ 5 mm) ile aynı matris tekrar; ped ayrıca −25 °C ve 1000 h sürünme testine girer. Ped de yetmezse LC-K3a φ_ölç ile yeniden boyutlandırma (Deniz satır E/F: ≈ 52 kg → ≥ 60 kg, TAHMİN).
- **Ayrıca ölçülecek:** gerçek forklift iniş hızı dağılımı (v 0,45–0,55 m/s TAHMİN'inin doğrulanması).

## 4. LC-K değerlerini ölçecek saha/lab testleri (özet)

| LC | Şartname değeri (TAHMİN) | Ölçen test | Yer | Ölçülen | Kütleye etkisi |
|---|---|---|---|---|---|
| LC-K1a | 2,5 kN, z ≤ 400 | T-11 (saha), T-08a (lab doğrulama) | Depo + lab | Çarpma tepe kuvveti dağılımı | Orta (pim P8 zarfı) |
| LC-K1b | 1,0 kN kol ortası | T-11 | Depo | Çatalla itme kuvveti | Yüksek (yatay kol 40×1,5) |
| LC-K2/K2b/K2c | %100 tek kol × 1,5 = 11 kN | T-13 | Depo + lab | İlk temas yük payı, darbe katsayısı | Orta |
| LC-K3a | φ_K 3,65 (h 15 mm) | T-14.6 | Lab + depo | φ_ölç, v | **Çok yüksek** (6,3 → ≈ 52 kg, 10,3 → ≥ 60 kg) |
| LC-K3b | h 50 mm, kaza | T-14.6 kaza | Lab | Göçme/düşme | Düşük (kaza) |
| LC-K4 | μ 0,5 × W = 3,7 kN tek başlık | T-12 | Lab (μ) + depo (kuvvet) | μ, tepe yatay kuvvet | **Çok yüksek** (satır C: 47 ↔ ≈ 35 kg) |
| LC-K5 | 0,3 kN tepe, 1 kN kol | T-14.1 + statik devrilme | Lab | Kurulumda tepe kuvveti, devrilme momenti | Pençe kapasitesi |
| LC-F1 | a_F 0,25 g | T-04 | Yol | Aparat payı | Düşük (belirleyici değil) |
| LC-F3 | 1,84 kN | T-05 + saha direk gözlemi | Lab + dorse | Direk kuvveti, temas yeri | Yüksek (dikme 70) |

Öncelik önerisi (maliyet/etki, TAHMİN): **T-12 ve T-14.6** (kütleyi belirleyen iki değer) → T-10 pençe → T-09 kulak → T-14.1 → diğerleri.
