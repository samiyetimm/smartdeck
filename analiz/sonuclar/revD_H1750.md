# Rev D: H1750 / 250 kg en hafif kombinasyon + izinli yük — Deniz Arslan, 2026-12-06

**Yöntem:** çerçeve modeli (`analiz/cerceve.py`, v13 tam LC kümesi, R-15 gerçek pim geometrisi, t_cor §17.1). **LC-K4 OLASI** (Sami 2026-12-05), yani S_b ≥ 3,0. FEA yok (Gmsh/CalculiX kurulu değil), detaylar el hesabı: **FEA / test bekliyor**.
**Script:** `analiz/revD_H1750.py` (`kos <H> <M> <eyÜstA> <eyAlt> 1 12`, env `SMARTDECK_EYB` B tepesi, `_XTK` X kademe t, `_DK` dikme b_k:t_k, `_XBK=0` eski X ölçüsü). Tanı: `analiz/revD_tani.py`, dil burkulması: `analiz/revD_dil_ncr.py`. Sonuçlar: `analiz/sonuclar/revD/*.json` (eski/yardımcı taramalar `revD/tarama_eski/`).
**Baz doğrulama:** rev C girdileriyle (750 kg, Ø10, e_y 57/57) S_b 2,242, P8 0,943: revC_R15 ile birebir aynı (Ayşe de kontrol etti).

## 0. Bu gece bulunan iki model hatası (ikisi de güvensiz taraftaydı / sonucu bozuyordu)
1. **X ve bacak kademeleri analizde □50/45/40 alınmıştı** (geometri.kesitler `b0 − 5k`), gerçek ölçü **□50/44/38** (a1.9 S-1, adım 6). İç kademenin I'sı %15 fazla sayılıyordu. Gerçek ölçüyle H1750'de X α 3,02 → **2,70 (RED)**. Bu hata 12-04'ten beri tüm X sonuçlarında var (rev C X α 3,16 de dahil). revD scriptinde düzeltildi (`b_k`). **Kerem / Emre: X sonuçları bu tarihten önce iyimser.**
2. **Basınç sınıfı mutlak eşikti** (N < −1 N → hedef 3,0). Yatay kol (N −50 N, saf eğilme) 2,78/3,0 = 0,93 sayılıyordu ve izinli yük her H'de 0 çıkıyordu (Ayşe bulgusu). revD: |N| < %1 N_pl ise eğilme üyesi (hedef 2,0) → kol 2,79/2,0 = 1,39. **Not:** bu eşik KARAR değildir. Kerem onaylamalı. Sınıflamaya duyarlı tek durum: paket A H1750 M = 0 (aşağıda).

