"""Ağırlık karar paketi — emniyet koşusu (Deniz Arslan, 2026-12-08).

Seçenekler (docs/agirlik-karar-paketi.md, Elif Demir dosya sahibi):
  0  çelik paket B (paketB_v0 tam koşusu VAR, yeniden koşulmaz; json okunur)
  1  Al 6082-T6 bacak + yatay kol, çelik X + dikme
  2  Al 6082-T6 X + bacak + yatay kol, çelik dikme
  2y 2 + X kaçıklık duyarlılığı (X □68 → çatal +9 mm: e_y 42/52/65 → 51/61/74, TAHMİN)
  3  modüllere ayırma: çerçeve 0 ile aynı (ayrım mevcut pimlerden) → yalnız el hesabı (aşağıda modul())
  5  ince dış dikme DD-L8: analiz/dis_dikme_fizibilite.py (12-07), json okunur

Yöntem: §13 (paketB_v0 zinciri: gerçek pim geometrisi, t_cor, v13 tam LC, LC-K4 olası, K-35, K-47 gerçek δ_max).
Bu scriptte eklenen: eleman (kesit) başına malzeme. Al üyelerde E 70 000, G 26 900 (EN 1999-1-1 3.2.5),
f_o 250 / f_u 290 (6082-T6 EP t ≤ 5, Tablo 3.2b — Elif, bellekten, DOĞRULANMADI). Rijitlik matrisinde (Model._k_yerel)
E ve G kesit başına; geometrik rijitlik E'den bağımsız → λ_sis doğru. Üye Ncr kademeli EI ile E_al. α (§13.1.4) Al üyede
f_o ile, ilk kusur L/200 + eklem kırığı (çelikle aynı; EN 1999 sınıf A kusurundan büyük → muhafazakâr, TAHMİN).
Kademe pimi ezilmesi (P2/P8) Al duvarında f_o/f_u ile (burçsuz); X burçlu (Ø16 dış) ise ezilme × 1,6 (ayrı satır).
Teleskop δ_max Al: dış ölçü toleransı ±0,35 (EN 755-9, Elif TAHMİN) ile K-47 formülü.
HAZ (kaynak varsa): uç kesitinde ρ_o,haz 0,50 → S_HAZ = 0,5·f_o·A_net,min / N_max (uç mafsallı, M ≈ 0).
Yerel burkulma sınıfı: β = (b − 2t)/t, EN 1999-1-1 Tablo 6.2 iç parça (sınıf A kaynaksız 11/16/22 ε, kaynaklı 9/13/18 ε;
ε = √(250/f_o); bellekten, DOĞRULANMADI). Sınıf 4 ise W_el kullanımı iyimser → uyarı.

Kullanım:
  python3 analiz/agirlik_paketi.py kos <secenek> <H> <M>     -> analiz/sonuclar/agirlik_paketi/kos_<sec>_<H>_<M>.json
  python3 analiz/agirlik_paketi.py hepsi                     -> bütün koşular + ozet.json
  python3 analiz/agirlik_paketi.py ozet                      -> ozet.json (koşulmuş json'lardan) + ekrana tablo
"""
import os, sys, json
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "analiz"))
import paketB_v0 as B                      # bütün paket B yamaları burada kurulur
from paketB_v0 import D, R, P, GEO, v13, V12
from cerceve import kare_boru, Model

SON = os.path.join(KOK, "analiz", "sonuclar", "agirlik_paketi")
os.makedirs(SON, exist_ok=True)

E_ST, G_ST = P.E_MOD, P.G_MOD
AL = {"ad": "EN AW-6082 T6", "E": 70000.0, "G": 26900.0, "fo": 250.0, "fu": 290.0, "rho_haz": 0.50,
      "rho": 2700.0, "tol": 0.35}
ST = {"ad": "S350GD+Z275", "E": E_ST, "G": G_ST, "fo": P.FY_BORU, "fu": P.FU_BORU, "rho_haz": 1.0,
      "rho": 7850.0, "tol": P.DELTA_TOL_DB}

