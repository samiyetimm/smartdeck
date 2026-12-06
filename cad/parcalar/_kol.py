"""Yatay kol (SD-KL-01/02) ve bacak (SD-KL-11/12/13) yerel kurucuları — Kerem KARAR a1.9-6/7, Emre 2026-12-04 (TAHMİN, TASLAK).
Yerel çerçeve: a = pim ekseni (global y), n = kol düzleminde dik, s = boru ekseni.
Yatay kol: dış □40×1,5 (pim A ucunda R20 + SD-BK-01-1 burç), iç □35×1,5 (pim B ucunda □40×2,5 L50 uç kovanı + burç),
kilit pimi SD-PM-10 eksen a (dış kademenin açık ucundan 40), düğüm braketi 2 × plaka (iç 18) kol altında x 600.
Bacak: □50/44/38×2,5 (X ile aynı kesit ve alt uç), üst uç t8 dil (±5 kaçık), H'ye göre delikler (X ile aynı yöntem)."""
import numpy as np
from _ortak import P, AG
import _teleskop as TL

KPIM = "SD-PM-13" if P.PM13_D != P.PM10_D else "SD-PM-10"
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


def _dugum_plakasi(sd, a0, ad, renk):
    """Düğüm plakası (s, n düzleminde): s sd ± R, üstü kol alt yüzünde (n −20), alt ucu R20 yarım daire, delik merkezi
    (sd, KL_DUGUM_N), Ø10,5; kalınlık a ∈ [a0, a0 + t]."""
    R = P.KL_DUGUM_R; n0 = -P.KL_B0 / 2; nc = P.KL_DUGUM_N
    if P.KL01_REV == "C":
        n0 = -P.KL_MANSON_B / 2          # rev C: plaka üstü manşon alt yüzünde (n −22,25)
    arc = [(sd + R * np.cos(f), nc + R * np.sin(f)) for f in np.linspace(0.0, -np.pi, 17)]
    poly = [(sd - R, n0), (sd + R, n0)] + arc
    return TL._x_plaka(poly, (sd, nc), P.XC_DELIK_D / 2, a0, P.KL_DUGUM_T, ad, renk)


def KL_SD():
    """düğüm pimi s (pim A'dan) = 600 − 92 = 508."""
    return P.KL_DUGUM_X - (P.DK1_B + 22.0)


def kl01(renk=KL_RENK):
    """SD-KL-01 dış kademe kaynaklı (yerel: pim A s = 0, boru s 20…590, kilit delikleri ±a yüzlerinde s 550,
    düğüm plakaları a ±(9…13), s 488…528, delik (508, n −40))."""
    Lo = P.KL_L[0]; bo, to = P.KL_B0, P.KL_T
    so = Lo - P.KL_KILIT_E
    p = {"SD-KL-01 boru": TL.boru(bo, to, bo / 2, Lo, delik_x=[so], ad="SD-KL-01", renk=renk)}
    for k, v in _uc_ters(bo, to, "SD-KL-01 uç", renk).items():
        p[k.replace("burç (üst)", "burç (A)")] = v
    sd = KL_SD(); h = P.KL_DUGUM_ACIKLIK / 2
    for i, a0 in enumerate((-h - P.KL_DUGUM_T, h)):
        p[f"SD-KL-01-3 düğüm plakası #{i+1}"] = _dugum_plakasi(sd, a0, "SD-KL-01-3", renk)
    if P.KL01_REV == "C":
        # U büküm (alt + iki yan), üst AÇIK: kol üst yüzü z H + 3 = kapak üstü = üst palet oturma düzlemi; kapalı □44,5
        # manşon 2,25 mm taşıyor ve üst palet alt tahtasına çarpıyordu (cakisma_urun kurulum +0,5, 2026-12-07)
        L = P.KL_MANSON_L; e = P.KL_MANSON_B / 2; t = P.KL_MANSON_T; h = P.KL_B0 / 2; rk = (0.30, 0.42, 0.58)
        p["SD-KL-01-4 manşon alt"] = AG.kutu(-e, e, -e, -e + t, sd - L / 2, sd + L / 2, 8.0, "SD-KL-01-4", rk)
        p["SD-KL-01-4 manşon yan -"] = AG.kutu(-e, -e + t, -e + t, h, sd - L / 2, sd + L / 2, 8.0, "SD-KL-01-4", rk)
        p["SD-KL-01-4 manşon yan +"] = AG.kutu(e - t, e, -e + t, h, sd - L / 2, sd + L / 2, 8.0, "SD-KL-01-4", rk)
    return p


