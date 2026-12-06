"""Paket B v0 detay hesapları — Deniz Arslan, 2026-12-07. Kuvvetler: analiz/sonuclar/paketB_v0/kuvvet_*.json
(paketB_v0.py kuvvet; olası LC'ler S ≥ 2,0, kaza LC'leri S ≥ 1,0, karakteristik dayanım, f_u modlarında /γ_fu 1,25).

R-17  SD-DK-03A/B X üst çatalı → kovan. Geometri Emre 2026-12-07 (D-1 B tepe: çatal kovan yüzünde x 26,5–43,5, pim
      yüzden 16, z' −30, h 42 kaynak; D-3 A tepe: çatal x 81,5–98,5 kovana değmiyor, kol kulağı #2 (t4, x 70–107,
      z' −47…0) + kapak t3 üzerinden; pim x 90 → kovan +x yüzünden 20).
      Kovan yüzü: EN 1993-1-8 Tablo 7.11/7.13 boyuna levha (N_Rk = fy t0²/(1−β)(2h1/b0 + 4√(1−β)), M_ip = 0,5 N h1);
      iki levhalı çatal tek levha grubu (β = dış genişlik/b0) → geçerlilik aralığı dışı (β ≤ 0,2): TAHMİN, FEA İP-9.
KL-01 düğüm manşonu □44×2 L60 (K-38) + 2 × t4 plaka (y ±9,5…13,5, L40) + Ø10 düğüm pimi, pim kol ekseninden 40 aşağı
      (manşon alt yüzünden 18).
X uç pimi Ø10 / çatal t4 / dil t8 (K-39).
Kullanım: python3 analiz/paketB_v0_detay.py   -> analiz/sonuclar/paketB_v0/detay.json
"""
import os, sys, json, glob
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SON = os.path.join(KOK, "analiz", "sonuclar", "paketB_v0")

FY_B, FU_B = 350.0, 420.0          # S350GD boru (kovan, manşon)
FY_PL, FU_PL = 235.0, 360.0        # plaka/kapak S235 (TAHMİN, muhafazakâr; resimde malzeme teyidi)
FYP, FUP = 340.0, 600.0            # C45+N pim (TAHMİN)
GFU, BW = 1.25, 0.8
TK = 0.04                          # Z275 payı
fvw = FU_B / (np.sqrt(3) * BW) / GFU   # köşe kaynak karakteristik (yönsüz basit yöntem), /γ_fu
W10 = np.pi * 10 ** 3 / 32
A10 = np.pi * 25


def levha(b0, t0, bw, h1, fy=FY_B):
    """Boyuna levha (grup) → kare boru yüzü: (N_Rk, M_ip,Rk)."""
    be = min(bw / b0, 0.95)
    N = fy * t0 ** 2 / (1 - be) * (2 * h1 / b0 + 4 * np.sqrt(1 - be))
    return N, 0.5 * N * h1


def kuvvetler():
    out = []
    for f in sorted(glob.glob(os.path.join(SON, "kuvvet_*.json"))):
        out.append(json.load(open(f)))
    return out


