"""SmartDeck — analiz yöntemi v1.2 (docs/sartname.md §13, bağlayıcı) yardımcıları.

- eklem_kusuru(): e_k = max|w(x)|, n−1 teleskop eklem kırığı (gerçek eklem konumları, δ_max) (§13.1.1)
- e_tot(): L/200 + e_k
- ncr_eleman(): kademeli elemanın tek başına iki ucu mafsallı özdeğeri (bindirme bölgesinde EI toplamı) (§13.1.2)
- alfa_kapali(): kusurlu 2. mertebe ilk akma yük çarpanı (§13.1.4)
- chi_sb(): χ yöntemi duyarlılık S_b,χ (§13.1.5, eğri c)
- sway_phi(): global yatıklık φ (§13.1.1)
- pim_v12(): P1–P10 (§13.3)
- eleman_kontrol(): bir LC sonucu için eleman bazında α (akma), S_b (kusurlu basınç) ve S_b,χ

Birimler: mm, N, MPa. Tüm dayanımlar karakteristik (G1); f_u modlarında 1/1,25 (G2).
"""
import os, sys
from functools import lru_cache
import numpy as np
from scipy import linalg
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO

H_MAX = float(max(P.H_KADEMELER))
ALFA_IMP_C = 0.49


# ------------------------------------------------------------------ geometri
def eklem_konumlari(tel_info, L_act):
    """Bindirme bölgelerinin orta noktaları (dış uçtan, mm) ve gerçek bindirme boyu."""
    n, Ls = tel_info["n"], tel_info["Ls"]
    if n < 2:
        return [], 0.0
    ov = (n * Ls - L_act) / (n - 1)
    ext = Ls - ov
    return [Ls + j * ext - ov / 2 for j in range(n - 1)], ov


def kirik_sapma(L, xs, thetas):
    """Uçları sabit, x_j'de θ_j kırılan çokgen çizginin en büyük sapması."""
    if not xs:
        return 0.0
    x = np.linspace(0, L, 2001)
    w = np.zeros_like(x)
    for a, th in zip(xs, thetas):
        w += th * np.where(x <= a, x * (L - a) / L, a * (L - x) / L)
    return float(np.abs(w).max())


def eklem_kusuru(v, g, H=H_MAX):
    """§13.1.1: e_k (mm) en büyük H'de (en kısa bindirme), θ_j = δ_max / L_ov."""
    tb = GEO.teleskop_bilgi(v)[g]
    tel = v[g]
    if tel["n"] < 2:
        return 0.0
    L = GEO.uye_boylari(v, H)[g]
    xs, ov = eklem_konumlari(tb, L)
    th = P.delta_max(tel["t"]) / ov
    return kirik_sapma(L, xs, [th] * len(xs))


def e_tot(v, g):
    L = GEO.uye_boylari(v, H_MAX)[g]
    return L / 200.0 + eklem_kusuru(v, g)


# ------------------------------------------------------------------ Ncr eleman
def _ncr_kademeli(L, segs, nel=60):
    """segs: [(x0, x1, EI)] boyunca EI(x). İki ucu mafsallı düzlem kiriş özdeğeri."""
    xs = np.linspace(0, L, nel + 1)
    nd = 2 * (nel + 1)
    K = np.zeros((nd, nd)); Kg = np.zeros((nd, nd))
    for e in range(nel):
        a, b = xs[e], xs[e + 1]; h = b - a; xm = (a + b) / 2
        EI = max(EIv for (x0, x1, EIv) in segs if x0 - 1e-9 <= xm <= x1 + 1e-9)
        k = EI / h ** 3 * np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h],
                                     [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]])
        kg = 1 / (30 * h) * np.array([[36, 3 * h, -36, 3 * h], [3 * h, 4 * h * h, -3 * h, -h * h],
                                       [-36, -3 * h, 36, -3 * h], [3 * h, -h * h, -3 * h, 4 * h * h]])
        idx = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        K[np.ix_(idx, idx)] += k; Kg[np.ix_(idx, idx)] += kg
    fr = [i for i in range(nd) if i not in (0, nd - 2)]
    lam = linalg.eigh(K[np.ix_(fr, fr)], Kg[np.ix_(fr, fr)], eigvals_only=True, subset_by_index=[0, 0])
    return float(lam[0])


