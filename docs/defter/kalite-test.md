# Rapor Defteri — Ayşe Koç (Kalite, Test ve Sertifikasyon Mühendisi) · `kalite-test`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

## 2026-12-06 01:40 — SD-KL x4 + rev C x2 + SD-XC x3 sayfa denetimi, EN 1999 kontrolü, revD yöntem ön denetimi
- Görev: Selin Aydın — birikmiş SD-KL-01/02/11/12-13, SD-DK-02 rev C, SD-BK-03 rev C, SD-XC-00/01/02/03 denetimi; Elif'in EN 1999-1-1 değerleri; zaman kalırsa Deniz revD_H1750 yöntemi.
- Yaptıklarım:
  - 9 sayfa görsel incelendi; `resim_KL.py`, `resim_X.py` (SET_REV=B), `resim_revC.py`, `montaj_KL.py` kopyada koşuldu: PDF metinleri ve `cakisma_KL.json` birebir; 11 parça kütlesi json = antet. Ölçü zincirleri bağımsız: kol 1016/645/150/521/5 ✓, bacak L_B ve b2 ✓, X delik formülleri ✓, DK-02 el kütlesi 3,814 ✓.
  - Hükümler: 9 ŞARTLI, 1 RED (SD-KL-13), 0 GEÇER. Kritik: KL-2 düğüm plakası → t1,5 kol duvarı hesapsız; KL-3 dil → t3 uç plakası (a5 > 2,1) hesapsız; KL-4 dil–çatal nominal 0 boşluk; KL-5 KL-13 katlı deliği e1 11 < 15 (K-28); KL-1 a3/a2 t1,5 boruda. X seti ve DK-02 K-26/28/29 ile rev B/D zorunlu.
  - EN 1999-1-1 Tablo 3.2a/3.2b ve §3.2.5 ikincil kaynaktan (ДСТУ-Н Б EN 1999-1-1:2010 metni) okundu: Elif'in 6082/6061/7020 f_o, f_u, ρ_o,haz, E 70 000, ρ 2700 değerleri ✓. Eksik: ρ_u,haz, HAZ MIG t ≤ 15 koşulu, DT ↔ EP farkı. Tablo 6.2 ve Ek D doğrulanamadı.
  - revD_H1750: baz koşu revC ile birebir; Y-1 yatay kol yapay basınç sınıfı (N −50 N → 3,0 eşiği, oran 0,926) izinli() bisection'ını 0 kg'a kilitleyebilir. Yöntem ŞARTLI.
- Ürettiğim dosyalar: `docs/denetim-2026-12-06.md`, bu kayıt.
- Ofis görüşmeleri: Deniz'e SORU (KL-2/KL-3 hesap var mı) → Deniz: ikisi de HESAPSIZ, bu gece ana işten sonra el hesabı deneyecek; a5'in t3'e oturmadığını teyit etti. Deniz'e BİLGİ (Y-1, P8 ayrı şart) → Deniz: basınç sınıfını |N| < %1 N_pl göreli eşikle düzeltiyor, P8'i izin json'una ayrı şart yazıyor. Emre'ye BİLGİ (KL-1…8, RC-1…7, X-6…11, antet kuralı) → Emre (sonradan geldi, commit 4eb0d70): A2 uç plakası t3 → t8; A3 çatal 19 +0,5/0, düğüm pimi L33; A4 katlı 709, KL-13 katlı deliği plakaya 20 mm (tepe 871,5 ≤ 880 ✓, kendi kontrolüm 150 + 709 + 12,5); A1, B1–B3 ve B7 resim_KL rev B'de; B4–B6 rev D ve XC rev B'de, belki bu gece değil. Emre K-29 için X alt pimini y 92'den 100'e kaydırmış → Deniz'e BİLGİ verdim (revD EY_ALT 57 güncellenmeli, TAHMİN ≈ 65; KL-3 hesabı t8 ile yapılmalı). Bu değişikliklerin denetimi sonraki teslimde.
- EK (Deniz kaba el hesabı, TAHMİN): KL-3 t8 ile GEÇER (SF ≈ 5; benim tutucu tek yönlü kontrolüm ≈ 3,8 ✓). KL-2 düğüm → t1,5 duvar SF < 1,5 → **SD-KL-01 RED'e çekildi** (sayım 8 ŞARTLI / 2 RED). Yeni Y-5: X analizinde kademeler □50/45/40, model □50/44/38 → H1750 X α 2,70 RED (Deniz önerisi iç □38×3,0); bağımsız tekrar yapılmadı. Denetim dosyasına EK 1 eklendi.
- Varsayımlar / TAHMİN'ler: t8 sac kalınlık toleransı ±0,4 (KL-4); EN 10143 toleranslarının simetrik olduğu (RC-5) bellekten; EN 1999 Tablo 6.2 (22ε/18ε) ve TIG HAZ kuralı bellekten, DOĞRULANAMADI; EN 1999 değerleri resmî CEN metninden değil.
- Açık sorular ve riskler: KL-2/KL-3 hesapları (Deniz); R-21 buton kilidi hâlâ hesapsız; SD-PM-10 / Ø12 pim resmi yok; D-5 açık; BK-03 t3 −0/+0,2 tedarik edilebilirliği (Burak/Elif); `docs/standartlar.md` hâlâ yok; test planı t1.2 (bileşen testi KL-2/KL-3) yazılmadı.
- Sonraki adım: Emre rev B (KL-11/12/13, XC) ve DK-02 rev D sayfalarının denetimi; Deniz revD izinli yük tablosunun sayısal denetimi; test planı t1.2; standartlar analizi.

