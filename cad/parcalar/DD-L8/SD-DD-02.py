"""SD-DD-02 — üst dikme kaynaklı grubu (köşe A; köşe B ayna).
L80×80×8, z 680…1810 (1130) + tepe kapağı t6; altta yarım bindirme (dış 4 mm kalır, z 680…800).
S-levhada bilezik delik kolonu Ø10,5, y 40, z 840…1715 adım 125 (her H için H−35 ve H−160; renk kodlu, şartname §3.3 RAL).
Üst X düğüm dilleri t4: kısa uç (x −7…−3, y 76…170, kapağa asılı), uzun kenar (y −5…−1, x 68…170, L-levha ucuna küt kaynak),
düğüm z 1750 (K-58 ek)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, L_cubuk, kutle

def bilezik_delik_z():
    return sorted({H - dz for H in P.DD_H for dz in P.DD_BLZ_PIM_DZ})

def parca():
    tx, ty = P.DD_TOPUK
    s = L_cubuk(P.DD_EK_Z0, P.DD_UST)
    z0, z1 = P.DD_EK_Z0, P.DD_EK_Z1
    s -= kutu(tx + 4, tx + 82, ty + 4, ty + 82, z0 - 1, z1)       # iç 4 mm + kök radyüsü alınır
    for z in P.DD_EK_PIM_Z:
        s -= silindir((tx + 4, P.DD_EK_PIM_Y, z), "x", P.DD_DELIK / 2, 30)
        s -= silindir((P.DD_EK_PIM_X, ty + 4, z), "y", P.DD_DELIK / 2, 30)
    for z in bilezik_delik_z():
        s -= silindir((tx + 4, P.DD_BLZ_PIM_Y, z), "x", P.DD_DELIK / 2, 30)
    zt = P.DD_UST
    kap = kutu(tx, tx + 8, ty, P.DD_DIL_UC, zt, zt + P.DD_KAPAK_T) + kutu(tx, tx + 80, ty, ty + 8, zt, zt + P.DD_KAPAK_T)
    d1 = kutu(P.DD_P_KISA[0], P.DD_P_KISA[1], P.DD_UST_DIL_Y0, P.DD_DIL_UC, P.DD_UST_DIL_Z0, zt)
    d1 -= silindir((-5, P.DD_DUGUM_UC, P.DD_DUGUM_UST_Z), "x", P.DD_DELIK / 2, 20)
    d2 = kutu(68.0, P.DD_DIL_UC, P.DD_P_UZUN[0], P.DD_P_UZUN[1], P.DD_UST_DIL_Z0, zt)
    d2 -= silindir((P.DD_DUGUM_UC, -3, P.DD_DUGUM_UST_Z), "y", P.DD_DELIK / 2, 20)
    return s + kap + d1 + d2

if __name__ == "__main__":
    p = parca(); bb = p.bounding_box()
    print("SD-DD-02", round(kutle(p), 3), "kg", round(p.volume / 1e3, 1), "cm3", bb.min, bb.max, bilezik_delik_z())
