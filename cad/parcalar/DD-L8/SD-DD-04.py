"""SD-DD-04 — oturak bileziği + ped (kaynaklı; ped alt parça SD-DD-04-1), köşe A, H konumunda.
C bilezik S-levhayı sarar: dış duvar t3 (x −14,5…−11,5, y −9…74,5), iç duvar t2,5 (x −2,5…0, y 9,5…74,5; kök radyüsü
dışında; K-59 sonrası y −1,5…74,5), gövde t3 (y 71,5…74,5), z H−185…H−10. Ped 80×80×10 köşe cebinde (x −2,5…77, y −0,5…77, z H−10…H), dikme
L'si 0,5 boşlukla oyulur. v0.2 (K-63 rev 1, İ-37 b): kısa uç X üst dili t4 (x −7…−3, y 74…140, z H−95…H−10), düğüm (y 84, z H−45) + UB-01 yatay kulak pimi (y 126, z H−29,5);
gövdede kısa uç lama yarığı x −10,5…−7, z H−85…H−10; ped uzun kenar uzantısı x 69,5…136, y −6…20 ve altında ped kulağı (P düzlemi y −6…−2, x 70…136,
z H−95…H−10): X üst düğümü (x 82, z H−45) + UB-02 yatay kulak pimi (x 122, z H−29,5). 2×Ø10,5 bilezik pimi eksen x, y 40, z H−35 / H−160. Pedde düşey UB pimi YOK."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, L_ofset_kesit, kutle

def parca(H=1750.0):
    za, zb = H - P.DD_BLZ_H - 10.0, H - 10.0
    ty = P.DD_TOPUK[1]
    g = kutu(*P.DD_BLZ_DIS, ty, P.DD_BLZ_GOVDE_Y[1], za, zb)
    g += kutu(*P.DD_BLZ_IC, P.DD_BLZ_IC_Y0, P.DD_BLZ_GOVDE_Y[1], za, zb)
    g += kutu(P.DD_BLZ_DIS[0], P.DD_BLZ_IC[1], *P.DD_BLZ_GOVDE_Y, za, zb)
    dy0, dy1, dz = P.DD_BLZ_DIL       # v0.2: kısa uç X üst dili y 74…140 (P düzlemi), düğüm (y 84, z H−45), UB-01 kulak pimi (y 126, z H−29,5)
    dil = kutu(*P.DD_P_KISA, dy0, dy1, H - dz, zb)
    dil -= silindir((-5, P.DD_DUGUM["kisa"], H - P.DD_DUGUM_UST_DZ), "x", P.DD_DELIK / 2, 20)
    dil -= silindir((-5, P.DD_UB_KULAK_S["UB-01"], H - P.DD_UB_KULAK_DZ), "x", P.DD_DELIK / 2, 20)
    g += dil
    x0, x1, y0, y1 = P.DD_PED
    g += kutu(x0, x1, y0, y1, H - P.DD_PED_T, H)
    ux0, ux1, uy0, uy1 = P.DD_PED_UZ        # v0.2: ped uzantısı (uzun kenar kulağını taşır)
    g += kutu(ux0, ux1, uy0, uy1, H - P.DD_PED_T, H)
    kx0, kx1, kdz = P.DD_PED_KULAK          # uzun kenar ped kulağı P düzleminde: X üst düğümü (x 82) + UB-02 kulak pimi (x 122)
    ku = kutu(kx0, kx1, *P.DD_PED_KULAK_Y, H - kdz, H - P.DD_PED_T)          # v0.2b: y −6…0 dolu gövde
    ku += kutu(P.DD_BLZ_IC2[3], kx0 + 0.01, P.DD_BLZ_IC2[0], P.DD_BLZ_IC2[1], H - kdz, H - P.DD_PED_T)   # x 69…70 köprü
    ku -= silindir((P.DD_DUGUM["uzun"], -4, H - P.DD_DUGUM_UST_DZ), "y", P.DD_DELIK / 2, 20)
    ku -= silindir((P.DD_UB_KULAK_S["UB-02"], -4, H - P.DD_UB_KULAK_DZ), "y", P.DD_DELIK / 2, 20)
    g += ku
    y0w, y1w, x0w, x1w = P.DD_BLZ_IC2          # v0.2a: L-levha iç duvarı (Deniz FEA öneri A)
    g += kutu(x0w, x1w, y0w, y1w, za, zb)
    g -= L_ofset_kesit(0.5)
    yx0, yx1, ydz = P.DD_BLZ_YARIK          # gövdede kısa uç lama yarığı (H−85 üstü)
    g -= kutu(yx0, yx1, P.DD_BLZ_GOVDE_Y[0] - 0.5, P.DD_BLZ_GOVDE_Y[1] + 0.5, H - ydz, zb + 1)
    for dz in P.DD_BLZ_PIM_DZ:
        g -= silindir((-7, P.DD_BLZ_PIM_Y, H - dz), "x", P.DD_DELIK / 2, 30)
        g -= silindir((P.DD_BLZ_PIM_X, -6, H - dz), "y", P.DD_DELIK / 2, 20)
    return g

if __name__ == "__main__":
    p = parca(); bb = p.bounding_box()
    print("SD-DD-04", round(kutle(p), 3), "kg", round(p.volume / 1e3, 1), "cm3", bb.min, bb.max)
