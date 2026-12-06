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


def kur_yerel(durum="H1000", pimli=True, kol=1):
    """Kol yerel çerçevede (a = x, n = y, s = z; boru ekseni z ekseni, alt pim (0, −8, 0), üst pim (0, 0, L))."""
    L = TL.x_delikler(kol)[durum]["L"]
    cf = {"L": L, "p0": np.array([0.0, -P.XC_KACIK, 0.0]), "p1": np.array([0.0, 0.0, L])}
    return _yer(cf, durum, pimli, kol)


def kur(P0, P1, uzak, durum="H1000", pimli=True, kol=1):
    cf = TL.cerceve(P0, P1, P.XC_KACIK, uzak)
    yer = _yer(cf, durum, pimli, kol)
    return {k: TL.yerlestir(v, cf) for k, v in yer.items()}, cf


def _yer(cf, durum, pimli, kol=1):
    d = TL.x_delikler(kol)[durum]
    assert abs(d["L"] - cf["L"]) < 0.2, (durum, kol, d["L"], cf["L"])   # delik tablosu ↔ montaj pim aralığı
    L = cf["L"]; L1, L2, L3 = P.XC_L; e = P.XC_E_SABIT; b2 = d["b2"]
    yer = {}
    for k, v in XC1.kur(kol=kol).items():
        yer[k] = v
    for k, v in XC2.kur().items():
        yer[k] = v.tasi((0, 0, b2))
    for k, v in XC3.kur(kol=kol).items():
        yer[k] = v.tasi((0, 0, L - L3))
    if pimli:
        b = [bb for bb, _ in TL.x_kademeler()]
        for i, (s, bw) in enumerate(((b2 + e, b[0]), (b2 + L2 - e, b[1]))):
            for j, m in enumerate(TL.pim(bw + 6.0, f"{KPIM} kademe {i+1}", d=P.PM13_D, bas_d=P.PM13_BAS_D)):
                R_ = AG.Rx(np.pi)   # baş −n (alt dikme) tarafında
                if durum == "katlı" and i == 0 and getattr(P, "XC_KATLI_B2", None) is not None:
                    R_ = np.eye(3)  # paket B katlı: pim 1 başı +n (−n'de A manşonu SD-BK-03-1'e çarpıyordu)
                yer[m.ad + ("" if j == 0 else f" #{j}")] = m.dondur(R_).tasi((0, 0, s))
        Ry = AG.Ry(np.pi / 2)
        for i, (pp, n) in enumerate(((cf["p0"], "alt"), (cf["p1"], "üst"))):
            Lp = 2 * P.XCAT_T + P.XCAT_ACIKLIK + 6.0 if (P.X_UST_DIL and n == "üst") else 70.0   # paket B üst: 23
            for j, m in enumerate(TL.pim(Lp, f"SD-PM-10 uç {n}")):
                # pim b (n) ekseninde kurulur → a (x) eksenine çevir
                ang = -np.pi / 2
                if P.X_UST_DIL and n == "üst" and "ex" in cf and cf["ex"][0] < 0:
                    ang = np.pi / 2      # paket B üst pim: baş +x (dikmeden dışarı; kol-2'de halka kovana çarpıyordu)
                mm = m.dondur(AG.Rz(ang)).tasi(pp)
                yer[m.ad + ("" if j == 0 else f" #{j}")] = mm
    return yer


def kol1(H, durum=None, yB=None):
    eB = (P.PALET_W - P.DK1_B / 2) - P.X_UST_Y_B                 # B ekseni → B X üst pimi (rev D 57, paket B 51)
    yb = P.X_UST_Y_B if yB is None else yB - eB
    P0 = (P.DK1_B / 2, P.X_PIM_Y_ALT, P.X_PIM_Z0); P1 = (P.DK1_B / 2, yb, H + P.DK3_X_PIM_Z)
    return kur(P0, P1, np.array([0, 1.0, 0]), durum or f"H{H:.0f}", kol=1)


def kol2(H, durum=None, yB=None):
    yb = P.PALET_W - P.X_PIM_Y_ALT if yB is None else yB - (P.X_PIM_Y_ALT - P.DK1_B / 2)   # B alt pimi (rev D 65)
    P0 = (P.X_KOL2_X, yb, P.X_PIM_Z0); P1 = (P.X_KOL2_X, P.X_UST_Y_A, H + P.DK3_X_PIM_Z)   # rev C X-4: x 90; paket B y 77
    return kur(P0, P1, np.array([0, -1.0, 0]), durum or f"H{H:.0f}", kol=2)


if __name__ == "__main__":
    for durum, H, yB in (("H1000", 1000.0, None), ("H1750", 1750.0, None), ("katlı", 1000.0, P.B_KATLI_Y)):
        p, cf = kol1(H, durum, yB)
        print(durum, "L pimden pime", round(cf["L"], 1), "parça", len(p),
              "kg", round(sum(AG.hacim(v) for v in p.values()) * P.RHO, 3))
        for k, v in p.items():
            assert AG.kontrol(v)["manifold"], k
    p, _ = kol1(1000.0)
    olc(AG.birlestir(list(p.values()), NO), NO, bom_kg=(4.89 + 4.34 + 3.78) / 2 + 4 * 0.05)
