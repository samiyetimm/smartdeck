"""Paket B v0 dondurma koşusu — Deniz Arslan, 2026-12-07.

Taban: analiz/revD_H1750.py (gerçek pim geometrisi, t_cor, v13 tam LC kümesi, LC-K4 OLASI).
Bu scriptte eklenenler (K-34…K-42):
  - K-41: kesitler YALNIZ cad/parametreler.py'den (DK1_B/DK1_T, DK2_B/DK2_T, XC_*, BC_*, KL_*). Bulunamayan değer
    paket B karar değeriyle doldurulur ve çıktıda "PARAM_YOK" diye listelenir.
  - K-35: göreli basınç eşiği (|N| < %1 N_pl → eğilme üyesi) YALNIZ yatay kola; dikme, X, bacak her zaman basınç üyesi.
  - K-36: teleskop maks çap boşluğu δ_max gerçek kademe adımıyla (b_k − b_k+1 + 2·0,25 − 2·0,9·t_dış); revD/v12 adımı
    5 mm sabit alıyordu (dikme δ 1,0 ↔ gerçek 2,6). Eklem kırığı (§13.1.1) ve pim P6/P9 boşluğu buna göre.
  - Kaçıklıklar CAD'den (Emre 2026-12-07): üst A (kol-2, D-3) e_y 42 e_x 55; üst B (kol-1, D-1) e_y 51 e_x 0;
    alt A kol-1 e_y 65; alt B kol-2 e_y 65 e_x 55.
  - Kuvvet zarfı (burkulmasız hızlı çözüm): X uç kuvvetleri (R-17), düğüm bacak kuvvetleri (KL-01), kol uç kuvvetleri.
Kullanım:
  python3 analiz/paketB_v0.py kos <H> <M_kg> [dmax=1|0]     -> analiz/sonuclar/paketB_v0/kos_<H>_<M>[_d0].json
  python3 analiz/paketB_v0.py kuvvet <H> <M_kg>             -> analiz/sonuclar/paketB_v0/kuvvet_<H>_<M>.json
"""
import os, sys, json
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "analiz"))
import revD_H1750 as D
from revD_H1750 import R, P, GEO, v13, V12
from cerceve import kare_boru

SON = os.path.join(KOK, "analiz", "sonuclar", "paketB_v0")
os.makedirs(SON, exist_ok=True)

# CAD kaçıklıkları (Emre, 2026-12-07 BİLGİ; parametreler.py'ye işlenince oradan okunur)
EY_UST_A, EY_UST_B, EY_ALT, EX2 = 42.0, 52.0, 65.0, 55.0   # B 51 → 52 (Emre 12-07, kovan □72×3)
PARAM_YOK = []


def _p(ad, yedek):
    if hasattr(P, ad):
        return getattr(P, ad)
    PARAM_YOK.append(f"{ad} (yedek {yedek})")
    return yedek


def kesitler_v0():
    """K-41: kesit tablosu parametreler.py'den."""
    dk = {"b_k": [float(_p("DK1_B", 70.0)), float(_p("DK2_B", 63.4))],
          "t_k": [float(_p("DK1_T", 2.5)), float(_p("DK2_T", 2.5))]}
    xb0, xad, xn = float(_p("XC_B0", 50.0)), float(_p("XC_ADIM", 6.0)), int(_p("XC_N", 3))
    xt = _p("XC_T_K", None)
    if xt is None:
        xt = [float(_p("XC_T", 2.5))] * xn
        xt[-1] = float(_p("XC3_T", 3.0))
    x = {"b_k": [xb0 - k * xad for k in range(xn)], "t_k": [float(a) for a in xt]}
    bb0, bn = float(_p("BC_B0", xb0)), int(_p("BC_N", xn))
    bt = _p("BC_T_K", None) or [float(_p("BC_T", 2.5))] * bn
    b = {"b_k": [bb0 - k * xad for k in range(bn)], "t_k": [float(a) for a in bt]}
    kol = {"b0": float(_p("KL_B0", 40.0)), "t": float(_p("KL_T", 1.5)), "n": int(_p("KL_N", 2)),
           "adim": float(_p("KL_ADIM", 5.0))}
    return {"dikme": dk, "x_capraz": x, "diyag_kol": b, "yatay_kol": kol}


def varyant_v0(ic=True, pk=12.0):
    v = D._varyant_orj(ic, pk)
    K = kesitler_v0()
    for g in ("dikme", "x_capraz", "diyag_kol"):
        v[g]["b_k"] = K[g]["b_k"]; v[g]["t_k"] = K[g]["t_k"]
        v[g]["b0"] = K[g]["b_k"][0]; v[g]["n"] = len(K[g]["b_k"])
        v[g]["t"] = min(K[g]["t_k"])          # pim kontrolleri en ince duvar (muhafazakâr, revD kuralı)
    kl = K["yatay_kol"]
    v["yatay_kol"].update(b0=kl["b0"], t=kl["t"], n=kl["n"])
    return v


