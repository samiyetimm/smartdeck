"""SD-DD-04 — oturak bileziği + ped (kaynaklı; ped alt parça SD-DD-04-1), köşe A, H konumunda.
C bilezik S-levhayı sarar: dış duvar t3 (x −14,5…−11,5, y −9…74,5), iç duvar t2,5 (x −2,5…0, y 9,5…74,5; kök radyüsü
dışında; K-59 sonrası y −1,5…74,5), gövde t3 (y 71,5…74,5), z H−185…H−10. Ped 80×80×10 köşe cebinde (x −2,5…77, y −0,5…77, z H−10…H), dikme
L'si 0,5 boşlukla oyulur. K-60: gövdeden kısa uç X üst dili t4 (x −7…−3, y 74…170, z H−95…H−10), düğüm (y 125, z H−45). 2×Ø10,5 pim deliği eksen x, y 40, z H−35 / H−160. Pedde UB-01/02 düşey pim delikleri."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, L_ofset_kesit, kutle

def parca(H=1750.0):
    za, zb = H - P.DD_BLZ_H - 10.0, H - 10.0
    ty = P.DD_TOPUK[1]
    g = kutu(*P.DD_BLZ_DIS, ty, P.DD_BLZ_GOVDE_Y[1], za, zb)
    g += kutu(*P.DD_BLZ_IC, P.DD_BLZ_IC_Y0, P.DD_BLZ_GOVDE_Y[1], za, zb)
    g += kutu(P.DD_BLZ_DIS[0], P.DD_BLZ_IC[1], *P.DD_BLZ_GOVDE_Y, za, zb)
    dy0, dy1, dz = P.DD_BLZ_DIL       # K-60: kısa uç X üst dili (P düzlemi), düğüm (y 125, z H−45)
    dil = kutu(*P.DD_P_KISA, dy0, dy1, H - dz, zb)
    dil -= silindir((-5, P.DD_DUGUM_UC, H - P.DD_DUGUM_UST_DZ), "x", P.DD_DELIK / 2, 20)
    g += dil
    x0, x1, y0, y1 = P.DD_PED
    g += kutu(x0, x1, y0, y1, H - P.DD_PED_T, H)
    g -= L_ofset_kesit(0.5)
    for dz in P.DD_BLZ_PIM_DZ:
        g -= silindir((-7, P.DD_BLZ_PIM_Y, H - dz), "x", P.DD_DELIK / 2, 30)
    for (x, y) in P.DD_UB_PIM.values():
        g -= silindir((x, y, H - 5), "z", P.DD_DELIK / 2, 30)
    return g

if __name__ == "__main__":
    p = parca(); bb = p.bounding_box()
    print("SD-DD-04", round(kutle(p), 3), "kg", round(p.volume / 1e3, 1), "cm3", bb.min, bb.max)