## 2026-12-04 01:30 — rev B dikme seti 8 sayfa denetimi + rev B el hesabı yöntem denetimi
- Görev: Selin Aydın — birikmiş rev B denetimi (SD-DA-00, SD-DB-00, SD-DK-01/02, SD-DA-01 rev B, SD-BK-03, SD-BK-03-1, SD-BK-05), revB_detay el hesaplarının örnekleme ile tekrarı, test planı güncellemesi.
- Yaptıklarım:
  - 8 sayfa 110 dpi görsel incelendi; resim_revB.py / resim_revB_DB.py / montaj_revB.py / revB_cerceve.py 1750 52 repo kopyasında koşuldu: PDF metinleri ve json'lar birebir; model kütleleri antetlerle aynı (6,207 / 6,314 kg; BOM farkı < %0,1). BK-05 16 temas çifti ek çakışma koşusu: girişim 0.
  - El hesabı: X yüzü 2,15 ve BK-05 +x 2,17 bağımsız olarak birebir (Fn 3,03 / Ft 3,82 kN, N_Rk 11,71 kN, P_çek 5,40 kN); P8 formülü ve koşum birebir 1,109.
  - Hükümler: RED yok; 8 sayfa ŞARTLI (SD-DA-01, SD-BK-03-1 hafif). Yöntem ŞARTLI.
  - Ana bulgular: Ç-1 teleskop zinciri doğrusallığı içermiyor (H1000 etkin min −0,91 mm; kayma ≈ 0,3–0,6 kN TAHMİN); Ç-2 halka b0 73 → 76; Ç-3 et kalınlığı toleransı hesapta yok (tutarlı kural ile X yüzü 2,05 / 2,07, sac toleransıyla ≈ 1,97); D-3 BK-05 notunda eski moment değerleri; D-4 kaynak a3 (hesap a2, > 0,7·t); D-5 L bacak 73 ±0,5 halka kapanmasına uymuyor.
  - Test planı t1.1: T-09 = T-14.6/6 kapsamı, T-10 = T-14.6/7 19,2 / 38,4 kN, yeni T-15 kaynak sonrası mastar + kayma.
- Ürettiğim dosyalar: `docs/denetim-2026-12-04.md`, `docs/test-plani.md` (t1.1), bu kayıt.
- Ofis görüşmeleri: Emre'ye D-1…D-6 + antet kuralı (BİLGİ) → Emre: önce SD-DK-03 + X, süre kalırsa D-1/D-2/D-3/D-6 metin düzeltmeleri; D-4/D-5 Kerem KARAR'ından sonra; antet kuralını uygulayacak. Kerem'e K-1…K-4 (BİLGİ) + K-3 düzeltme mesajı (halka sac, boru ±%10 değil; X yüzü 1,9 değil 2,05/1,97). Kerem cevabı bu kayıt anında gelmedi.
- Varsayımlar / TAHMİN'ler: EN 1993-1-3 §3.2.4(3) t_cor kuralı ve EN 10143 sac toleransı (−0,20) hafızadan, DOĞRULANMADI; kayma kuvveti tahmini (μ 0,3, basit kiriş rijitliği) TAHMİN.
- Açık sorular ve riskler: Ç-3 X kulak yüzü payı %2–3 (test 6 ya da rev C halka z 3 öne alınmalı mı — Kerem); Ç-1 teleskop sıkışma riski; SD-DK-03 / X resimleri bu gece denetlenmedi; `docs/standartlar.md` hâlâ yok.
- EK (Kerem KARAR + SD-DK-03): Kerem K-1 (b), K-2 b0 76, K-3 + R-15 (X yüzü ≈ 1,77 RED → rev C öne), K-4 kabul. Benim R-15 kontrolüm 1,157 / 1,116 ✓; yan etkiler: X pim P10 ≈ 0,95, BK-05 +x ≈ 1,83 (TAHMİN). Sayım düzeltmesi 8 ŞARTLI / 0 GEÇER. SD-DK-03A/B (5 s.) denetlendi: ikisi ŞARTLI; E-1 R-17 kovan yüzü hesapsız (M-1 moduna benzer, kritik), E-2 dış çıkıntı 8 + tolerans > 8, E-3 S355MC kaplama, E-4 a1,5 > 0,7·2, E-5 SD-DK-02 rev C resmi yok. Script tekrarı ✓, çakışma 182/0 ✓. SD-XC (X kolu) → sonraki gece.
- EK 2: DK-03 düzeltmeleri (E-2/3/4/6) PDF'te doğrulandı, antet "denetlendi (şartlı)" doğru. SD-XC ön denetim: XC-01 ve XC-00 ŞARTLI, XC-02/03 taslak; X-4 kesişim aralığı 2 mm < tolerans toplamı (temas beklenir), X-1 a2 > 0,7·2,5, X-2 moment R-15 ile güncellenmeli.
- Sonraki adım: Emre'nin düzelttiği PDF'lerin yeniden kontrolü ("denetlendi" ataması); SD-XC X kolu denetimi; R-17 / R-15 Deniz koşumlarının denetimi; standartlar analizi.

