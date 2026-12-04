"""Yatay kol (SD-KL-01/02) ve bacak (SD-KL-11/12/13) yerel kurucuları — Kerem KARAR a1.9-6/7, Emre 2026-12-04 (TAHMİN, TASLAK).
Yerel çerçeve: a = pim ekseni (global y), n = kol düzleminde dik, s = boru ekseni.
Yatay kol: dış □40×1,5 (pim A ucunda R20 + SD-BK-01-1 burç), iç □35×1,5 (pim B ucunda □40×2,5 L50 uç kovanı + burç),
kilit pimi SD-PM-10 eksen a (dış kademenin açık ucundan 40), düğüm braketi 2 × plaka (iç 18) kol altında x 600.
Bacak: □50/44/38×2,5 (X ile aynı kesit ve alt uç), üst uç t8 dil (±5 kaçık), H'ye göre delikler (X ile aynı yöntem)."""
import numpy as np
from _ortak import P, AG
import _teleskop as TL

KL_RENK = (0.36, 0.52, 0.70)
BC_RENK = (0.40, 0.62, 0.45)


def zincir(L, LL, R1, e=None, b2=None):
    """Genel 3 kademe zinciri (X ile aynı). b2 verilmezse eşit bindirme."""
    L1, L2, L3 = LL; e = P.XC_E_SABIT if e is None else e
    if b2 is None:
        b2 = (L - (L2 + L3 - L1 + R1)) / 2
    return {"L": L, "b2": b2, "k1_delik": b2 + e + R1, "k3_delik": b2 + L2 - e - (L - L3),
            "bindirme12": L1 - R1 - b2, "bindirme23": b2 + L2 - (L - L3), "k3_alt_ust_pim1": (L - L3) - (b2 + e)}


def L_B(H):
    return float(np.hypot(P.KL_DUGUM_X - (P.DK1_B + 22.0), H - 57.0 - P.Z_KULAK_BACAK))


def bacak_delikler():
    out = {}
    R1 = P.XC_B0 / 2 - P.BK1_KACIK
    for k, H in enumerate(list(P.H_KADEMELER) + [None]):
        if H is None:
            z = zincir(P.BC_KATLI, P.BC_L, R1, b2=12.0)
        else:
            z = zincir(L_B(H), P.BC_L, R1)
        z["renk"] = TL.RENK_H[k]; z["ral"] = (P.RAL_NO + ["7004"])[k]
        out["katlı" if H is None else f"H{H}"] = {k_: (round(v, 2) if isinstance(v, float) else v) for k_, v in z.items()}
    return out


def _uc_ters(b, t, ad, renk):
    """ust_uc s'yi ters çevrilmiş: yarım daire s < 0, gövde s > 0."""
    return {k: v.dondur(AG.Rx(np.pi)) for k, v in TL.ust_uc(b, t, ad, renk).items()}


def yatay_kol(L, pimli=True):
    """Yerel: pim A s = 0, pim B s = L. L = 1016 (açık) ya da P.KL_KATLI."""
    (Lo, Li) = P.KL_L; bo, to = P.KL_B0, P.KL_T; bi = bo - P.KL_ADIM
    so = Lo - P.KL_KILIT_E                       # kilit deliği (dış)
    si_ac = P.KL_PIM_ARA - so                    # iç kademe deliği, pim B'den (açık)
    si_kt = P.KL_KATLI - so                      # katlı deliği
    p = {"SD-KL-01 boru": TL.boru(bo, to, bo / 2, Lo, delik_x=[so], ad="SD-KL-01", renk=KL_RENK)}
    p.update({k.replace("SD-XC-03 üst uç", "SD-KL-01 uç"): v for k, v in _uc_ters(bo, to, "SD-KL-01 uç", KL_RENK).items()})
    p = {k.replace("burç (üst)", "burç (A)"): v for k, v in p.items()}
    # düğüm braketi (kol altı): plakalar a = ±(9…13), s 580…620 → yerel s = 600 − 92; n (aşağı) −20…−53
    sd = P.KL_DUGUM_X - (P.DK1_B + 22.0)
    for i, a0 in enumerate((-P.KL_DUGUM_ACIKLIK / 2 - 4.0, P.KL_DUGUM_ACIKLIK / 2)):
        pl = AG.kutu(a0, a0 + 4.0, -bo / 2 - 33.0, -bo / 2, sd - 20.0, sd + 20.0, 6.0, "SD-KL-01-3 düğüm plakası", KL_RENK)
        p[f"SD-KL-01-3 düğüm plakası #{i+1}"] = pl
    # iç kademe (pim B ucundan −s yönünde)
    ic = {"SD-KL-02 boru": TL.boru(bi, to, -(Li), -bo / 2, delik_x=[-si_ac, -si_kt], ad="SD-KL-02", renk=(0.30, 0.44, 0.62))}
    ic["SD-KL-02 uç kovanı □40×2,5"] = TL.boru(bo, 2.5, -bo / 2 - 30.0, -bo / 2, ad="SD-KL-02-2", renk=(0.30, 0.44, 0.62))
    for k, v in TL.ust_uc(bo, 2.5, "SD-KL-02 uç", (0.30, 0.44, 0.62)).items():
        ic[k.replace("burç (üst)", "burç (B)")] = v
    for k, v in ic.items():
        p[k] = v.tasi((0, 0, L))
    if pimli:
        Ry = AG.Rz(-np.pi / 2)
        for j, m in enumerate(TL.pim(bo + 6.0, "SD-PM-10 kol kilidi")):
            p[m.ad + ("" if j == 0 else f" #{j}")] = m.dondur(Ry).tasi((0, 0, so))
    return p


