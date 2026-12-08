"""SD-UB-02 — uzun kenar basma çubuğu yarımı L60×40×4 (köşe A tarafı; 4 adet/set, özdeş).
Dikey kanat P düzleminde y −5…−1, z H−70…H−10, x 175…599,5; yatay kanat içeride y −5…35, z H−14…H−10;
ped altına giren dil x 40…175, y 1…35; ped pimi (58, 18). Ortada SD-UB-03 ek laması için 2 düşey delik."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, kutle

def parca(H=1750.0):
    a, b = P.DD_UB_BAS, P.PALET_L / 2 - 0.5
    zt = H - P.DD_UB_Z1
    s = kutu(a, b, *P.DD_P_UZUN, zt - P.DD_UB_A, zt)
    s += kutu(a, b, P.DD_P_UZUN[0], P.DD_P_UZUN[0] + P.DD_UB_B, zt - P.DD_UB_T, zt)
    s += kutu(P.DD_UB_DIL, a + 1, 1.0, 35.0, zt - P.DD_UB_T, zt)
    x, y = P.DD_UB_PIM["UB-02"]
    s -= silindir((x, y, zt), "z", P.DD_DELIK / 2, 20)
    for xx in P.DD_UB03_PIM_X[:2]:
        s -= silindir((xx, 15.0, zt), "z", P.DD_DELIK / 2, 20)
    return s

if __name__ == "__main__":
    p = parca(); print("SD-UB-02", round(kutle(p), 3), "kg", p.bounding_box().min, p.bounding_box().max)