if not hasattr(D, "_varyant_orj"):
    D._varyant_orj = D.varyant
D.varyant = varyant_v0

# --- K-36: gerçek kademe adımıyla δ_max ------------------------------------------------------------------------
DMAX = {"acik": True}
_dmax_orj = P.delta_max


def dmax_grup(v, g):
    ov = os.environ.get(f"SMARTDECK_DMAX_{g.upper()}")      # duyarlılık: ör. SMARTDECK_DMAX_X_CAPRAZ=1.0
    if ov:
        return float(ov)
    tel = v[g]
    bk = tel.get("b_k"); tk = tel.get("t_k", [tel["t"]] * tel["n"])
    if not bk or len(bk) < 2:
        return _dmax_orj(tel["t"], 5.0)
    return max(bk[k] - bk[k + 1] + 2 * P.DELTA_TOL_DB - 2 * 0.9 * tk[k] for k in range(len(bk) - 1))


_ekk_orj = V12.eklem_kusuru


def _eklem_kusuru(v, g, H=V12.H_MAX):
    if not DMAX["acik"]:
        return _ekk_orj(v, g, H)
    tb = GEO.teleskop_bilgi(v)[g]
    tel = v[g]
    if tel["n"] < 2:
        return 0.0
    L = GEO.uye_boylari(v, H)[g]
    xs, ov = V12.eklem_konumlari(tb, L)
    return V12.kirik_sapma(L, xs, [dmax_grup(v, g) / ov] * len(xs))


V12.eklem_kusuru = _eklem_kusuru
_pg_rev = V12.pim_grup


def _pim_grup(v, g, F, F_ser):
    if DMAX["acik"] and v[g].get("b_k"):
        d = dmax_grup(v, g)
        P.delta_max = lambda t, adim=5.0: d
    try:
        return _pg_rev(v, g, F, F_ser)
    finally:
        P.delta_max = _dmax_orj


V12.pim_grup = _pim_grup


# --- K-35: göreli eşik yalnız yatay kol -------------------------------------------------------------------------
def _ek_k35(v, m, r, H, lam):
    out = R._ek(v, m, r, H, lam)
    for x in out.values():
        if x["grup"] == "yatay_kol" and -0.01 * D._grup_Npl(v, x["grup"]) < x["N"] < 0:
            x["N_orj"] = x["N"]; x["N"] = 0.0
    return out


D._ek_goreli = _ek_k35          # D.kos bunu V12.eleman_kontrol'e bağlar


def kos(H, M, dmax=True):
    DMAX["acik"] = dmax
    D.CFG["EX2"] = EX2
    o = D.kos(H, M, EY_UST_A, EY_ALT, True, 12.0, EY_UST_B)
    o["kesitler"] = kesitler_v0(); o["PARAM_YOK"] = sorted(set(PARAM_YOK)); o["dmax_K36"] = dmax
    v = D.varyant(True, 12.0)
    o["dmax"] = {g: dmax_grup(v, g) if dmax else _dmax_orj(v[g]["t"]) for g in ("dikme", "x_capraz", "diyag_kol")}
    return o