# Al kesitleri (Elif, 2026-12-08 ofis: malzeme_alternatif.py rev 1)
AL_KES = {
    "diyag_kol": {"b_k": [60.0, 54.0, 48.0], "t_k": [2.5, 2.5, 2.5]},
    "x_capraz": {"b_k": [68.0, 61.2, 54.4], "t_k": [2.9, 2.9, 2.9]},
    "yatay_kol": {"b_k": [40.0, 35.6], "t_k": [1.7, 1.7]},
}
SECENEK = {
    "0": {"al": [], "ad": "çelik paket B"},
    "1": {"al": ["diyag_kol", "yatay_kol"], "ad": "Al bacak + kol"},
    "2": {"al": ["x_capraz", "diyag_kol", "yatay_kol"], "ad": "Al X + bacak + kol"},
    "2y": {"al": ["x_capraz", "diyag_kol", "yatay_kol"], "ad": "Al X + bacak + kol, X kaçıklık +9 (TAHMİN)", "dey": 9.0},
    # 3a: modül, X uç pim deliği aşınmış (boşluk 1,0): sway kusuru × (1 + u/φ0H), modul() → H1750 0,66
    "3a": {"al": [], "ad": "çelik + modül, X uç deliği aşınmış 1,0 mm (sway ×1,66)", "phi_k": 1.66},
}
AKTIF = {"al": []}


def mat(g):
    return AL if g in AKTIF["al"] else ST


# --- 1) varyant: Al gruplarının kesitleri -------------------------------------------------------------------------
_var_B = B.varyant_v0


def varyant_al(ic=True, pk=12.0):
    v = _var_B(ic, pk)
    for g in AKTIF["al"]:
        k = AL_KES[g]
        if g == "yatay_kol":
            v[g].update(b0=k["b_k"][0], t=min(k["t_k"]), n=len(k["b_k"]))
            v[g]["b_k"] = list(k["b_k"]); v[g]["t_k"] = list(k["t_k"])
        else:
            v[g]["b_k"] = list(k["b_k"]); v[g]["t_k"] = list(k["t_k"])
            v[g]["b0"] = k["b_k"][0]; v[g]["n"] = len(k["b_k"]); v[g]["t"] = min(k["t_k"])
    return v


D.varyant = varyant_al

# --- 2) kesit başına malzeme: kesit sözlüğüne E_oran / G_oran -----------------------------------------------------
_kes = GEO.kesitler


def kesitler_mat(tel, pd=P.PERF_D, grup=None):
    out = _kes(tel, pd, grup)
    if grup in AKTIF["al"]:
        out = [dict(s, E_oran=AL["E"] / E_ST, G_oran=AL["G"] / G_ST, mat="Al") for s in out]
    return out


GEO.kesitler = kesitler_mat
_k_yerel_orj = Model._k_yerel


def _k_yerel(self, s, L):
    eo, go = s.get("E_oran", 1.0), s.get("G_oran", 1.0)
    if eo == 1.0 and go == 1.0:
        return _k_yerel_orj(self, s, L)
    E0, G0 = self.E, self.G
    self.E, self.G = E0 * eo, G0 * go
    try:
        return _k_yerel_orj(self, s, L)
    finally:
        self.E, self.G = E0, G0


Model._k_yerel = _k_yerel
_an = V12._anahtar
V12._anahtar = lambda v, g: _an(v, g) + (g in AKTIF["al"], tuple(v[g].get("t_k", ())))
_ncr_orj = V12.ncr_eleman


def ncr_mat(v, g, H):
    return _ncr_orj(v, g, H) * (mat(g)["E"] / E_ST)


