"""SD-UB-02 — uzun kenar basma çubuğu yarımı L60×40×4 (köşe A tarafı; 4 adet/set, özdeş).
Dikey kanat P düzleminde y −6…−2, z H−70…H−10, x 72…599,5 (K-60); yatay kanat içeride y −6…34, z H−14…H−10;
v0.2 (İ-37 b): profil x 140…599,5; uçta dış yüze kaynaklı bindirme plakası t4 (y −10…−6, x 108…180, z H−48…H−10), yatay Ø10,5
delik eksen y (x 122, z H−29,5) → ped kulağı. X üst düğümü artık ped kulağında (SD-DD-04). Ortada SD-UB-03 ek laması için 2 düşey delik."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, silindir, kutle

def parca(H=1750.0):
    a, b = P.DD_UB02_BAS, P.PALET_L / 2 - 0.5
    zt = H - P.DD_UB_Z1
    s = kutu(a, b, *P.DD_P_UZUN, zt - P.DD_UB_A, zt)
    s += kutu(a, b, P.DD_P_UZUN[0], P.DD_P_UZUN[0] + P.DD_UB_B, zt - P.DD_UB_T, zt)
    # v0.2 (İ-37 b): ped altı dili, düşey ped pimi ve X düğüm deliği YOK; uçta dış yüze bindirme plakası t4 (y −10…−6), yatay pim eksen y
    b0, b1 = P.DD_UB_BINDIRME["UB-02"]; zb0, zb1 = P.DD_UB_BIND_Z
    k = kutu(b0, b1, P.DD_P_UZUN[0] - 4.0, P.DD_P_UZUN[0], H - zb0, H - zb1)
    k -= silindir((P.DD_UB_KULAK_S["UB-02"], P.DD_P_UZUN[0] - 2.0, H - P.DD_UB_KULAK_DZ), "y", P.DD_DELIK / 2, 20)
    s += k
    for xx in P.DD_UB03_PIM_X[:2]:
        s -= silindir((xx, 15.0, zt), "z", P.DD_DELIK / 2, 20)
    return s

if __name__ == "__main__":
    p = parca(); print("SD-UB-02", round(kutle(p), 3), "kg", p.bounding_box().min, p.bounding_box().max)
