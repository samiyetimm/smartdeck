"""SD-XC-00 X çaprazı kolu alt montajı (ünite başına 2): SD-XC-01 (dış, alt uç kaçık burçlu) + SD-XC-02 (orta) + SD-XC-03
(iç, üst uç) + 2 × SD-PM-10 kademe pimi (±n ekseninde) + 2 × SD-PM-10 uç pimi (x ekseninde, çatala). Kerem KARAR a1.9.
kur(P0, P1, uzak, durum): P0 alt pim, P1 üst pim (global), uzak = alt dikmeden uzaklaşan yön, durum 'H1000'…'H1750' | 'katlı'.
Kol-1: x 35, A alt (y 92, z 50) → B üst (y 708, z H − 30); kol-2: x 87, B alt (y 708) → A üst (y 92)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, PIM, olc, yukle
import _teleskop as TL

NO = "SD-XC-00"
KPIM = "SD-PM-13" if P.PM13_D != P.PM10_D else "SD-PM-10"
XC1, XC2, XC3 = yukle("SD-XC-01"), yukle("SD-XC-02"), yukle("SD-XC-03")


def kur_yerel(durum="H1000", pimli=True):
    """Kol yerel çerçevede (a = x, n = y, s = z; boru ekseni z ekseni, alt pim (0, −8, 0), üst pim (0, 0, L))."""
    L = TL.x_delikler()[durum]["L"]
    cf = {"L": L, "p0": np.array([0.0, -P.XC_KACIK, 0.0]), "p1": np.array([0.0, 0.0, L])}
    return _yer(cf, durum, pimli)


def kur(P0, P1, uzak, durum="H1000", pimli=True):
    cf = TL.cerceve(P0, P1, P.XC_KACIK, uzak)
    yer = _yer(cf, durum, pimli)
    return {k: TL.yerlestir(v, cf) for k, v in yer.items()}, cf


def _yer(cf, durum, pimli):
    d = TL.x_delikler()[durum]
    L = cf["L"]; L1, L2, L3 = P.XC_L; e = P.XC_E_SABIT; b2 = d["b2"]
    yer = {}
    for k, v in XC1.kur().items():
        yer[k] = v
    for k, v in XC2.kur().items():
        yer[k] = v.tasi((0, 0, b2))
    for k, v in XC3.kur().items():
        yer[k] = v.tasi((0, 0, L - L3))
    if pimli:
        b = [bb for bb, _ in TL.x_kademeler()]
        for i, (s, bw) in enumerate(((b2 + e, b[0]), (b2 + L2 - e, b[1]))):
            for j, m in enumerate(TL.pim(bw + 6.0, f"{KPIM} kademe {i+1}", d=P.PM13_D, bas_d=P.PM13_BAS_D)):
                yer[m.ad + ("" if j == 0 else f" #{j}")] = m.dondur(AG.Rx(np.pi)).tasi((0, 0, s))   # baş −n (alt dikme) tarafında
        Ry = AG.Ry(np.pi / 2)
        for i, (pp, n) in enumerate(((cf["p0"], "alt"), (cf["p1"], "üst"))):
            for j, m in enumerate(TL.pim(70.0, f"SD-PM-10 uç {n}")):
                # pim b (n) ekseninde kurulur → a (x) eksenine çevir
                mm = m.dondur(AG.Rz(-np.pi / 2)).tasi(pp)
                yer[m.ad + ("" if j == 0 else f" #{j}")] = mm
    return yer


def kol1(H, durum=None, yB=None):
    yb = P.PALET_W - P.X_PIM_Y0 if yB is None else yB - 57.0   # B ekseni → B X üst pimi 57
    P0 = (P.DK1_B / 2, P.X_PIM_Y_ALT, P.X_PIM_Z0); P1 = (P.DK1_B / 2, yb, H + P.DK3_X_PIM_Z)
    return kur(P0, P1, np.array([0, 1.0, 0]), durum or f"H{H:.0f}")


def kol2(H, durum=None, yB=None):
    yb = P.PALET_W - P.X_PIM_Y_ALT if yB is None else yB - (P.X_PIM_Y_ALT - P.DK1_B / 2)   # B alt pimi (rev D 65)
    P0 = (P.X_KOL2_X, yb, P.X_PIM_Z0); P1 = (P.X_KOL2_X, P.X_PIM_Y0, H + P.DK3_X_PIM_Z)   # rev C X-4: x 90
    return kur(P0, P1, np.array([0, -1.0, 0]), durum or f"H{H:.0f}")


if __name__ == "__main__":
    for durum, H, yB in (("H1000", 1000.0, None), ("H1750", 1750.0, None), ("katlı", 1000.0, P.B_KATLI_Y)):
        p, cf = kol1(H, durum, yB)
        print(durum, "L pimden pime", round(cf["L"], 1), "parça", len(p),
              "kg", round(sum(AG.hacim(v) for v in p.values()) * P.RHO, 3))
        for k, v in p.items():
            assert AG.kontrol(v)["manifold"], k
    p, _ = kol1(1000.0)
    olc(AG.birlestir(list(p.values()), NO), NO, bom_kg=(4.89 + 4.34 + 3.78) / 2 + 4 * 0.05)