# --- 3) üye kontrolü: v12.eleman_kontrol ile aynı, f_o ve Ncr malzemeye göre -------------------------------------
def eleman_kontrol_mat(v, m, r, H, lam_sis):
    tb = GEO.teleskop_bilgi(v)
    adl = np.array([e["ad"] for e in m.eleman]); gr = np.array([e["grup"] for e in m.eleman])
    out = {}
    uc = r["uc"]
    Mloc = np.maximum(np.abs(uc[:, 4]) + np.abs(uc[:, 5]), np.abs(uc[:, 10]) + np.abs(uc[:, 11]))
    for uye in dict.fromkeys(adl):
        mm = adl == uye
        g = gr[mm][0]
        idx = np.where(mm)[0]
        fy = mat(g)["fo"]
        Nc = max(-r["N"][mm].min(), 0.0)
        M_I = float(Mloc[mm].max())
        smin = tb[g]["kesitler"][-1] if g in tb else m.eleman[idx[0]]["s"]
        A, W = smin["A_net"], smin["W_net"]
        sig_lin = max(abs(r["N"][i]) / m.eleman[i]["s"]["A_net"] + Mloc[i] / m.eleman[i]["s"]["W_net"] for i in idx)
        a_lin = fy / max(sig_lin, 1e-9)
        if Nc <= 1.0:
            out[uye] = {"grup": g, "alfa": a_lin, "Sb": np.inf, "Sbchi": np.inf, "N": -Nc, "M": M_I}
            continue
        if g == "dikme":
            Ncr = lam_sis * Nc
            ek = V12.eklem_kusuru(v, g); et = GEO.uye_boylari(v, V12.H_MAX)[g] / 200.0 + ek
        elif g in tb:
            Ncr = ncr_mat(v, g, H)
            ek = V12.eklem_kusuru(v, g); et = GEO.uye_boylari(v, V12.H_MAX)[g] / 200.0 + ek
        else:
            L = sum(np.linalg.norm(m.dugum[m.eleman[i]["j"]] - m.dugum[m.eleman[i]["i"]]) for i in idx)
            Ncr = np.pi ** 2 * mat(g)["E"] * smin["Iy"] / L ** 2
            ek = 0.0; et = L / 200.0
        al, kk = np.inf, idx[0]
        for i in idx:
            Ni = max(-r["N"][i], 0.0)
            si = m.eleman[i]["s"]
            if Ni <= 1.0:
                ai = fy / max(abs(r["N"][i]) / si["A_net"] + Mloc[i] / si["W_net"], 1e-9)
            else:
                ai = V12.alfa_kapali(Ni, Mloc[i], et, si["A_net"], si["W_net"], Ncr, fy=fy)
            if ai < al:
                al, kk = ai, i
        out[uye] = {"grup": g, "alfa": al, "Sb": al, "Sbchi": np.inf, "N": -Nc, "M": M_I, "Ncr": Ncr, "e_tot": et,
                    "A_min": float(A)}
        HAZ_N.setdefault(g, 0.0)
        HAZ_N[g] = max(HAZ_N[g], Nc, float(r["N"][mm].max()))
    return out


HAZ_N = {}
R._ek_orj = eleman_kontrol_mat           # R._ek → (paketB K-35 eşiği) → bu fonksiyon

# --- 4) kademe pimi: Al duvarında f_o / f_u ------------------------------------------------------------------------
_pg = V12.pim_grup


def pim_grup_mat(v, g, F, F_ser):
    if g not in AKTIF["al"]:
        return _pg(v, g, F, F_ser)
    fy0, fu0, e0 = P.FY_BORU, P.FU_BORU, P.E_MOD
    P.FY_BORU, P.FU_BORU = AL["fo"], AL["fu"]
    if HERTZ["al"]:   # P10 Hertz: çelik pim – Al duvar, E* = 2·E1·E2/(E1+E2) = 105 GPa (12-08 düzeltmesi)
        P.E_MOD = 2 * AL["E"] * E_ST / (AL["E"] + E_ST)
    try:
        return _pg(v, g, F, F_ser)
    finally:
        P.FY_BORU, P.FU_BORU, P.E_MOD = fy0, fu0, e0


V12.pim_grup = pim_grup_mat
# 12-08 ilk koşular (kos_1_*, kos_2_*, kos_2y_*) P10'u çelik E ile hesapladı (muhafazakâr; Al için × √2 = 1,414).
# Bundan sonraki koşular Al–çelik E* ile; json'da "pim_hertz_E" alanı hangisi olduğunu yazar.
HERTZ = {"al": os.environ.get("SMARTDECK_HERTZ_CELIK", "0") != "1"}


# --- 5) δ_max (K-47) Al toleransıyla -------------------------------------------------------------------------------
def dmax(bk, tk, tol):
    return max(bk[k] - bk[k + 1] + 2 * tol - 2 * 0.9 * tk[k] for k in range(len(bk) - 1))


def sinif_al(b, t, kaynakli):
    beta = (b - 2 * t) / t
    eps = np.sqrt(250.0 / AL["fo"])
    l1, l2, l3 = (9, 13, 18) if kaynakli else (11, 16, 22)
    s = 1 if beta <= l1 * eps else 2 if beta <= l2 * eps else 3 if beta <= l3 * eps else 4
    return round(beta, 1), s