## 2026-12-02 01:10 — 7 çizim + v1.3 yöntem denetimi, test planı t1.0
- Görev: Selin Aydın — 7 çizimin (SD-DK-01, SD-DK-02, SD-DA-00, SD-DB-00, SD-AY-01 rev B, SD-DA-01, SD-BK-02) standart A/B/C denetimi; v1.3 yöntem denetimi; test planı (T-14.1, T-14.6, LC-K ölçümleri).
- Yaptıklarım:
  - 9 PDF sayfasının metni çıkarıldı; SD-DB-00 s.1, SD-BK-02 s.6 ve `SD-DB-00_detay_pim.png` görsel incelendi. SD-BK-02.py ve SD-DB-00.py koşuldu (0,0475 / 3,8975 kg, el hesabıyla ✓).
  - `v13_tam.py V2_v13_D70 1750` ve `v13_detay.py V2_v13_D70` kopyada koşuldu: repo sonuçlarıyla birebir aynı. α 2,257, S_b 3,465, λ 8,066, Rz −9174 N.
  - El hesabı: kalkma 3,7·1,81/0,73 = 9,17 kN (birebir) → pençe ≥ 18,3 kN ✓; φ_K 1+√7 = 3,65 ✓; kol basit kiriş α ≈ 2,7 brüt (script 2,26 tutucu); F3 basit kiriş α ≈ 5,5 (script 3,46 tutucu); kulak kaynağı 1,61 ve ezilme 4,37 ✓.
  - Hükümler: çizimler ŞARTLI (Kerem KARAR sonrası 5 çizim + 2 taslak), yöntem ŞARTLI, V2 v1.3 tasarım RED (detay).
  - Ana bulgular: φ_K 3,65 varsayım (T-14.6 olmadan onay yok); LC-K4 3,7 kN fiziksel üst sınır değil; teleskop tolerans zinciri eksik/çelişkili (min boşluk 0,10); BOM içerik hataları (+0,5…0,7 kg); Tablo 7.13 geçerlilik (□70×2 sınıf 3, TAHMİN); pim yayı modelde yok.
- Ürettiğim dosyalar: `docs/denetim-2026-12-02.md`, `docs/test-plani.md` (t1.0, ilk sürüm), bu kayıt.
- Ofis görüşmeleri: Kerem'e 11 bulgu (BİLGİ) → Kerem KARAR: v1.4 §15.3 T-14.6 planım aynen, §15.5 metin düzeltmeleri, R-8 köşe x ≤ 210, SD-DA-00/DB-00 rev A taslağa düştü (7 → 5), tolerans zinciri rev B'de (EN 10305-5, Z275 −0,08, doğrusallık ≤ 0,5/1000). Emre'ye rev B'ye taşınacak 5 çizim bulgusu (BİLGİ).
- Varsayımlar / TAHMİN'ler: EN 1993-1-8 Tablo 7.13 / 1-1 Tablo 5.2 sınırları hafızadan (DOĞRULANMADI); test kabul değerleri (pim ≤ 200 N, kayma ≤ 150 N, 500 N zorlama, 2000 çevrim) TAHMİN.
- Açık sorular ve riskler: Deniz'e 4 soru (denetim §2.3: BOM boy 950, ek parça 3,98 ↔ 4,43, Tablo 7.13 geçerlilik, F3 fark kaynağı). Rev B (SD-DK-01/02 rev B, SD-BK-03/04/05) denetlenmedi → denetim bekliyor. Standart uygulanabilirlik analizi (`docs/standartlar.md`) henüz yok.
- Sonraki adım: rev B denetimi (önce SD-DK-01/02 rev B, SD-BK-03); `docs/standartlar.md`; test planına T-14.1 mekanizması belli olunca ayrıntı.