def r17(K, kovan):
    b0, tn = kovan
    t0 = tn - TK
    s = {"kovan": f"□{b0:g}×{tn:g}"}
    aw = 1.5 * np.sqrt(2)
    NB, MB = levha(b0, t0, 17.0 + 2 * aw, 42.0)          # D-1 iki levha, dış genişlik 17 + dikiş
    NA, MA = levha(b0, t0, 4.0 + 2 * aw, 47.0)           # D-3 kol kulağı #2 (tek levha t4, h 47)
    Mkapak = 120 * 3.0 ** 2 / 4 * FY_PL                  # kapak t3 genişlik 120, x 70 kesitinde plastik (TAHMİN)
    s.update(N_yuz_B=NB, M_ip_B=MB, N_kulak_A=NA, M_ip_A=MA, M_kapak=Mkapak)
    en = {"B_kapakli": [9e9, ""], "B_kapaksiz": [9e9, ""], "A": [9e9, ""], "A_kulak_yalniz": [9e9, ""],
          "B_dikis_yuz": [9e9, ""], "kapak_dikis": [9e9, ""], "A_dikis_kulak": [9e9, ""]}
    for k in K:
        for lc in k["lc"]:
            hedef = 2.0 if lc["sinif"] == "olasi" else 1.0
            for u, (N, tepe) in lc["X"].items():
                yon = k["x"][u]["yon"]
                F = abs(N); Fz = abs(yon[2]) * F; Fy = abs(yon[1]) * F
                if F < 1.0:
                    continue
                tag = f'H{int(k["H"])}/{int(k["M"])} {lc["ad"]} {u}'

                def kay(key, S):
                    S = S / hedef
                    if S < en[key][0]:
                        en[key] = [S, tag]
                if tepe == "B":
                    Mc = abs(16 * Fz - 30 * Fy)                     # köşe etrafı: kesmeler kapak + yüz dikişine
                    kay("B_kapakli", MB / max(Mc, 1e-9))
                    Mw = abs(16 * Fz - 9 * Fy)                      # kapaksız: yüz dikiş ağırlık merkezi (z' −21)
                    kay("B_kapaksiz", 1.0 / (Fy / NB + Mw / MB))
                    Aw = 4 * 1.5 * (42 - 3); Ww = 4 * 1.5 * 39 ** 2 / 6
                    kay("B_dikis_yuz", fvw / np.hypot(Fz / Aw, Mc / Ww))
                    kay("kapak_dikis", fvw * 4 * 2.0 * (30 - 4) / Fy)
                else:
                    Me = Fz * 20.0                                  # pim x 90 ↔ kovan +x yüzü x 70
                    kay("A", (MA + Mkapak) / Me)
                    kay("A_kulak_yalniz", MA / Me)
                    Aw = 4 * 2.0 * (30 - 4)                         # X plakası–kulak #2 (çentik 16 düşülmüş)
                    kay("A_dikis_kulak", fvw * Aw / F)
    s["S"] = en
    return s


def kl01(K):
    b0, t0 = 44.0, 2.0 - TK
    N, Mip = levha(b0, t0, 27.0, 40.0)                       # iki plaka dış genişlik 27 (dikiş payı yok: muhafazakâr)
    en = {"manson_yuz": [9e9, ""], "plaka_dikis": [9e9, ""], "manson_kol_dikis": [9e9, ""], "pim_P6": [9e9, ""],
          "pim_P1": [9e9, ""], "plaka_ezilme_P3": [9e9, ""]}
    Fv = min(0.6 * A10 * FUP / GFU, A10 * FYP / np.sqrt(3))
    a = 1.4; Aw = 4 * a * 37; Ww = 4 * a * 37 ** 2 / 6
    d0 = 10.5; e1 = 20.0; k1 = 2.5; ab = min(e1 / (3 * d0), FUP / FU_PL, 1.0)
    for k in K:
        for lc in k["lc"]:
            hedef = 2.0 if lc["sinif"] == "olasi" else 1.0
            for kol, d in lc["dug"].items():
                Rx, Rz, Mp = abs(d["Rx"]), abs(d["Rz"]), d["M_pim"]
                R = np.hypot(Rx, Rz)
                if R < 1.0:
                    continue
                tag = f'H{int(k["H"])}/{int(k["M"])} {lc["ad"]} {kol}'

                def kay(key, S):
                    S = S / hedef
                    if S < en[key][0]:
                        en[key] = [S, tag]
                Mf = Rx * 18.0
                kay("manson_yuz", 1.0 / (Rz / N + Mf / Mip))
                kay("plaka_dikis", fvw / np.hypot(Rz / Aw + Mf / Ww, Rx / Aw))
                kay("manson_kol_dikis", fvw * 1.0 * 2 * 150 / max(Rx, 1e-9))
                kay("pim_P6", 1.5 * W10 * FYP / max(Mp, 1e-9))
                kay("pim_P1", 2 * Fv / R)
                kay("plaka_ezilme_P3", k1 * ab * FU_PL * 10 * 4.0 / GFU / (R / 2))
    return {"manson": "□44×2 L60", "N_yuz": N, "M_ip": Mip, "S": en}


