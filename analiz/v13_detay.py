"""v1.3 detay kontrolleri (kapalı form, FEA bekliyor): SD-BK-02 çatal kulak + kaynak + boru yüzü, SD-PM-02 yay gövdesi
kaynağı + boru yüzü, X kol-2 krank kaçıklığı (Kerem/Emre 2026-12-01: kol-2 düzlemi dikme ekseninden +52 mm), LC-K5 devrilme.
Uç kuvvetleri: v13 tam LC kümesinin (H = 1000 ve 1750) en büyük uç bileşkesi; doğrultu üye ekseni (mafsallı uç).
Dayanımlar karakteristik; f_u modlarında /1,25 (G2). Hedef S ≥ 2,0 (olası LC'ler zarfı).
Kaynaklar: EN 1993-1-8 Tablo 3.9/3.10 (pim/kulak), 4.5.3.3 (köşe kaynağı basit yöntem, β_w = 0,9), Tablo 7.13
(boyuna plaka–RHS yüzü), 7.5.2.1 / Tablo 7.11–7.14 (RHS başlık yüzü, β ≤ 0,85; CHS dal için × π/4). Ders kitabı
formülleri bu ortamda standart metninden yeniden okunamadı → formül biçimleri DOĞRULANMADI (Ayşe Koç denetimi).
Kullanım: python3 analiz/v13_detay.py <tarama_json_etiketi>  -> analiz/sonuclar/v13_detay_<etiket>.json
"""
import os, sys, json
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
import v12 as V12
import v13
from varyant_analiz import _uc_kuvvet

SON = os.path.join(KOK, "analiz", "sonuclar")
FY_SAC, FU_SAC = 355.0, 430.0          # S355MC (EN 10149-2) kulak sacı
BETA_W = 0.9
A_KAYNAK = 1.5                          # mm, Emre DÜZELTME 2026-12-01 (Kerem kalite kapısı D-2: a ≈ 0,7·t_boru)
KULAK = {"t": 4.0, "h": 40.0, "c": 40.0, "e": 22.0, "d0": 10.5, "d": 10.0}   # SD-BK-02 (arayuzler a1.2)
PM2 = {"D": 28.0, "L": 87.0, "F_yanal": 1000.0}   # SD-PM-02; yanal kaza kuvveti 1,0 kN serbest uçta (TAHMİN, K1b emsali)


def uc_kuvvetleri(v, Hler=(1000.0, 1750.0)):
    """Grup bazında en büyük uç bileşkesi ve en büyük basınç N (olası LC'ler) + LC adı."""
    out = {}
    for H in Hler:
        m, lab = GEO.cerceve_modeli(v, H)
        c = GEO.ic_mesafe(v)
        gr = np.array([e["grup"] for e in m.eleman])
        for ad, F, s in v13.lc_listesi(m, lab, c, H, bilgi=False):
            if s != "olasi":
                continue
            r = m.coz(F)
            for g, f in _uc_kuvvet(m, r).items():
                o = out.setdefault(g, {"F": 0.0, "N_bas": 0.0})
                if f > o["F"]:
                    o.update(F=f, LC=ad, H=H)
                nb = max(-r["N"][gr == g].min(), 0.0)
                if nb > o["N_bas"]:
                    o.update(N_bas=nb, LC_bas=ad, H_bas=H)
    return out


def aci(v, g, H):
    """Üyenin düşeyle açısı (rad) — boru yüzüne dik bileşen F·sinθ, paralel F·cosθ."""
    c = GEO.ic_mesafe(v)
    zxa, dzx, zd = GEO.zx(v)
    if g == "x_capraz":
        return np.arctan2(P.PALET_W - 2 * c, H - dzx - zxa)
    return np.arctan2((P.PALET_L - 2 * c) / 2, H - zd)


