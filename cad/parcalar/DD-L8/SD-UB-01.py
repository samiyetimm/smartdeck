"""SD-UB-01 — kısa uç üst kirişi L60×40×4 (S355, ters L: dikey kanat 60 aşağı), ünite başına 1.
Dikey kanat P düzleminde x −7…−3, z H−70…H−10, y 175…625; yatay kanat içeride x −7…33, z H−14…H−10;
iki uçta ped altına giren dil x 1…35 (y 40…175 / 625…760), düşey Ø10,5 delik (18, 58) / (18, 742).
Kerem DL-7 seçeneği (b) melez: dışta x ≤ 7, içeride z ≥ H−14 (yük zarfı H−20 üstü)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, kutle

def parca(H=1750.0):
    W = P.PALET_W; a, b = P.DD_UB_BAS, W - P.DD_UB_BAS
    zt = H - P.DD_UB_Z1
    s = kutu(*P.DD_P_KISA, a, b, zt - P.DD_UB_A, zt)
    s += kutu(P.DD_P_KISA[0], P.DD_P_KISA[0] + P.DD_UB_B, a, b, zt - P.DD_UB_T, zt)
    s += kutu(1.0, 35.0, P.DD_UB_DIL, a + 1, zt - P.DD_UB_T, zt) + kutu(1.0, 35.0, b - 1, W - P.DD_UB_DIL, zt - P.DD_UB_T, zt)
    x, y = P.DD_UB_PIM["UB-01"]
    for yy in (y, W - y):
        s -= silindir((x, yy, zt), "z", P.DD_DELIK / 2, 20)
    return s

if __name__ == "__main__":
    p = parca(); print("SD-UB-01", round(kutle(p), 3), "kg", p.bounding_box().min, p.bounding_box().max)
