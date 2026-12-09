"""SD-UB-01 — kısa uç üst kirişi L60×40×4 (S355, ters L: dikey kanat 60 aşağı), ünite başına 1.
Dikey kanat P düzleminde x −7…−3, z H−70…H−10, y 175…625; yatay kanat içeride x −7…33, z H−14…H−10;
v0.2 (İ-37 b): profil y 142…658; iki uçta dış yüze kaynaklı bindirme plakası t4 (x −11…−7, y 112…182 / 618…688, z H−48…H−10),
yatay Ø10,5 delik eksen x (y 126 / 674, z H−29,5 = profil ağırlık merkezi yüksekliği) → bilezik dili. Ped altı dili ve düşey pim kaldırıldı.
Kerem DL-7 seçeneği (b) melez: dışta x ≤ 7, içeride z ≥ H−14 (yük zarfı H−20 üstü)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, kutle

def parca(H=1750.0):
    W = P.PALET_W; a, b = P.DD_UB_BAS, W - P.DD_UB_BAS
    zt = H - P.DD_UB_Z1
    s = kutu(*P.DD_P_KISA, a, b, zt - P.DD_UB_A, zt)
    s += kutu(P.DD_P_KISA[0], P.DD_P_KISA[0] + P.DD_UB_B, a, b, zt - P.DD_UB_T, zt)
    # v0.2 (İ-37 b): ped altı dili ve düşey pim YOK; iki uçta dış yüze kaynaklı bindirme plakası t4 (x −11…−7), yatay pim eksen x
    b0, b1 = P.DD_UB_BINDIRME["UB-01"]; zb0, zb1 = P.DD_UB_BIND_Z
    for (y0_, y1_, yp) in ((b0, b1, P.DD_UB_KULAK_S["UB-01"]), (W - b1, W - b0, W - P.DD_UB_KULAK_S["UB-01"])):
        k = kutu(P.DD_P_KISA[0] - 4.0, P.DD_P_KISA[0], y0_, y1_, H - zb0, H - zb1)
        k -= silindir((P.DD_P_KISA[0] - 2.0, yp, H - P.DD_UB_KULAK_DZ), "x", P.DD_DELIK / 2, 20)
        s += k
    return s

if __name__ == "__main__":
    p = parca(); print("SD-UB-01", round(kutle(p), 3), "kg", p.bounding_box().min, p.bounding_box().max)