def _anahtar(v, g):
    tel = v[g]
    return (g, tel["b0"], tel["t"], tel["n"], tel["bindirme"], tuple(GEO.zx(v)), GEO.ic_mesafe(v),
            v.get("topoloji", "V1"))


_NCR = {}


def ncr_eleman(v, g, H):
    """§13.1.2: kademeli elemanın kendi Ncr'si (rijitlik: nominal geometri, tasarım t kesitleri)."""
    key = _anahtar(v, g) + (float(H),)
    if key in _NCR:
        return _NCR[key]
    tb = GEO.teleskop_bilgi(v)[g]
    L = GEO.uye_boylari(v, H)[g]
    ks = tb["kesitler"]
    n, Ls = tb["n"], tb["Ls"]
    if n == 1:
        segs = [(0, L, P.E_MOD * ks[0]["Iy"])]
    else:
        ov = (n * Ls - L) / (n - 1)
        segs = []
        for k in range(n):
            x0 = k * (Ls - ov); x1 = x0 + Ls
            segs.append((x0, min(x1, L), P.E_MOD * ks[k]["Iy"]))
        # bindirme bölgeleri: iki borunun EI toplamı
        segs2 = []
        for k in range(n - 1):
            a = (k + 1) * (Ls - ov); b = k * (Ls - ov) + Ls
            segs2.append((a, b, P.E_MOD * (ks[k]["Iy"] + ks[k + 1]["Iy"])))
        segs = segs + segs2
    val = _ncr_kademeli(L, segs)
    _NCR[key] = val
    return val


# ------------------------------------------------------------------ α ve χ
def alfa_kapali(N, M_I, e, A, W, Ncr, fy=None):
    """§13.1.4. N > 0 basınç (N), M_I 1. mertebe moment (Nmm). Dönüş α (küçük kök) ve uyarı."""
    fy = P.FY_BORU if fy is None else fy
    a = N / A; m = (M_I + N * e) / W; r = N / Ncr
    if N <= 0:
        sig = abs(a) + M_I / W
        return fy / max(sig, 1e-9)
    B = a + m + fy * r
    disk = B * B - 4 * a * r * fy
    al = (B - np.sqrt(max(disk, 0.0))) / (2 * a * r)
    return float(min(al, 1.0 / r))


def chi(N_Rk, Ncr):
    lb = np.sqrt(N_Rk / Ncr)
    Phi = 0.5 * (1 + ALFA_IMP_C * (lb - 0.2) + lb * lb)
    return min(1.0, 1.0 / (Phi + np.sqrt(max(Phi * Phi - lb * lb, 0.0))))


def chi_sb(N, M_I, e_k, A, W, Ncr, fy=None):
    """§13.1.5: S_b,χ = 1 / [N/(χ A fy) + (M_I + N e_k)/(1 − N/Ncr)/(W fy)]."""
    fy = P.FY_BORU if fy is None else fy
    if N <= 0:
        return np.inf
    x = chi(A * fy, Ncr)
    amp = 1 - N / Ncr
    if amp <= 0:
        return 0.0
    return 1.0 / (N / (x * A * fy) + (M_I + N * e_k) / amp / (W * fy))


def sway_phi(H):
    h = H / 1000.0
    ah = min(1.0, max(2.0 / 3.0, 2.0 / np.sqrt(h)))
    am = np.sqrt(0.5 * (1 + 1 / 2.0))
    return ah * am / 200.0


