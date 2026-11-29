"""Yük durumları (docs/sartname.md §5.4) -> düğüm yükleri.

Üst palet 6 noktadan oturur: her uzun kenardaki yatay kolun iki ucu (dikme tepeleri)
ve ortası. Rijit palet kabulüyle eksantrik yük kaldıraç kuralıyla dağıtılır.
Yatay ivme kuvveti 4 dikme tepesine eşit (pozitif durdurucular), yük ağırlık
merkezinin kol seviyesinden yüksekliği (144 + h_G) devirme momenti olarak düşey
kuvvet çiftine çevrilir.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cad"))
import parametreler as P


def _noktalar(lab, c):
    a = 600.0 - c
    # (düğüm, x_rel, y_taraf) ; y_taraf: 0 -> y=c kenarı, 1 -> y=800-c kenarı
    return [(lab["A1_H"], -a, 0), (lab["kol1_orta"], 0.0, 0), (lab["B2_H"], a, 0),
            (lab["B1_H"], -a, 1), (lab["kol2_orta"], 0.0, 1), (lab["A2_H"], a, 1)], a


def yuk_durumu(lab, c, gz=1.0, ex=0.0, ey=0.0, ah=0.0, yon="x", forklift=None, m=P.M_UST):
    W = m * P.G * gz
    pts, a = _noktalar(lab, c)
    b = (P.PALET_W - 2 * c) / 2.0
    F = {}

    def ekle(d, f):
        F.setdefault(d, np.zeros(6))
        F[d][:3] += f

    fy1 = 0.5 + ey / (2 * b)
    for d, xr, side in pts:
        wx = 1 / 3 + ex * xr / (2 * a * a)
        wy = fy1 if side == 1 else 1 - fy1
        ekle(d, [0, 0, -W * wx * wy])
    if ah:
        Fh = ah * m * P.G
        sgn = np.sign(ah)
        tepeler = [lab["A1_H"], lab["B1_H"], lab["A2_H"], lab["B2_H"]]
        vec = np.array([1, 0, 0]) if yon == "x" else np.array([0, 1, 0])
        for d in tepeler:
            ekle(d, vec * Fh / 4)
        Mo = abs(Fh) * (P.PALET_H + P.H_G_MIN)
        for d, xr, side in pts:
            if yon == "x":
                if abs(xr) > 1:  # uç noktalar
                    on = (xr > 0) == (sgn > 0)
                    ekle(d, [0, 0, (-1 if on else 1) * Mo / (2 * a) / 2])
            else:
                on = (side == 1) == (sgn > 0)
                ekle(d, [0, 0, (-1 if on else 1) * Mo / (2 * b) / 3])
    if forklift:
        d, vec = forklift
        ekle(d, np.asarray(vec, float))
    return F


def yuk_listesi(lab, c):
    L = []
    L.append(("LC1 statik 1,0g", yuk_durumu(lab, c)))
    L.append((f"LC2 dinamik {P.PHI_DIN}g", yuk_durumu(lab, c, gz=P.PHI_DIN)))
    L.append((f"LC2s duyarlılık {P.PHI_DIN_DUYARLILIK}g", yuk_durumu(lab, c, gz=P.PHI_DIN_DUYARLILIK)))
    for yon in ("x", "y"):
        for s in (1, -1):
            cc = P.C_ILERI if yon == "x" else P.C_Y_TASARIM
            L.append((f"LC3{yon}{'+' if s > 0 else '-'} 1g + {cc}g", yuk_durumu(lab, c, ah=s * cc, yon=yon)))
    for sx in (1, -1):
        for sy in (1, -1):
            ex, ey = sx * P.E_X, sy * P.E_Y
            tag = f"ex{'+' if sx > 0 else '-'}ey{'+' if sy > 0 else '-'}"
            L.append((f"LC6 eksantrik {tag}", yuk_durumu(lab, c, ex=ex, ey=ey)))
            L.append((f"LC6D eksantrik+{P.PHI_DIN}g {tag}", yuk_durumu(lab, c, gz=P.PHI_DIN, ex=ex, ey=ey)))
            for yon in ("x", "y"):
                for s in (1, -1):
                    cc = P.C_ILERI if yon == "x" else P.C_Y_TASARIM
                    L.append((f"LC6H {tag} {yon}{'+' if s > 0 else '-'}{cc}g",
                              yuk_durumu(lab, c, ex=ex, ey=ey, ah=s * cc, yon=yon)))
    for vec, t in (([P.F_FORKLIFT, 0, 0], "x"), ([0, P.F_FORKLIFT, 0], "y")):
        L.append((f"LC7a forklift 2kN {t} (A1, z=100)", yuk_durumu(lab, c, forklift=(lab["A1_x1"], vec))))
    return L