# --- kuvvet zarfı (burkulmasız) -----------------------------------------------------------------------------------
def kuvvet(H, M):
    D.CFG.update(EY_UST=EY_UST_A, EY_UST_B=EY_UST_B, EY_ALT=EY_ALT, EX2=EX2)
    R.kur("gercek", True)
    V12.eleman_kontrol = D._ek_goreli
    GEO.cerceve_modeli = D.cerceve_revD; v13.GEO.cerceve_modeli = D.cerceve_revD
    v = D.varyant(True, 12.0)
    m, lab = D.cerceve_revD(v, H)
    c = GEO.ic_mesafe(v)
    X = np.array(m.dugum)
    uyeler = {}
    for n, e in enumerate(m.eleman):
        if e.get("grup") in ("x_capraz", "diyag_kol", "yatay_kol"):
            uyeler.setdefault(e["ad"], []).append(n)
    out = {"H": H, "M": M, "x": {}, "dugum": {}, "lc": []}
    for ad, F, sinif in v13.lc_listesi(m, lab, c, H, M, bilgi=False):
        if sinif not in ("olasi", "kaza"):
            continue
        r = m.coz(F)
        Nn = r["N"]
        satir = {"ad": ad, "sinif": sinif, "X": {}, "dug": {}}
        out["lc"].append(satir)
        # X: üye boyunca N sabit (iki ucu mafsallı). Üst uç = en yüksek z.
        for u, ns in uyeler.items():
            if not u.startswith("X çapraz"):
                continue
            N = float(Nn[ns[0]])
            p = np.array([X[m.eleman[k]["i"]] for k in ns] + [X[m.eleman[k]["j"]] for k in ns])
            ust = p[np.argmax(p[:, 2])]; alt = p[np.argmin(p[:, 2])]
            d = (ust - alt) / np.linalg.norm(ust - alt)
            tepe = "A" if ust[1] < P.PALET_W / 2 else "B"
            if ust[0] > P.PALET_L / 2:
                tepe = "B" if tepe == "A" else "A"
            kayit = out["x"].setdefault(u, {"tepe_ust": tepe, "yon": d.round(4).tolist(),
                                            "olasi": [0, 0, "", "", 0], "kaza": [0, 0, "", "", 0]})
            satir["X"][u] = [N, tepe]
            z = kayit[sinif]
            if N < z[0]: z[0], z[2] = N, ad
            if N > z[1]: z[1], z[3] = N, ad
        # düğüm: kol{u}_dug koordinatına değen bacak elemanları
        for kk in (1, 2):
            pn = X[lab[f"kol{kk}_dug"]]
            Fs = []
            for u, ns in uyeler.items():
                if not u.startswith("Diyagonal"):
                    continue
                for k in ns:
                    e = m.eleman[k]
                    for a, b in ((e["i"], e["j"]), (e["j"], e["i"])):
                        if np.linalg.norm(X[a] - pn) < 1e-6:
                            uvec = (X[b] - X[a]) / np.linalg.norm(X[b] - X[a])
                            Fs.append((u, float(Nn[k]), (float(Nn[k]) * uvec).tolist()))
            if len(Fs) != 2:
                continue
            F1, F2 = np.array(Fs[0][2]), np.array(Fs[1][2])
            # pim eğilmesi: plaka merkezleri ±s, dil merkezleri ±5 (Ayşe A3: diller ±1…9, çatal iç 19 +0,5/0)
            s, yd = (19.5 / 2 + 2.0), 5.0
            Mmax = 0.0
            for Fa, Fb in ((F1, F2), (F2, F1)):
                Rp = (Fa * (s + yd) + Fb * (s - yd)) / (2 * s)
                Rm = Fa + Fb - Rp
                Mmax = max(Mmax, np.linalg.norm(Rp) * (s - yd), np.linalg.norm(Rm) * (s - yd))
            Rz = float((F1 + F2)[2]); Rx = float((F1 + F2)[0])   # Rz > 0: bacaklar düğümü YUKARI iter (manşon alt yüzüne basınç)
            satir["dug"][f"kol{kk}"] = {"Rx": Rx, "Rz": Rz, "M_pim": Mmax, "N1": Fs[0][1], "N2": Fs[1][1]}
            kay = out["dugum"].setdefault(f"kol{kk}", {})
            z = kay.setdefault(sinif, {"M_pim": [0, ""], "R": [0, ""], "Rz_asagi": [0, ""], "Rx": [0, ""], "Rz_yukari": [0, ""],
                                       "Fbacak": [0, ""], "Fbacak_cekme": [0, ""]})
            Rres = float(np.linalg.norm(F1 + F2))
            for key, val in (("M_pim", Mmax), ("R", Rres), ("Rz_asagi", -Rz), ("Rz_yukari", Rz), ("Rx", abs(Rx)),
                             ("Fbacak", -min(Fs[0][1], Fs[1][1])), ("Fbacak_cekme", max(Fs[0][1], Fs[1][1]))):
                if val > z[key][0]:
                    z[key] = [val, ad]
    return out


def _yaz(o, fn):
    with open(os.path.join(SON, fn), "w") as f:
        json.dump(o, f, ensure_ascii=False, indent=1, default=float)


if __name__ == "__main__":
    kip, H, M = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    if kip == "kos":
        dm = (sys.argv[4] != "0") if len(sys.argv) > 4 else True
        ek = "".join(f"_{g[:3]}{os.environ[f'SMARTDECK_DMAX_{g.upper()}']}" for g in ("dikme", "x_capraz", "diyag_kol")
                     if os.environ.get(f"SMARTDECK_DMAX_{g.upper()}"))
        eb = os.environ.get("SMARTDECK_EYB")
        if eb:
            EY_UST_B = float(eb); ek += f"_B{eb}"
        _yaz(kos(H, M, dm), f"kos_{int(H)}_{int(M)}{'' if dm else '_d0'}{ek}.json")
        o = json.load(open(os.path.join(SON, f"kos_{int(H)}_{int(M)}{'' if dm else '_d0'}{ek}.json")))
    else:
        o = kuvvet(H, M)
        _yaz(o, f"kuvvet_{int(H)}_{int(M)}.json")
    print(json.dumps(o, ensure_ascii=False, indent=1, default=float)[:3000])