KL2_RENK = (0.30, 0.44, 0.62)


def kl02(renk=KL2_RENK):
    """SD-KL-02 iç kademe kaynaklı (yerel: pim B s = 0, boru s −576…−20 → iç uç s = −576; uç kovanı □40×2,5 s −50…−20,
    delikler ±a yüzlerinde: açık −466 (= −(1016 − 550)), katlı −95 (= −(645 − 550)))."""
    Li = P.KL_L[1]; bo, to = P.KL_B0, P.KL_T; bi = bo - P.KL_ADIM
    so = P.KL_L[0] - P.KL_KILIT_E
    p = {"SD-KL-02 boru": TL.boru(bi, to, -Li, -bo / 2, delik_x=[-(P.KL_PIM_ARA - so), -(P.KL_KATLI - so)],
                                  ad="SD-KL-02", renk=renk)}
    p["SD-KL-02-2 uç kovanı □40×2,5"] = TL.boru(bo, 2.5, -bo / 2 - 30.0, -bo / 2, ad="SD-KL-02-2", renk=renk)
    for k, v in TL.ust_uc(bo, 2.5, "SD-KL-02 uç", renk).items():
        p[k.replace("burç (üst)", "burç (B)")] = v
    return p


def _pim_a(L, ad, isaret=1.0):
    """SD-PM-10 eksen a (isaret +1: baş +a; −1: baş −a)."""
    Ry = AG.Rz(-np.pi / 2 if isaret > 0 else np.pi / 2)
    return [m.dondur(Ry) for m in TL.pim(L, ad)]


def yatay_kol(L, pimli=True, uc_pim=True):
    """Yerel: pim A s = 0, pim B s = L. L = 1016 (açık) ya da P.KL_KATLI (645)."""
    p = dict(kl01())
    for k, v in kl02().items():
        p[k] = v.tasi((0, 0, L))
    if pimli:
        so = P.KL_L[0] - P.KL_KILIT_E
        for j, m in enumerate(_pim_a(P.KL_B0 + 6.0, "SD-PM-10 kol kilidi")):
            p[m.ad + ("" if j == 0 else f" #{j}")] = m.tasi((0, 0, so))
        for j, m in enumerate(_pim_a(P.KL_DUGUM_PIM_L, "SD-PM-10 düğüm")):
            p[m.ad + ("" if j == 0 else f" #{j}")] = m.tasi((0, P.KL_DUGUM_N, KL_SD()))
    if uc_pim:
        for s, ad in ((0.0, "SD-PM-10 kol uç A"), (L, "SD-PM-10 kol uç B")):
            # baş −a (palet dışı, kullanıcı tarafı): +a'da halka başlıktaki SD-DK-03-7 sırt / X çatalına çarpıyordu (2026-12-05)
            for j, m in enumerate(_pim_a(P.KL_UC_PIM_L, ad, -1.0)):
                p[m.ad + ("" if j == 0 else f" #{j}")] = m.tasi((0, 0, s))
    return p


def _dil(sgn, renk):
    r = P.BC_DIL_B / 2
    dl = P.BC_DIL_BOY - P.BC_UC_T
    c = P.BC_DIL_E1 - r          # uç yayı merkezi pimden c ileride (e1 = 16, e2 = 14)
    poly = [(-dl, -r), (c, -r)] + [(c + r * np.cos(f), r * np.sin(f)) for f in np.linspace(-np.pi / 2, np.pi / 2, 13)][1:] + [(-dl, r)]
    a0 = sgn * P.BC_DIL_KACIK - P.BC_DIL_T / 2
    return TL._x_plaka(poly, (0, 0), P.XC_DELIK_D / 2, a0, P.BC_DIL_T, "SD-KL-13-3 dil", renk)


BC2_RENK, BC3_RENK = (0.34, 0.55, 0.40), (0.30, 0.50, 0.36)