# ------------------------------------------------------------------ eleman kontrolü
def eleman_kontrol(v, m, r, H, lam_sis):
    """Bir LC çözümü için eleman (üye) bazında kontrol.
    Dönüş: {uye: dict(grup, alfa, Sb (basınçta α, değilse inf), Sbchi, N, M, ...)}"""
    tb = GEO.teleskop_bilgi(v)
    adl = np.array([e["ad"] for e in m.eleman]); gr = np.array([e["grup"] for e in m.eleman])
    out = {}
    uc = r["uc"]
    Mloc = np.maximum(np.abs(uc[:, 4]) + np.abs(uc[:, 5]), np.abs(uc[:, 10]) + np.abs(uc[:, 11]))
    for uye in dict.fromkeys(adl):
        mm = adl == uye
        g = gr[mm][0]
        idx = np.where(mm)[0]
        if m.eleman[idx[0]]["cekme"]:   # gergi: SF = 2·WLL/N (C2: FY bağımsız)
            s = m.eleman[idx[0]]["s"]
            Nt = max(r["N"][mm].max(), 1e-9)
            out[uye] = {"grup": g, "alfa": 2 * s["WLL"] / Nt, "Sb": np.inf, "Sbchi": np.inf, "N": Nt, "M": 0.0}
            continue
        Nc = max(-r["N"][mm].min(), 0.0)
        M_I = float(Mloc[mm].max())
        if g in tb:
            smin = tb[g]["kesitler"][-1]
        else:   # üst başlık vb. tek parça
            smin = m.eleman[idx[0]]["s"]
        A, W = smin["A_net"], smin["W_net"]
        # tüm alt elemanlar için doğrusal (1. mertebe) gerilme oranı da (çekme / moment)
        sig_lin = max(abs(r["N"][i]) / m.eleman[i]["s"]["A_net"] + Mloc[i] / m.eleman[i]["s"]["W_net"] for i in idx)
        a_lin = P.FY_BORU / max(sig_lin, 1e-9)
        if Nc <= 1.0:
            out[uye] = {"grup": g, "alfa": a_lin, "Sb": np.inf, "Sbchi": np.inf, "N": -Nc, "M": M_I}
            continue
        if g == "dikme":
            Ncr = lam_sis * Nc
            Lg = GEO.uye_boylari(v, H_MAX)[g]
            ek = eklem_kusuru(v, g); et = Lg / 200.0 + ek
        elif g in tb:
            Ncr = ncr_eleman(v, g, H)
            Lg = GEO.uye_boylari(v, H_MAX)[g]
            ek = eklem_kusuru(v, g); et = Lg / 200.0 + ek
        else:
            L = sum(np.linalg.norm(m.dugum[m.eleman[i]["j"]] - m.dugum[m.eleman[i]["i"]]) for i in idx)
            Ncr = np.pi ** 2 * P.E_MOD * smin["Iy"] / L ** 2
            ek = 0.0; et = L / 200.0
        # §13.1.3: her alt elemanda kendi net kesiti ve kendi N, M_I'si; e_tot her kesitte (muhafazakâr),
        # Ncr üye bazında. α = en küçük.
        al, kk = np.inf, idx[0]
        for i in idx:
            Ni = max(-r["N"][i], 0.0)
            si = m.eleman[i]["s"]
            if Ni <= 1.0:
                ai = P.FY_BORU / max(abs(r["N"][i]) / si["A_net"] + Mloc[i] / si["W_net"], 1e-9)
            else:
                ai = alfa_kapali(Ni, Mloc[i], et, si["A_net"], si["W_net"], Ncr)
            if ai < al:
                al, kk = ai, i
        sk = m.eleman[kk]["s"]
        Nk = max(-r["N"][kk], 0.0)
        out[uye] = {"grup": g, "alfa": al, "Sb": al,
                    "Sbchi": chi_sb(Nc, M_I, ek, A, W, Ncr) if g != "dikme" else
                    chi_sb(max(Nk, 1.0), Mloc[kk], ek, sk["A_net"], sk["W_net"], Ncr),
                    "N": -Nc, "M": M_I, "Ncr": Ncr, "e_tot": et}
    return out