# --- 6) kütle (boru; kademe boyu × nominal A × ρ), ünite başına ---------------------------------------------------
ADET = {"dikme": 2, "x_capraz": 2, "yatay_kol": 1, "diyag_kol": 2}


def boru_kg(v):
    tb = GEO.teleskop_bilgi(v)
    out = {}
    for g in ("x_capraz", "yatay_kol", "diyag_kol"):
        tel = v[g]; bk = tel.get("b_k") or [tel["b0"] - 5 * k for k in range(tel["n"])]
        tk = tel.get("t_k") or [tel["t"]] * len(bk)
        Ls = tb[g]["Ls"]
        out[g] = ADET[g] * sum(kare_boru(b, t)["A"] * Ls * 1e-9 * mat(g)["rho"] for b, t in zip(bk, tk))
    return out


def kos(sec, H, M):
    S = SECENEK[sec]
    AKTIF["al"] = list(S["al"])
    V12._NCR.clear(); HAZ_N.clear()
    for g in ("dikme", "x_capraz", "diyag_kol"):
        os.environ.pop(f"SMARTDECK_DMAX_{g.upper()}", None)
    dm = {}
    for g in AKTIF["al"]:
        if g == "yatay_kol":
            continue
        k = AL_KES[g]
        dm[g] = dmax(k["b_k"], k["t_k"], AL["tol"])
        os.environ[f"SMARTDECK_DMAX_{g.upper()}"] = f"{dm[g]:.3f}"
    ey = (B.EY_UST_A, B.EY_UST_B, B.EY_ALT)
    if S.get("dey"):
        B.EY_UST_A, B.EY_UST_B, B.EY_ALT = ey[0] + S["dey"], ey[1] + S["dey"], ey[2] + S["dey"]
    sw = V12.sway_phi
    if S.get("phi_k"):
        V12.sway_phi = lambda h, _k=S["phi_k"]: sw(h) * _k
    try:
        o = B.kos(H, M, True)
    finally:
        V12.sway_phi = sw
        B.EY_UST_A, B.EY_UST_B, B.EY_ALT = ey
        for g in dm:
            os.environ.pop(f"SMARTDECK_DMAX_{g.upper()}", None)
    v = D.varyant(True, 12.0)
    o["secenek"] = sec; o["secenek_ad"] = S["ad"]; o["al_gruplar"] = AKTIF["al"]
    o["dmax_al"] = dm
    o["pim_hertz_E"] = "Al-celik E* 105 GPa" if (HERTZ["al"] and S["al"]) else "celik 210 GPa"
    o["boru_kg"] = boru_kg(v)
    # HAZ uç kesiti (kaynaklı uç bağlantısı seçilirse) ve yerel burkulma sınıfı
    tb = GEO.teleskop_bilgi(v)
    o["haz"], o["sinif"] = {}, {}
    for g in AKTIF["al"]:
        Amin = min(s["A_net"] for s in tb[g]["kesitler"])
        N = HAZ_N.get(g, 0.0)
        o["haz"][g] = {"N_max_N": N, "A_net_min": Amin,
                       "S_HAZ": AL["rho_haz"] * AL["fo"] * Amin / max(N, 1.0)}
        k = AL_KES[g]
        o["sinif"][g] = {"kaynaksiz": [sinif_al(b, t, False) for b, t in zip(k["b_k"], k["t_k"])],
                         "kaynakli": [sinif_al(b, t, True) for b, t in zip(k["b_k"], k["t_k"])]}
    AKTIF["al"] = []
    fn = f"kos_{sec}_{int(H)}_{int(M)}.json"
    with open(os.path.join(SON, fn), "w") as f:
        json.dump(o, f, ensure_ascii=False, indent=1, default=float)
    return o