def kulak_kontrol(F, th, fy0=P.FY_BORU, t0=None, b0=60.0, n_dikme=0.3):
    """SD-BK-02 çift plaka, plaka başına F/2. Dönüş {kontrol: emniyet}."""
    k = KULAK
    t0 = P.t_tasarim(2.0) if t0 is None else t0
    Fp = F / 2
    Fn, Ft = Fp * np.sin(th), Fp * np.cos(th)        # boru yüzüne dik / paralel (z)
    o = {}
    o["ezilme plaka 1,5·t·d·fy"] = 1.5 * k["t"] * k["d"] * FY_SAC / Fp
    a = k["c"] - k["e"]; cc = k["h"] / 2
    q = 2.0 * Fp / (2 * k["t"] * FY_SAC)
    o["Tablo 3.9 a (≥1)"] = a / (q + 2 * k["d0"] / 3)
    o["Tablo 3.9 c (≥1)"] = cc / (q + k["d0"] / 3)
    o["net kesit plaka"] = (k["h"] - k["d0"]) * k["t"] * FY_SAC / Fp
    # kaynak: plaka başına iki dikiş × 40, a; dik bileşen düzgün, paralel bileşen kesme + moment Ft·e (dikiş boyunca doğrusal)
    Lw = 2 * k["h"]
    Ww = 2 * k["h"] ** 2 / 6
    f_w = np.hypot(Ft / Lw, Fn / Lw + Ft * k["e"] / Ww)          # N/mm
    Fw_Rk = A_KAYNAK * P.FU_BORU / (np.sqrt(3) * BETA_W) / P.GAMMA_FU
    o[f"kaynak a{A_KAYNAK} (N/mm {f_w:.0f})"] = Fw_Rk / f_w
    # boru yüzü (Tablo 7.13 boyuna plaka): N_Rk = k_m fy0 t0² (2h1/b0 + 4√(1−β)) / (1 − β), β = t1/b0
    beta = k["t"] / b0
    km = min(1.0, 1.3 * (1 - n_dikme))
    N_Rk = km * fy0 * t0 ** 2 * (2 * k["h"] / b0 + 4 * np.sqrt(1 - beta)) / (1 - beta)
    M_Rk = 0.5 * N_Rk * k["h"]
    o["boru yüzü (dik + moment, doğrusal etkileşim)"] = 1.0 / (Fn / N_Rk + Ft * k["e"] / M_Rk)
    return o, {"Fn_plaka": Fn, "Ft_plaka": Ft, "N_Rk_yuz": N_Rk, "M_Rk_yuz": M_Rk}


def pm2_kontrol(F=PM2["F_yanal"], t0=None, b0=60.0, fy0=P.FY_BORU):
    t0 = P.t_tasarim(2.0) if t0 is None else t0
    D, L = PM2["D"], PM2["L"]
    M = F * L
    W_w = np.pi * (D / 2) ** 2 * A_KAYNAK
    s_w = np.hypot(M / W_w, F / (np.pi * D * A_KAYNAK))
    f_wRk = P.FU_BORU / (np.sqrt(3) * BETA_W) / P.GAMMA_FU
    beta = D / b0; eta = beta
    Mip = np.pi / 4 * fy0 * t0 ** 2 * D * (1 / (2 * eta) + 2 / np.sqrt(1 - beta) + eta / (1 - beta))
    return {f"kaynak a{A_KAYNAK} (σ_w {s_w:.0f} MPa)": f_wRk / s_w,
            "boru yüzü moment (CHS dal, ×π/4)": Mip / M, "M_Ed_Nmm": M, "F_izin_S2_N": F * min(f_wRk / s_w, Mip / M) / 2}


def krank_x(v, N, e=52.0, H=1750.0):
    """X kol-2 uç krankı: N·e uç momenti, üye boyunca sabit (muhafazakâr), §13.1.4 α. Dış kademe kesiti."""
    tb = GEO.teleskop_bilgi(v)["x_capraz"]
    s = tb["kesitler"][0]; smin = tb["kesitler"][-1]
    Ncr = V12.ncr_eleman(v, "x_capraz", H)
    Lg = GEO.uye_boylari(v, V12.H_MAX)["x_capraz"]
    et = Lg / 200.0 + V12.eklem_kusuru(v, "x_capraz")
    return {"alfa_kaciksiz": V12.alfa_kapali(N, 0.0, et, smin["A_net"], smin["W_net"], Ncr),
            "alfa_krank_dis": V12.alfa_kapali(N, N * e, et, s["A_net"], s["W_net"], Ncr),
            "alfa_krank_ic": V12.alfa_kapali(N, N * e, et, smin["A_net"], smin["W_net"], Ncr)}


if __name__ == "__main__":
    et = sys.argv[1]
    with open(os.path.join(SON, f"tarama_{et}.json")) as f:
        v = json.load(f)["v"]
    uk = uc_kuvvetleri(v)
    out = {"etiket": et, "a_kaynak": A_KAYNAK, "uc_kuvvetleri": uk}
    for g, Hk in (("x_capraz", 1000.0), ("diyag_kol", 1000.0)):
        th = aci(v, g, Hk)               # alçak H: üye daha yatık -> boru yüzüne dik bileşen büyük (muhafazakâr)
        o, ek = kulak_kontrol(uk[g]["F"], th)
        out[f"SD-BK-02 {g}"] = {"F_N": uk[g]["F"], "LC": uk[g]["LC"], "teta_deg": np.degrees(th), **o, **ek}
    out["SD-PM-02"] = pm2_kontrol()
    out["X kol-2 krank e=52"] = {"N_bas": uk["x_capraz"]["N_bas"], "LC": uk["x_capraz"].get("LC_bas"),
                                 **krank_x(v, uk["x_capraz"]["N_bas"])}
    with open(os.path.join(SON, f"v13_detay_{et}.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=float))
