"""SD-AY-01 Taban plakası 100×80×3, S350GD+Z275 (A ve B ortak). Rev B (2026-12-01, Kerem KARAR a1.4):
alt yüzün y'ye dik iki kenarına (y = 0 ve y = 80, x boyunca) 1,5×45° pah — B dikmesi katlanırken y boyunca
palet tahtaları ve tahta aralıkları üstünde kayar, kenar takılmasın. Drenaj deliği Ø8 boru ekseninde (30, 30) (TAHMİN).
Köşeler R5 (a1.0): modelde keskin (kütle farkı 0,5 g, ihmal), resimde R5.
Parça koordinatı: x ∈ [0,100], y ∈ [0,80], z ∈ [0,3]. Ağ: orta plaka y 1,5–78,5 (delikli) + iki pah şeridi (ayrı kabuk,
ortak yüzde temas; hacim toplamı doğru)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, KAYNAKLI, olc

NO = "SD-AY-01"
PAH = 1.5
DELIKLER = [(P.DK1_B / 2, P.DK1_B / 2, P.AY1_DRENAJ_D)]


def prizma_x(poly_yz, x0, x1, ad, renk):
    """(y, z) dışbükey çokgeni x0…x1 boyunca uzat; kapalı, dışa dönük ağ."""
    q = np.asarray(poly_yz, float); n = len(q)
    V = np.vstack([np.column_stack([np.full(n, x0), q]), np.column_stack([np.full(n, x1), q])])
    T = []
    for i in range(1, n - 1):
        T.append((0, i + 1, i)); T.append((n, n + i, n + i + 1))
    for i in range(n):
        j = (i + 1) % n
        T.append((i, j, n + j)); T.append((i, n + j, n + i))
    a = AG.Ag(V, np.array(T), ad, renk)
    if AG.hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


def parcalar(renk=KAYNAKLI):
    orta = AG.plaka(P.AY1_X, P.AY1_Y - 2 * PAH, P.AY1_T,
                    [(x, y - PAH, d, 7.0) for (x, y, d) in DELIKLER], 10.0, 10.0, NO, renk).tasi((0, PAH, 0))
    t = P.AY1_T
    s1 = prizma_x([(0, PAH), (PAH, 0), (PAH, t), (0, t)], 0, P.AY1_X, NO + " pah", renk)
    s2 = prizma_x([(P.AY1_Y - PAH, 0), (P.AY1_Y, PAH), (P.AY1_Y, t), (P.AY1_Y - PAH, t)], 0, P.AY1_X, NO + " pah", renk)
    return [orta, s1, s2]


def ag(renk=KAYNAKLI):
    a = AG.birlestir(parcalar(renk), NO); a.renk = renk; a.yuz_renk = None
    return a


if __name__ == "__main__":
    for p in parcalar():
        assert AG.kontrol(p)["manifold"] and AG.hacim(p) > 0
    # BOM: "ayak taban plakaları 2x (100x80x3)" 0.38 kg -> 0.19 kg/adet
    olc(ag(), NO, bom_kg=0.19)