def modul(asinma=(0.5, 1.0)):
    """Seçenek 3: modüller mevcut pimlerden ayrılır (Elif/Emre 12-08: 4 × SD-PM-10 X uç pimi, 2 bacak alt burcu, kol).
    Çerçeve ve kesit değişmez → S değerleri seçenek 0 ile aynı. Değişen tek şey: sık sökülen X uç pim deliğinin
    aşınması. X iki ucu mafsallı → delik boşluğu X'in kendi burkulmasını etkilemez, ama X'in devreye girmeden önceki
    eksenel boşluğu e = 2·Δ, dikme tepesinde yanal kayma u = e / cos α (α: X'in yatayla açısı) üretir.
    Bu, dikme sway kusuru φ0·H'ye eklenir (§13.1, V12.sway_phi)."""
    v = D.varyant(True, 12.0)
    c = GEO.ic_mesafe(v)
    zxa, dzx, _ = GEO.zx(v)
    out = []
    for H in (1000.0, 1500.0, 1750.0):
        w = P.PALET_W - 2 * c
        h = (H - dzx) - zxa
        cosA = w / np.hypot(w, h)
        phi0H = V12.sway_phi(H) * H
        for d in asinma:
            u = 2 * d / cosA
            out.append({"H": H, "delik_bosluk_mm": d, "X_yatay_mm": w, "X_dusey_mm": h, "u_tepe_mm": u,
                        "phi0H_mm": phi0H, "artis_orani": u / phi0H})
    return out


KOSULAR = [("1", 1000, 750), ("1", 1500, 750), ("1", 1750, 250),
           ("2", 1000, 750), ("2", 1500, 750), ("2", 1750, 250),
           ("2y", 1750, 250), ("3a", 1750, 250), ("2", 1625, 750)]
B0 = {1000: "kos_1000_750.json", 1500: "kos_1500_750.json", 1750: "kos_1750_250.json"}


def satir(o):
    u = {g: o[f"uye_{g}"] for g in ("dikme", "x_capraz", "diyag_kol", "yatay_kol")}
    return {"H": o["H"], "M": o["M_UST"], "S_b": o["S_b"], "lam": o["lam"][0], "kaza": o["kaza"][0],
            "oran_guv": o["oran_guv"], "dikme_a": u["dikme"]["alfa"], "X_a": u["x_capraz"]["alfa"],
            "bacak_a": u["diyag_kol"]["alfa"], "kol_a": u["yatay_kol"]["alfa"],
            "pimX": o["pim_x_capraz"][0], "pimD": o["pim_dikme"][0], "pimB": o["pim_diyag_kol"][0],
            "haz": {g: h["S_HAZ"] for g, h in o.get("haz", {}).items()},
            "gecer": bool(D.sb_yeter(o) and o["S_b"][0] >= 3.0)}


def ozet():
    tab = {"0": []}
    for H, fn in B0.items():
        tab["0"].append(satir(json.load(open(os.path.join(KOK, "analiz", "sonuclar", "paketB_v0", fn)))))
    for sec, H, M in KOSULAR:
        p = os.path.join(SON, f"kos_{sec}_{H}_{M}.json")
        if os.path.exists(p):
            o = json.load(open(p))
            s = satir(o); s["boru_kg"] = o["boru_kg"]; s["sinif"] = o["sinif"]
            tab.setdefault(sec, []).append(s)
    with open(os.path.join(SON, "ozet.json"), "w") as f:
        json.dump(tab, f, ensure_ascii=False, indent=1, default=float)
    for sec, ss in tab.items():
        for s in ss:
            print(f"{sec:3s} H{int(s['H'])} {int(s['M'])}kg  S_b {s['S_b'][0]:.2f} ({s['S_b'][1]})  dik {s['dikme_a']:.2f} "
                  f"X {s['X_a']:.2f} bac {s['bacak_a']:.2f} kol {s['kol_a']:.2f} lam {s['lam']:.1f} kaza {s['kaza']:.2f} "
                  f"guv {s['oran_guv'][0]:.2f} pimX {s['pimX']:.2f} pimB {s['pimB']:.2f} HAZ {s['haz']} -> "
                  f"{'GEÇER' if s['gecer'] else 'RED'}")
    return tab


if __name__ == "__main__":
    kip = sys.argv[1]
    if kip == "kos":
        o = kos(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
        print(json.dumps(satir(o), ensure_ascii=False, default=float))
    elif kip == "modul":
        mo = modul()
        json.dump(mo, open(os.path.join(SON, "modul.json"), "w"), ensure_ascii=False, indent=1)
        for x in mo:
            print({k: round(val, 3) for k, val in x.items()})
    elif kip == "hepsi":
        for sec, H, M in KOSULAR:
            kos(sec, H, M)
        ozet()
    else:
        ozet()
