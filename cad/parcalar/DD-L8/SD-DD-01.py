"""SD-DD-01 — alt dikme kaynaklı grubu (köşe A; köşe B ayna parça SD-DD-01-B).
L80×80×8 kaynaklı keskin köşe (K-59: 2 × lama 80×8 S355J2, dış köşe dikişi), z −144…800 (944), üstte orta ek yarım bindirmesi (iç 4 mm kalır, z 680…800),
kısa uç alt dili t4 (x −7…−3, y 70…170, z −144…−50) ve uzun kenar alt dili t4 (y −6…−2, x 68…380, z −144…−8) küt kaynak,
uzun dilde kavrama sürgüsü yuvası. Delikler Ø10,5 (SD-PM-11). Parça galvanizi EN ISO 1461.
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
    # kısa uç alt dili
    d1 = kutu(P.DD_P_KISA[0], P.DD_P_KISA[1], 70.0, P.DD_DIL_UC, P.DD_ZEMIN, P.DD_ALT_DIL_Z1)
    d1 -= silindir((-5, P.DD_DUGUM_UC, P.DD_DUGUM_ALT_Z), "x", P.DD_DELIK / 2, 20)
    # uzun kenar alt dili + kavrama yuvası
    d2 = kutu(68.0, P.DD_UZ_ALT_DIL_X1, P.DD_P_UZUN[0], P.DD_P_UZUN[1], P.DD_ZEMIN, P.DD_UZ_ALT_DIL_Z1)
    d2 -= silindir((P.DD_DUGUM_UC, -4, P.DD_DUGUM_ALT_Z), "y", P.DD_DELIK / 2, 20)
    yx0, yx1, yz0, yz1 = P.DD_KAV_YUVA
    d2 -= kutu(yx0, yx1, -10, 5, yz0, yz1)
    return s + d1 + d2

if __name__ == "__main__":
    p = parca(); bb = p.bounding_box()
    print("SD-DD-01", round(kutle(p), 3), "kg", round(p.volume / 1e3, 1), "cm3", bb.min, bb.max)
