"""Rev C detay kontrolleri, R-15 kuvvetleriyle (revC_R15.py çerçeve json'larından) — Deniz Arslan, 2026-12-05.
Formüller revB_detay.py'den (akma çizgisi yüz dayanımı, Tablo 3.9, kaynak basit yöntem); geometri §17.1:
  - halka b0 = 76 (§17.1-3), halka sacı t 3,0 −0/+0,2 → t_tas = 3,0 − 0,04 = 2,96 (rev C); rev B ±%10 → t_cor = 2,80.
  - rev B: halka alt ucu z 10, X plakası z 20–80 → serbest kenar a = 10.
  - rev C: halka alt ucu z 3, taban plakasına a2 kaynaklı. Alt sınır: serbest kenar a = 17 (kaynağı yok say);
    beklenen: kaynaklı kenar ≈ ankastre → iki uçta yayılımlı mekanizma ("iki", TAHMİN, FEA/test 6 bekliyor).
  - X açısı gerçek pim geometrisinden: tanθ = 616 / (H − 30 − 50).
  - BK-05: e_x = 55 (X-4). Sırtsız kutu (R-20): kutu kesiti yerine iki plaka (dış + iç, t4) — kutu kesiti kontrolü
    çıkarıldı, plakalar ayrı ayrı (TAHMİN geometri: plaka 60 × t4, kol e = 42).
  - Bacak dili t8 × b25, delik Ø10,5, e1 = e2 = 12,5 (Emre): Tablo 3.4 ezilme, Tablo 3.9 geometri, kesme çıkışı.
  - X alt ucu kaçık burç 8 mm (R-18): ΔM = F·8; X üyesine etkisi α' = 1/(1/α + |N|·8/(W·f_y)) (tutucu).
Kullanım: python3 analiz/revC_detay.py  -> analiz/sonuclar/revC_detay.json
"""
import os, sys, json
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "analiz"))
import revB_detay as RB

SON = os.path.join(KOK, "analiz", "sonuclar")


def yukle(H, kip="gercek"):
    with open(os.path.join(SON, f"revC_cerceve_H{H}_{kip}.json")) as f:
        return json.load(f)


def teta(H):
    return np.arctan(616.0 / (H - 30.0 - 50.0))


def kulak(F, th, t, uc):
    RB.B0_M, RB.T_M = 76.0, t
    o, ek = RB.kulak_bk03(F, th, uc_a=uc)
    return o["manşon yüzü (çekme, halka ucu a=10)"], o, ek


def bk05(F, ths, t, uc):
    RB.B0_M, RB.T_M, RB.E_X = 76.0, t, 55.0
    o, ek = RB.kutu_bk05(F, ths)
    # manşon +x yüzü kenar koşulu
    N = RB.yuz_NRk(76.0, t, RB.H_K, RB.T_K, uc=uc)
    o["manşon +x yüzü"] = N / ek["P_cek_N"]
    o.pop("manşon +x yüzü (moment çifti çekme, a=10)")
    o.pop("kutu kesiti (von Mises)")
    # sırtsız (R-20): dış plaka tek başına düzlem dışı moment; plaka 60 (z) × t4, kök kesiti W = 60·4²/6 (zayıf eksen)
    # — kuvvet yarısı (F/2) pim noktasında, kol 42 mm (manşon yüzünden pime): M = F/2 · 42 kök eğilmesi zayıf eksende DEĞİL,
    # plaka düzleminde (kuvvet y–z düzleminde, plaka y–z düzleminde) → güçlü eksen W = 4·60²/6.
    Fp = F / 2
    W_g = RB.T_K * RB.H_K ** 2 / 6
    o["sırtsız dış plaka kökü (güçlü eksen, bilgi)"] = RB.FY_SAC / (Fp * 42.0 / W_g + Fp / (RB.T_K * RB.H_K))
    return o, ek


