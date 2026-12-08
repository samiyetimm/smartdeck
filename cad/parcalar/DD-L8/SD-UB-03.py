"""SD-UB-03 — basma çubuğu orta eki: lama 40×4×160 (S355), iki UB-02 yarımının yatay kanatları ÜSTÜNDE
(x 520…680, y −5…35, z H−10…H−6; yük zarfı H−20 üstü, üst palet alt yüzünden ≥ 4,5 mm aşağıda), 4×Ø10,5 düşey delik."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, kutle

def parca(H=1750.0):
    g, t, L = P.DD_UB03
    zt = H - P.DD_UB_Z1
    s = kutu(P.PALET_L / 2 - L / 2, P.PALET_L / 2 + L / 2, P.DD_P_UZUN[0], P.DD_P_UZUN[0] + g, zt, zt + t)
    for x in P.DD_UB03_PIM_X:
        s -= silindir((x, 15.0, zt), "z", P.DD_DELIK / 2, 20)
    return s

if __name__ == "__main__":
    p = parca(); print("SD-UB-03", round(kutle(p), 3), "kg", p.bounding_box().min, p.bounding_box().max)