def kl11(renk=BC_RENK):
    """SD-KL-11 bacak dış kademe (yerel: alt pim s 0, n −8; boru s 17…643): tüm H + katlı delikleri, RAL bantları."""
    (b1, t1) = TL.x_kademeler(bacak=True)[0]; L1 = P.BC_L[0]; R1 = P.XC_B0 / 2 - P.BK1_KACIK
    bd = bacak_delikler()
    dl = [(v["k1_delik"], v["renk"]) for v in bd.values()]
    # katlı: pim 2 (SD-KL-12 üst deliği ↔ SD-KL-13 katlı deliği) SD-KL-11 içinde kalır → SD-KL-11'de 2. katlı deliği
    # (2026-12-05 Emre, cakisma_KL.json: önce 220 nokta girişim). Katlıda pim 2 üç borudan geçer (yük yok, taşıma kilidi).
    kt = bd["katlı"]; dl.append((kt["b2"] + P.BC_L[1] - P.XC_E_SABIT + R1, kt["renk"]))   # alt uçtan (pim + R1)
    p = {"SD-KL-11 boru": TL.boru(b1, t1, R1, L1 - R1, delik_n=[s - R1 for s, _ in dl], ad="SD-KL-11", renk=renk,
                                  renkli=[(s - R1, h) for s, h in dl])}
    for k, v in TL.alt_uc(b1, t1, P.BK1_KACIK, "SD-KL-11 alt uç", renk).items():
        p[k] = v
    return p


def kl12(renk=BC2_RENK):
    """SD-KL-12 orta kademe □44×2,5 L645, 2 sabit delik uçlardan 40 (yerel s 0…645)."""
    (b2, t2) = TL.x_kademeler(bacak=True)[1]; L2 = P.BC_L[1]; e = P.XC_E_SABIT
    return {"SD-KL-12": TL.boru(b2, t2, 0.0, L2, delik_n=[e, L2 - e], ad="SD-KL-12", renk=renk)}


def kl13(renk=BC3_RENK, sgn=-1.0):
    """SD-KL-13 iç kademe kaynaklı (yerel: alt uç s 0, dil pimi s 637): □38×2,5 s 0…565, uç plakası t3 s 565…568,
    dil t8 × b28, e1 16 (a kaçık −5: −9…−1), H delikleri alt uçtan k3_delik."""
    (b3, t3) = TL.x_kademeler(bacak=True)[2]; L3 = P.BC_L[2]; ust = L3 - P.BC_DIL_BOY
    dl = [(v["k3_delik"], v["renk"]) for v in bacak_delikler().values()]
    p = {"SD-KL-13 boru": TL.boru(b3, t3, 0.0, ust, delik_n=[s for s, _ in dl], ad="SD-KL-13", renk=renk, renkli=dl)}
    p["SD-KL-13-2 uç plakası"] = AG.kutu(-b3 / 2, b3 / 2, -b3 / 2, b3 / 2, ust, ust + P.BC_UC_T, 8.0, "SD-KL-13-2", renk)
    p["SD-KL-13-3 dil"] = _dil(sgn, renk).tasi((0, 0, L3))
    return p


def bacak(durum="H1000", tip="A", pimli=True):
    """Yerel: alt pim (0, −8, 0), boru ekseni z, üst (dil) pimi (0, 0, L). Dil a yönünde −5 kaçık (tek parça; ünite 2'de
    180° döndürülünce +5 → düğümde iki dil −9…−1 / +1…+9, çatal iç 18)."""
    d = bacak_delikler()[durum]; L = d["L"]; b2 = d["b2"]
    L1, L2, L3 = P.BC_L; e = P.XC_E_SABIT
    ks = TL.x_kademeler(bacak=True)
    sgn = -1.0 if tip == "A" else 1.0
    p = dict(kl11())
    p.update({k: v.tasi((0, 0, b2)) for k, v in kl12().items()})
    p.update({k: v.tasi((0, 0, L - L3)) for k, v in kl13(sgn=sgn).items()})
    if pimli:
        for i, s in enumerate((b2 + e, b2 + L2 - e)):
            for j, m in enumerate(TL.pim(ks[0][0] + 6.0, f"{KPIM} bacak kademe {i+1}", d=P.PM13_D, bas_d=P.PM13_BAS_D)):   # iki pim aynı: L56
                p[m.ad + ("" if j == 0 else f" #{j}")] = m.tasi((0, 0, s))   # baş +n (dikmeden uzak; katlıda dikmeye çarpmasın)
    return p, d


def yerlestir(p, P0, P1, kacik, uzak):
    """Yerel parçaları global'e (TL.cerceve). P0 = yerel alt pim, P1 = üst pim."""
    cf = TL.cerceve(P0, P1, kacik, uzak)
    return {k: TL.yerlestir(v, cf) for k, v in p.items()}, cf