def dil(F, t=8.0, b=25.0, e1=12.5, d0=10.5, d=10.0, fy=355.0, fu=430.0):
    e2 = b / 2
    k1 = min(2.8 * e2 / d0 - 1.7, 2.5); ab = min(e1 / (3 * d0), 1.0)
    Fb = k1 * ab * fu * d * t / 1.25
    a = e1 - d0 / 2
    o = {"ezilme Tablo 3.4 (γM2 1,25)": Fb / F,
         "kesme çıkışı 2·a·t·fy/√3": 2 * a * t * fy / np.sqrt(3) / F,
         "net kesit (b−d0)·t·fu/1,25": (b - d0) * t * fu / 1.25 / F,
         "Tablo 3.9 a (≥1, S=2 dahil)": a / (2 * F / (2 * t * fy) + 2 * d0 / 3),
         "Tablo 3.9 c (≥1, S=2 dahil)": (e2 - d0 / 2) / (2 * F / (2 * t * fy) + d0 / 3),
         "e1/d0 (min 1,2)": e1 / d0, "e2/d0 (min 1,2)": e2 / d0}
    # Tablo 3.9 a ≥ 1 için gereken e1
    o["gereken e1 (Tablo 3.9, S=2)"] = 2 * F / (2 * t * fy) + 2 * d0 / 3 + d0 / 2
    return o


def x_kacik_burc(uye, b=50.0, t=(2.5 - 0.04) * 90 / 95, e=8.0, fy=350.0):
    bi = b - 2 * t
    I = (b ** 4 - bi ** 4) / 12; W = I / (b / 2)
    N = abs(uye["N_N"])
    al = uye["alfa"]
    return {"W_mm3": W, "dM_Nmm": N * e, "alfa_once": al, "alfa_sonra": 1 / (1 / al + N * e / (W * fy)),
            "oran_sonra": 1 / (1 / al + N * e / (W * fy)) / (3.0 if uye["basinc"] else 2.0)}


if __name__ == "__main__":
    R = {H: yukle(H) for H in (1000, 1750)}
    Re = {H: yukle(H, "eksen") for H in (1000, 1750) if os.path.exists(os.path.join(SON, f"revC_cerceve_H{H}_eksen.json"))}
    Fx = max(R[H]["uc_x_capraz"]["F_N"] for H in R)
    Fb = max(R[H]["uc_diyag_kol"]["F_N"] for H in R)
    th = [teta(1000), teta(1750)]
    out = {"F_X_uc_N": Fx, "F_bacak_uc_N": Fb, "teta_deg": [float(np.degrees(t)) for t in th],
           "X_kuvvet_orani_gercek/eksen": {H: R[H]["uc_x_capraz"]["F_N"] / Re[H]["uc_x_capraz"]["F_N"] for H in Re}}
    vak = {"rev B (z10, t ±%10 → 2,80, a=10)": (2.80, 10.0),
           "rev B nominal (t 2,96, a=10)": (2.96, 10.0),
           "rev C alt sınır (t 2,96, kaynak yok say, a=17)": (2.96, 17.0),
           "rev C kaynaklı (t 2,96, iki uç yayılım, TAHMİN)": (2.96, "iki")}
    out["X kulak yüzü"] = {k: kulak(Fx, th[0], t, uc)[0] for k, (t, uc) in vak.items()}
    out["bacak kulak yüzü"] = {k: kulak(Fb, teta(1000), t, uc)[0] for k, (t, uc) in vak.items()}  # bacak açısı TAHMİN = X açısı
    _, o, ek = kulak(Fx, th[0], 2.96, "iki")
    out["X kulak diğer (rev C)"] = {a: b for a, b in o.items() if "manşon yüzü" not in a}
    out["BK-05"] = {}
    for k, (t, uc) in vak.items():
        o, ek = bk05(Fx, th, t, uc)
        out["BK-05"][k] = o["manşon +x yüzü"]
    o, ek = bk05(Fx, th, 2.96, "iki")
    out["BK-05 diğer (rev C)"] = {**{a: b for a, b in o.items() if a != "manşon +x yüzü"}, **ek}
    out["bacak dili t8"] = dil(Fb)
    out["X alt ucu kaçık burç (R-18)"] = {H: x_kacik_burc(R[H]["uye_x_capraz"]) for H in R}
    out["cerceve"] = {H: {k: R[H][k] for k in ("alfa_min_olasi", "S_b_olasi", "lam_olasi", "oran_tum_kaza", "Rz_min",
                                                 "pim_dikme", "pim_x_capraz")} for H in R}
    with open(os.path.join(SON, "revC_detay.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=float))
