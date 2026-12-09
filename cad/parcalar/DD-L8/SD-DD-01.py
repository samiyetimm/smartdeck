"""SD-DD-01 — alt dikme kaynaklı grubu (köşe A; köşe B ayna parça SD-DD-01-B).
L80×80×8 kaynaklı keskin köşe (K-59: 2 × lama 80×8 S355J2, dış köşe dikişi), z −144…800 (944), üstte orta ek yarım bindirmesi (iç 4 mm kalır, z 680…800),
v0.2 (K-62/K-63 rev 1): kısa uç alt dili t4 (x −7…−3, y 70…100, z −144…−50, düğüm y 84) ve uzun kenar alt dili t4
(y −6…−2, x 69…105, z −144…−50, düğüm x 82) L bacak ucuna küt kaynak; yalnız köşe takozu izinde. Kavrama yuvası YOK (K-62 ↔ K-61 açık). Delikler Ø10,5 (SD-PM-11). Parça galvanizi EN ISO 1461.
Çalıştır: python3 cad/parcalar/DD-L8/SD-DD-01.py → kütle/hacim/sınır kutusu."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, L_cubuk, kutle

def parca():
    tx, ty = P.DD_TOPUK
    s = L_cubuk(P.DD_ZEMIN, P.DD_EK_Z1)
    z0, z1 = P.DD_EK_Z0, P.DD_EK_Z1
    # yarım bindirme: dış 4 mm (x < −7 ya da y < −5) alınır
    s -= kutu(tx - 1, tx + 4, ty - 1, ty + 82, z0, z1 + 1) + kutu(tx - 1, tx + 82, ty - 1, ty + 4, z0, z1 + 1)
    for z in P.DD_EK_PIM_Z:
        s -= silindir((tx + 4, P.DD_EK_PIM_Y, z), "x", P.DD_DELIK / 2, 30)
        s -= silindir((P.DD_EK_PIM_X, ty + 4, z), "y", P.DD_DELIK / 2, 30)
    # v0.2 (K-62, K-63 rev 1): alt diller yalnız köşe takozu izinde, düğüm kısa y 84 / uzun x 82, z −100
    y0, y1, za, zb = P.DD_ALT_DIL_KISA
    d1 = kutu(P.DD_P_KISA[0], P.DD_P_KISA[1], y0, y1, za, zb)
    d1 -= silindir((-5, P.DD_DUGUM["kisa"], P.DD_DUGUM_ALT_Z), "x", P.DD_DELIK / 2, 20)
    x0, x1, za, zb = P.DD_ALT_DIL_UZUN
    d2 = kutu(x0, x1, P.DD_P_UZUN[0], P.DD_P_UZUN[1], za, zb)
    d2 -= silindir((P.DD_DUGUM["uzun"], -4, P.DD_DUGUM_ALT_Z), "y", P.DD_DELIK / 2, 20)
    return s + d1 + d2

if __name__ == "__main__":
    p = parca(); bb = p.bounding_box()
    print("SD-DD-01", round(kutle(p), 3), "kg", round(p.volume / 1e3, 1), "cm3", bb.min, bb.max)