def bacak(durum="H1000", tip="A", pimli=True):
    """Yerel: alt pim (0, −8, 0), boru ekseni z, üst (dil) pimi (0, 0, L). Dil a yönünde ±5 kaçık (A: −, B: +)."""
    d = bacak_delikler()[durum]; L = d["L"]; b2 = d["b2"]
    L1, L2, L3 = P.BC_L; e = P.XC_E_SABIT
    ks = TL.x_kademeler(); R1 = P.XC_B0 / 2 - P.BK1_KACIK
    (b1, t1), (b2_, t2), (b3, t3) = ks
    p = {"SD-KL-11 boru": TL.boru(b1, t1, R1, L1 - R1, delik_n=[d["k1_delik"] - R1], ad="SD-KL-11", renk=BC_RENK,
                                  renkli=[(d["k1_delik"] - R1, d["renk"])])}
    p.update({k.replace("SD-XC-01", "SD-KL-11"): v for k, v in TL.alt_uc(b1, t1, P.BK1_KACIK, "SD-KL-11 alt uç", BC_RENK).items()})
    p["SD-KL-12"] = TL.boru(b2_, t2, b2, b2 + L2, delik_n=[b2 + e, b2 + L2 - e], ad="SD-KL-12", renk=(0.34, 0.55, 0.40))
    z3 = L - L3; ust = L - P.BC_DIL_BOY
    p["SD-KL-13 boru"] = TL.boru(b3, t3, z3, ust, delik_n=[z3 + d["k3_delik"]], ad="SD-KL-13", renk=(0.30, 0.50, 0.36),
                                 renkli=[(z3 + d["k3_delik"], d["renk"])])
    p["SD-KL-13 uç plakası"] = AG.kutu(-b3 / 2, b3 / 2, -b3 / 2, b3 / 2, ust, ust + 3.0, 8.0, "SD-KL-13-2", (0.30, 0.50, 0.36))
    sgn = -1.0 if tip == "A" else 1.0
    r = P.BC_DIL_B / 2
    dl = P.BC_DIL_BOY - 3.0
    poly = [(-dl, -r)] + [(r * np.cos(f), r * np.sin(f)) for f in np.linspace(-np.pi / 2, np.pi / 2, 13)] + [(-dl, r)]
    a0 = sgn * P.BC_DIL_KACIK - P.BC_DIL_T / 2
    dil = TL._x_plaka(poly, (0, 0), P.XC_DELIK_D / 2, a0, P.BC_DIL_T, "SD-KL-13-3 dil", (0.30, 0.50, 0.36))
    p["SD-KL-13-3 dil"] = dil.tasi((0, 0, L))
    if pimli:
        for i, s in enumerate((b2 + e, b2 + L2 - e)):
            for j, m in enumerate(TL.pim(ks[i][0] + 6.0, f"SD-PM-10 bacak kademe {i+1}")):
                p[m.ad + ("" if j == 0 else f" #{j}")] = m.tasi((0, 0, s))   # baş +n (dikmeden uzak; katlıda dikmeye çarpmasın)
    return p, d


def yerlestir(p, P0, P1, kacik, uzak):
    """Yerel parçaları global'e (TL.cerceve). P0 = yerel alt pim, P1 = üst pim."""
    cf = TL.cerceve(P0, P1, kacik, uzak)
    return {k: TL.yerlestir(v, cf) for k, v in p.items()}, cf
