# Eleman bazında belirleyici kriter ve kütle payı — Deniz Arslan, 2026-12-05 (Elif'in malzeme alternatifleri girdisi)

Kaynak: `analiz/revC_R15.py` (v13 tam LC kümesi, **gerçek pim geometrisi §17.1-1 + t_cor §17.1-2**, D70 + Ø16), json: `analiz/sonuclar/revC_cerceve_H{1000,1750}_gercek.json`; detaylar `analiz/revC_detay.py` → `revC_detay.json`; kütle: CAD ürün montajı (Emre, rapor-2026-12-04 "Kütle dağılımı", ünite 55,3 kg).
Oran = SF / hedef (hedef: eğilme/çekme α ≥ 2,0; basınçlı üye α ≥ 3,0; pim servis ≥ 1,0). < 1 = RED. Belirleyici yükseklik H1750 (H1000'de bütün üyeler daha rahat).

| Eleman grubu | kg/ünite (pay) | Belirleyici kriter | SF / hedef = oran (H1750) | Belirleyici LC | Malzeme için ne önemli |
|---|---|---|---|---|---|
| Dikme dış □70×2 + iç □65×2 (A/B, halka/manşon dahil) | 12,43 + 7,62 = 20,05 (%36) | **2. mertebe eğilmeli burkulma** (N + X pimlerinin 57 mm kaçıklık momenti, ilk kusur, teleskop) | α 2,24 / 3,0 = **0,75 RED** (eski eksen modeli 3,22) | LC-K4 başlık sürtme 3,7 kN | E·I (rijitlik) ve f_y birlikte; sistem λ 7,65 (E ile doğrusal) |
| Dikme pimi Ø16 (P8, delik ezilmesi servis) | (pimler içinde) | Boru duvarında delik ezilmesi (servis) | 1,077 | LC1 statik | duvar f_y · t |
| X □50/44/38×2,5 (2 kol) | 13,66 (%25) | Basınç burkulması (eksenel, mafsallı) | α 3,16 / 3,0 = 1,05 | LC-K4 | **E·I** (Al: E/3 → RED) |
| X kademe pimi Ø10 (P8/P10 servis ezilme) | (pimler içinde) | Boru duvarında delik ezilmesi | **0,94 RED** (t_cor ile) | LC1 statik | duvar f_y · t · d |
| X kulak yüzü (SD-BK-03 manşon halkası t3) | (dikme grubunda) | Yüz akma çizgisi (∝ f_y · t²) | `revC_R15.md` §2 | LC-K4 | f_y, t² |
| Bacak □50/44/38×2,5 (2) | 12,35 (%22) | Basınç burkulması — **belirleyici değil** (X ile ortak boru seti için seçildi) | α 5,14 / 3,0 = 1,71 | LC-K4 | Fazla kesit: yalnız bacak için ayrı (daha hafif) kesit mümkün, parça çeşidi +1 |
| Bacak dili t8 × b25 (uç pimi) | — | Pim/plaka geometrisi (EN 1993-1-8 Tablo 3.9, e1/d0) | `revC_R15.md` §3 | LC-K4 | geometri (malzeme değil) |
| Yatay kol □40/35×1,5 | 2,26 (%4) | Eğilme dayanımı (f_y · W) | α 2,78 / 2,0 = 1,39 (script 0,93 = basınç eşiği yapaylığı, N −50 N) | LC-K1b 1 kN forklift itmesi kol ortasına | f_y |
| Köşe başlığı SD-DK-03A/B | 3,84 (%7) | Geometri (palet kılavuz duvarı) + kovan yüzü (R-17, açık) | açık (R-17) | LC-K4 | geometri; yük taşıyan kısım küçük |
| Pençe SD-AY-02 | 2,44 (%4) | Büküm eğilmesi (f_y) + palet çivisi sökülmesi | kalkma −9,20 kN → pençe ≥ 18,4 kN (eski 19,2) | LC-K4 boş | f_y; asıl sınır ahşap/çivi |
| Pimler | 0,88 (%2) | Kesme/eğilme pimde değil; **delik ezilmesi borudadır** | — | — | pim çeliği kalır |

Özet (malzeme seçimi için):
1. Kütlenin ≈ %83'ü (dikme + X + bacak) **rijitlik/burkulma** ile boyutlanıyor → alternatif malzemede ölçüt E/ρ ve E·I; f_y/ρ değil. Alüminyumda (E ≈ 70 GPa) aynı dış ölçüde λ 7,65 → ≈ 2,55 (< 3,0 RED) — TAHMİN (doğrusal ölçek), kesit büyütmeden geçmez.
2. Bağlantı detayları (pim ezilmesi, kulak yüzü, dil) **ince et ve yerel f_y·t** ile sınırda → ince cidarlı/yumuşak malzemede ilk göçen yer burası; burç/takviye gerekir.
3. Bacak %22 kütleyle 1,71 oranında: malzemeden bağımsız, en büyük hafifletme fırsatı (ayrı kesit).
Durum: çerçeve sayıları scriptten (gerçek geometri, H1750). Kulak yüzü, BK-05, dil: `analiz/sonuclar/revC_R15.md`.