def kl01_U(K, t=2.5):
    """Emre 2026-12-07: kapalı □ kol üstünü 2,25 taşıyor (üst palet çarpıyor) → U büküm (alt + 2 yan, iç 40,5, L60),
    yan üst kenarları kola 2 × L60 a1 boyuna dikiş. Çekme tarafı basit mesnetli (köşe ankastre değil → kapasite /2);
    basınç tarafında kol □40×1,5 alt yüzü de taşır."""
    b = 40.5 + 2 * t
    Nm, _ = levha(b, t - TK, 27.0, 40.0)
    Nk, _ = levha(40.0, 1.5 - TK, 27.0, 40.0)
    Nt = Nm / 2; Nc = Nk + Nt; Mt = 0.5 * Nt * 40.0
    en = {"U_yuz": [9e9, ""], "boyuna_dikis": [9e9, ""]}
    for k in K:
        for lc in k["lc"]:
            hedef = 2.0 if lc["sinif"] == "olasi" else 1.0
            for kol, d in lc["dug"].items():
                Rz, Rx = d["Rz"], abs(d["Rx"])
                u = max(Rz, 0) / Nc + max(-Rz, 0) / Nt + Rx * 18.0 / Mt
                tag = f'H{int(k["H"])}/{int(k["M"])} {lc["ad"]} {kol} Rx {Rx:.0f} Rz {Rz:.0f}'
                for key, S in (("U_yuz", 1 / max(u, 1e-12) / hedef), ("boyuna_dikis", fvw * 2 * 60 * 1.0 / max(Rx, 1e-9) / hedef)):
                    if S < en[key][0]:
                        en[key] = [S, tag]
    return {"manson": f"U t{t:g} iç 40,5 L60", "N_c": Nc, "N_t": Nt, "M_t": Mt, "S": en}


def x_uc(K):
    """X üst uç: Ø10 pim çatal t4 × 2 (iç 9) + dil t8. F = |N_X|."""
    Fmax = max(abs(z) for k in K for x in k["x"].values() for z in x["olasi"][:2])
    M = Fmax / 8 * (8 + 4 * 0.5 + 2 * 4)
    Fv = min(0.6 * A10 * FUP / GFU, A10 * FYP / np.sqrt(3))
    d0 = 10.5; e1, e2 = 16.0, 14.0
    k1 = min(2.8 * e2 / d0 - 1.7, 2.5); ab = min(e1 / (3 * d0), FUP / FU_PL, 1.0)
    q = 2.0 * (Fmax / 2) / (2 * 4 * FY_PL)
    return {"F_X_maks": Fmax, "pim_P6": 1.5 * W10 * FYP / M / 2.0, "pim_P1": 2 * Fv / Fmax / 2.0,
            "catal_P3_S235": k1 * ab * FU_PL * 10 * 4 / GFU / (Fmax / 2) / 2.0,
            "catal_P8_S235": 0.6 * 4 * 10 * FY_PL / (Fmax / 2),
            "catal_P5_a": (e1 - d0 / 2) / (q + 2 * d0 / 3),
            "dil_P8": 0.6 * 8 * 10 * 355 / Fmax, "not": "oranlar hedefe bölünmüş (≥ 1 geçer); P8 servis zarfı yerine olası maks (muhafazakâr)"}


if __name__ == "__main__":
    K = kuvvetler()
    o = {"kaynak": [os.path.basename(f) for f in sorted(glob.glob(os.path.join(SON, "kuvvet_*.json")))],
         "R17_70x2.5": r17(K, (70.0, 2.5)), "R17_72x3": r17(K, (72.0, 3.0)), "KL01": kl01(K), "KL01_U_t2": kl01_U(K, 2.0),
         "KL01_U_t2.5": kl01_U(K, 2.5), "X_uc": x_uc(K)}
    with open(os.path.join(SON, "detay.json"), "w") as f:
        json.dump(o, f, ensure_ascii=False, indent=1, default=float)
    for key in ("R17_70x2.5", "R17_72x3", "KL01", "KL01_U_t2", "KL01_U_t2.5"):
        print(key, {a: round(b, 1) for a, b in o[key].items() if isinstance(b, float)})
        for a, (S, t) in o[key]["S"].items():
            print(f"   {a:18s} oran {S:6.3f}  {t[:90]}")
    print("X_uc", {a: (round(b, 3) if isinstance(b, float) else b) for a, b in o["X_uc"].items()})