# ------------------------------------------------------------------ pimler
def pim_v12(F, F_ser, d, t_dis, t_ic, b_ic, e1, p1, t_nom_dis, S=None):
    """§13.3 P1–P10. F, F_ser: pimden geçen toplam kuvvet (N; ULS LC değeri / servis zarfı).
    Pim çift kesmeli, duvar başına F/2. t: tasarım kalınlıkları. b_ic: içteki borunun dış ölçüsü
    (c ve e2 için muhafazakâr). Dönüş: {P#: emniyet (P5: geometri payı, ≥1 geçer)}."""
    S = P.SF_STATIK if S is None else S
    F = max(F, 1e-9); F_ser = max(F_ser, 1e-9)
    d0 = d + 0.5
    fy, fu, fyp, fup = P.FY_BORU, P.FU_BORU, P.FY_PIM, P.FU_PIM
    Ap = np.pi * d * d / 4
    Wp = np.pi * d ** 3 / 32
    Fw = F / 2; Fws = F_ser / 2
    t = min(t_dis, t_ic)
    Fv_Rk = min(0.6 * Ap * fup / P.GAMMA_FU, Ap * fyp / np.sqrt(3))       # kesme düzlemi başına
    o = {}
    o["P1"] = 2 * Fv_Rk / F
    o["P2"] = 1.5 * t * d * fy / Fw
    e2 = b_ic / 2
    k1 = min(2.8 * e2 / d0 - 1.7, 2.5)
    ab = min(e1 / (3 * d0), p1 / (3 * d0) - 0.25, fup / fu, 1.0)
    o["P3"] = k1 * ab * fu * d * t / P.GAMMA_FU / Fw
    o["P4"] = 2 * t * (min(e1, p1) - d0 / 2) * fy / np.sqrt(3) / Fw
    a = min(e1, p1) - d0 / 2
    c = (b_ic - d0) / 2 - t
    q = S * Fw / (2 * t * fy)
    o["P5"] = min(a / (q + 2 * d0 / 3), c / (q + d0 / 3))           # ≥ 1 geçer
    g = P.delta_max(t_nom_dis) / 2
    M = Fw * ((t_dis + t_ic) / 2 + g)
    M_Rk = 1.5 * Wp * fyp
    o["P6"] = M_Rk / M
    o["P7"] = 1.0 / np.sqrt((M / M_Rk) ** 2 + (Fw / Fv_Rk) ** 2)
    Ms = Fws * ((t_dis + t_ic) / 2 + g)
    o["P8"] = 0.6 * t * d * fy / Fws
    o["P9"] = 0.8 * Wp * fyp / Ms
    sh = 0.591 * np.sqrt(P.E_MOD * Fws * (d0 - d) / (d * d * t))
    o["P10"] = 2.5 * fy / sh
    if o["P5"] < 1.0:
        o["P2"] = min(o["P2"], o["P3"])   # P2 yalnız P5 sağlanırsa geçerli
    return o


HEDEF_PIM = {"P1": 2.0, "P2": 2.0, "P3": 2.0, "P4": 2.0, "P5": 1.0, "P6": 2.0, "P7": 2.0,
             "P8": 1.0, "P9": 1.0, "P10": 1.0}


def pim_oran(o):
    """En kötü pim kontrolü: (oran = değer/hedef, P#). P5 (Tablo 3.9 geometrisi) tek başına kapı
    değildir: sağlanmazsa birleşim cıvata tipi sayılır ve P2 yerine P3 geçerlidir (pim_v12 içinde)."""
    k = min((x for x in o if x != "P5"), key=lambda x: o[x] / HEDEF_PIM[x])
    return o[k] / HEDEF_PIM[k], k


def pim_grup(v, g, F, F_ser):
    """Grup kademe pimi (teleskop eklem). Dikme: 125 mm adım, e1 = 45; Ø10 grupları: 25 mm, e1 = 32."""
    tel = v[g]
    d = tel.get("pim_d", v.get("pim_kademe_d", 10.0))
    t = P.t_tasarim(tel["t"])
    if g == "dikme":
        e1, p1 = P.E1_DIKME, P.DIKME_KADEME_ADIM
    else:
        e1, p1 = P.E1_D10, P.PERF_ADIM
    b_ic = tel["b0"] - 5 * (tel["n"] - 1)
    return pim_v12(F, F_ser, d, t, t, b_ic, e1, p1, tel["t"])


def pim_uc(v, F, F_ser, t_nom, b):
    d = v["pim_kol_d"]
    t = P.t_tasarim(t_nom)
    return pim_v12(F, F_ser, d, t, t, b, P.E1_D10, P.PERF_ADIM, t_nom)