## 1. H1750, M_UST 250 kg, K-26 (iç □64,5×2,5) + K-28 (Ø12) + K-29: kombinasyon taraması
Kaçıklık: üst X pimi e_y (A tepesi / B tepesi), alt X pimi e_y. Kol-2 e_x 55 sabit (Emre: kesişimde iki □50 → en az 55).
| # | Kombinasyon | X ölçüsü | Dikme S_b (belirleyici) | X α | min oran_guv | P8 X kademe Ø12 / dikme Ø16 | Kütle farkı / ünite (rev C'ye göre, TAHMİN) | Hüküm |
|---|---|---|---|---|---|---|---|---|
| 0 | Rev C (57/57/57), 750 kg, Ø10 | 50/45/40 | 2,24 (A2) | 3,16 | 0,75 | 0,943 / 1,08 | 0 | RED |
| 1 | K-26+Ø12, üst 57, alt 65 | 50/45/40 | 2,72 (A2) | 2,98 | 0,905 | 1,11 / 1,19 | +1,95 | RED |
| 2 | + D-1 (üst 51/51), alt 65 | 50/45/40 | 2,76 (**B2 alt**) | 2,98 | 0,919 | 1,11 / 1,19 | +1,9 | RED |
| 3 | + D-1/D-3 (A 42, B 51), alt 65 | 50/45/40 | 2,77 (B2 alt) | 2,98 | 0,922 | 1,11 / 1,19 | +1,95 | RED |
| 4 | + D-2/D-3 (A 42, B 25), alt 65 | 50/45/40 | 2,77 (B2 alt) | 2,97 | 0,922 | 1,11 / 1,19 | +2,45 | RED, D-2 faydasız |
| 5 | Kombinasyon 3, **gerçek X** | **50/44/38** | 2,77 (B2 alt) | **2,67** | 0,89 | 1,11 / 1,19 | +1,95 | RED |
| 6 | Kombinasyon 3, gerçek X, alt 57 (kaçık burç ya da alt dil) | 50/44/38 | 3,16 (A1) | 2,70 | 0,90 | 1,12 / 1,21 | +1,95 | RED (X) |
| 7 | 5 + **X iç kademe □38×3,0** | 50/44/38×(2,5/2,5/3,0) | 2,77 (B2 alt) | 3,015 | 0,922 | 1,11 / 1,19 | +2,7 | RED (dikme alt) |
| 8 | 6 + □38×3,0 (alt 57) | 〃 | 3,16 | 3,05 | 1,017* | 1,12 / 1,21 | +2,7 | Model GEÇER; alt 57 uygulanamıyor (aşağıda) |
| **9 = B** | 7 + **dış dikme □70×2,5 + iç □63,5×2,5** (alt 65, Emre'nin rev D geometrisi) | 〃 | **3,12** (A2) | **3,015** | **1,005** | 1,11 / **1,49** | **+4,4** (≈ 57,3 → 59,8 kg CAD bazı +2,5) | **GEÇER** |
*Kombinasyon 8'de oran_tum 0,942: X UÇ pimi Ø10, P8 servis (model boru duvarı t2,5 sayıyor). □38×3 uçta el hesabı 0,942·2,80/2,33 = **1,13**, dil t8 uçta **1,64** → GEÇER (§3).

**Kaçıklık duyarlılığı (eski X, alt 57, bilgi):** üst e_y 57 → 2,76; 30 → oran 1,01; 20 → 0,99; 0 → 0,84 (A2 M 0,86 kN·m). **0 en iyi değil**: K4'ün tepe momentiyle kaçıklık momenti zıt işaretli. Optimum yaklaşık 30. Emre'ye göre e_y < 51 (B) / 42 (A) geometrik olarak alınamıyor, D-2 ise 25.

**Asıl bulgu:** alt e_y 57 → 65 (K-29 ortalı burç, Emre çözümü) belirleyici yeri **B dikmesinin alt ucuna** taşıyor: z 50–150, N −1,8 kN, M 0,98 kN·m (e_x 55 + e_y 65, mafsallı taban → moment dikmeye çıkıyor). Üst pim seçenekleri (D-1/D-2/D-3) bunu değiştirmiyor (2,76–2,78). Dikme iç borusu t3 de değiştirmiyor (2,78; kesit dış boruda). Dış boru t2,5 yapılınca çözülüyor (B2 → A2 tepe 3,14).

**Alternatifler (değerlendirildi, önerilmiyor):**
- *Alt e_y 57, kaçık burç (8 mm):* X'e 10,4 kN × 8 = 83 N·m → X α 3,05 × (0,90–0,95) ≈ 2,75–2,90 RED (R-18 oranı).
- *Alt X dili L 150 (Emre, e_y 54):* X zayıf eksen Ncr (pim-pim, çatal tutması yok, TAHMİN) t8 −%58, t10 −%28, t12 −%9 → X payı 3,05 olduğundan t12'de bile ≈ 2,9 RED (TAHMİN). FEA ya da test olmadan önerilmez. Dil kısaltılırsa (≤ 60 mm) yeniden bakılabilir.
- *Dış □70×2,5 + iç □64,5×2,5:* teleskop boşluğu 0,5 nom. (Elif R-11 alt sınırı) → RED. Bu yüzden iç boru **□63,5×2,5** (dış 70×2,5 deliği 65 → nom 1,5, min ≈ 0,5; K-26 ile aynı mantık).

## 2. Önerilen kombinasyon B ve izinli yük (bisection, 25 kg ızgara; şart: oran_guv ≥ 1, kaza ≥ 1, kademe pimleri P8–P10 ≥ 1)
**Paket B:** K-26' (dış SD-DK-01 □70×**2,5**, iç SD-DK-02 □**63,5**×2,5), K-28 Ø12, X iç kademe **□38×3,0**, X üst ucu D-1 (B e_y 51) + D-3 (A e_y 42, e_x 55), alt e_y 65 (K-29 ortalı).
| H | Denenen M (kg) | Dikme S_b | X α | Bacak α | Kol α (eğilme) | λ_sis | Kaza | P8 X kad. / dikme | X uç P8 (model → el) | Kalkma Rz (kN) | **İzinli** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1000 | 750 | 5,08 | 5,85 | 7,62 | 2,81 | 36,0 | 2,38 | 1,44 / 1,56 | 1,20 | −6,14 | **750** |
| 1125–1250 | — (monoton: 1000 ile 1375 arası) | > 4,28 | > 4,30 | | | | | | | | **750** (ara değer) |
| 1375 | 750 | 4,28 | 4,30 | 5,94 | 2,81 | 14,8 | 2,13 | 1,28 / 1,48 | 1,06 | −7,30 | **750** |
| 1500 | 750 | 3,83 | 3,83 | 5,37 | 2,80 | 11,4 | 2,05 | 1,23 / 1,44 | 1,03 | −7,93 | **750** |
| 1625 | 750 | 3,39 | 3,39 | 4,85 | 2,79 | 9,0 | 1,98 | 1,18 / 1,41 | 0,99 → 1,19 | −8,57 | **750** |
| 1750 | 250 / 375 / 500 / 625 / 750 | 3,12 / 3,10 / 3,07 / 3,05 / 3,03 | 3,015 … 3,011 | 4,69 … 4,39 | 2,79 | 7,2 | 1,86 | 1,11 / 1,49 … 1,34 | 0,93 → 1,12 | −9,21 | **750 (model)**; payı %0,4 |
- **H1750'de X α yükten bağımsız (3,011–3,015):** belirleyici durum LC-K4 (3,7 kN, kütleden bağımsız). Yük düşürmek X payını artırmıyor. 250 kg etiketi dikmeye %4 pay bırakıyor (3,12), X'e bırakmıyor.
- **Etiket önerisi (paket B):** H1000–H1625 **750 kg**; H1750 **250 kg** (Sami kararı korunur; model 750 kg'ı da geçiriyor, ama X payı %0,4 ve dikme %1 ile; FEA ve test 5 olmadan 750 önerilmez).
- **Paket A** (B'nin dış boru t2,0 / iç □64,5 hali, +2,7 kg): H1500 750 GEÇER (oran_guv 1,07, B2 alt 3,22); H1625 750 RED (B2 alt 2,90); H1750 250 RED (0,922); H1750 0 kg GEÇER (1,005; B2 alt eğilme sayılırsa, sınıflamaya duyarlı). Sami'nin H1750 250 kg kararını **sağlamaz**. Paket A için H1625 bisection yapılmadı.

## 3. Detay el hesapları (TAHMİN, FEA/test bekliyor)
- X uç pimi Ø10, servis P8 (F_ser 10,39 kN): boru duvarı □38×2,5 t_cor 2,33 → 0,93 RED; **□38×3,0 (2,80) → 1,12**; dil t8 tek düzlem → 0,6·8·10·355/10 390 = **1,64**; alt uçta burç (≥ 50 mm yatak) → GEÇER. Uç pim bölgesi □38×3 ya da dil olmalı.
- Dil burkulması (Emre'nin alt dil önerisi): §1.
- Ayşe SORU (KL düğümü, kaba): KL-13 uç plakası t8 → plaka eğilmesi ≈ 5, a1,7 çevre kaynağı ≈ 4,5 → GEÇER. **KL-01-3** t4 düğüm plakası → □40×1,5 kol alt duvarı: bacak kuvvetinin kol yönündeki bileşeni ≈ 2,5 kN × 40 = 100 N·m, kuvvet çifti ≈ 3,7 kN. t1,5 duvarın akma çizgisi kapasitesi ≈ 2,6 kN → SF < 1,5 **RED ADAYI**. a3 kaynak t1,5'e oturmaz. Öneri: kolu saran manşon (t2 × 60) ya da düğüm pimi kaçıklığı ≤ 15 mm.

## 4. Hüküm
- **RED:** rev C ve paket A (K-26 + Ø12 + D-1/D-3 + K-29) H1750 / 250 kg'da: B dikmesinin alt ucu 2,77 (e_y 65). Gerçek X ölçüsüyle X 2,67.
- **GEÇER (model):** **paket B**, H1750 250 kg: S_b 3,12, X 3,015, λ 7,2, kaza 1,86, pimler ≥ 1,11 (uç □38×3 ile). H1000–H1625 750 kg.
- Kütle: paket B ≈ **+4,4 kg/ünite** rev C'ye göre (K-26 1,82 + dış t2,5 1,95 − iç 63,5 0,15 + □38×3 0,71 + Ø12 0,13 − D-1 0,05; TAHMİN). CAD rev D 57,3 kg → ≈ **59,8 kg**. Kerem'in K-33 hedefi (< 1 kg) tutmuyor; geometriyle (kaçıklık) kazanılan pay küçük (A2 için +%10), asıl kayıp alt kaçıklıkta.

## 5. Öneriler (KARAR Kerem / Sami)
1. **SD-DK-01 dış boru □70×2,5, SD-DK-02 iç boru □63,5×2,5** (EN 10305-5 özel ölçü; dış ölçü 70 aynı → BK-05 manşon, halka, kovan değişmez). Emre cevabı (el hesabı): geçme çap boşluğu nom 1,5 / **min 0,42** (Elif R-11 sınırı 0,5'in altında → iç □63,4 ya da t toleransı −%5; Elif kararı; □63,4 ile A2 α ≈ −%0,5, TAHMİN); kovan □72×3 yerine **dış boru stoğu □70×2,5 L42** (boşluk aynı); tapa □55 1,75/taraf uygun; dış ölçü 70 → manşon, L kılıf, pim deliği, katlı zarf değişmez; kütle ≈ +2,6 kg/ünite → ≈ 59,9 kg (TAHMİN).
2. **X iç kademe □38×3,0** (iç ölçü 32; uç pim P8 için de gerekli). Bacak 2,5 kalır (α ≥ 4,4).
3. D-1 + D-3 üst uç (A 42 / B 51), D-2 gereksiz. Alt e_y 65 (K-29) paket B ile kabul.
4. Basınç sınıfı eşiği (|N| < %1 N_pl → eğilme üyesi) Kerem onayına. Eski X ölçüsü hatası nedeniyle rev C X sonuçlarını iyimser say.
5. Etiket: H1000–H1625 750 kg, H1750 250 kg (paket B ile; Kerem şartname §8 / etiket tablosu).

## 6. Riskler ve test önerileri
- H1750 X payı %0,4: K4 3,7 kN'a doğrudan bağlı. **Test 5:** X tam boy (□50/44/38, □38×3, Ø12 delikli) eksenel basınç ≥ 3 × 10,5 = 31,5 kN, burkulmaya kadar. FEA: Ø12,5 delikli iç kademe.
- B dikmesi alt ucu (paket A'da belirleyici): mafsallı taban varsayımı tutucu. Ayak plakası ya da pençe dönmeyi tutarsa pay artar. Test 5'e eğilmeli basınç (N 2 kN + M 1,0 kN·m × 3) eklenmeli.
- Kaçıklık değerleri (A 42 / B 51 / alt 65) Emre'nin TAHMİN geometrisi, CAD'de değil. Model kurulunca tek koşu (≈ 2 dk) yeterli.
- R-17 kovan, R-21 buton kilidi: bu gece de yapılmadı.
