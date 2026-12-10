#!/usr/bin/env python3
"""Senkron teleskopik ünite — kaba fizibilite ve konsept çerçeveleri (Deniz Arslan, 2026-12-11).

Sami 2026-12-10 kararları (kararlar.md son satırlar): bütün elemanlar teleskopik + senkron, ünite ≤ 25 kg TOPLAM,
yaylı mandal "tık" kilidi, sık kademe. Yöntem şartname §13 (kusurlu 2. mertebe, e0 = L/200 + teleskop kırığı,
α kapalı formu 13.1.4, S_b = α ≥ 3,0, S_y ≥ 2,0), yükler §14.4 (LC-K) ve §14.1–14.2 (LC-F).

BÖLÜM 1 — ALT SINIR (kapalı form, `alt_sinir`):
  Ünite = 2 teleskop dikme (2 kademe) + kısa uç düzleminde 2 teleskop X çaprazı + 1 yatay kol (sabit boy)
  + 1 teleskop çapraz kol (uzun kenar). Elemanlar ideal kafes (uçlar mafsallı, dikmeler sürekli).
  Her eleman tipi için aday kesit listesinden, kendi yük durumlarının hepsini sağlayan EN HAFİF kesit seçilir
  (eleman bazında optimum = ünite kütlesinin alt sınırı; birleşim/ek yeri/mekanizma kütlesi M_EK TAHMİN).
  İyimser kabuller (alt sınır olsun diye): X kesişimi pimli → X burkulma boyu L/2; kısa uç üstünde travers var
  → K4y iki çapraza bölünür; mandal/kilit boşluğu teleskop boşluğuna dahil (δ_max); çerçeve 2. mertebe
  sistem etkisi yok (yalnız eleman kusuru).

BÖLÜM 2 — KONSEPT ÇERÇEVELERİ (`konsept_cerceve`, cerceve.py 3D çerçeve + özdeğer) — Emre'nin geometrisi gelince.
BÖLÜM 3 — MANDAL DİŞİ (`mandal`).

Çalıştırma: python3 analiz/konsept_senkron.py [alt|konsept|mandal|hepsi]
Çıktı: analiz/sonuclar/konsept_senkron.json (+ .md elle/scriptle güncellenir)
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cerceve as C  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar")
G = 9.81

# ----------------------------------------------------------------- malzeme
MAT = {
    # S350GD+Z (§13.7-2); G4: t − 0,04; G5: (b − 3t)/t ≤ 42ε = 34,4
    "S350GD": dict(E=210000.0, fy=350.0, fu=420.0, rho=7.85e-6, tcor=0.04, sinif=lambda b, t: (b - 3 * t) / t <= 34.4,
                   f_haz=350.0, Gm=80769.0),
    # EN AW-6082-T6 ekstrüzyon boru t ≤ 5: f_o 250, f_u 290; HAZ (MIG) f_o,haz 125, f_u,haz 185 (EN 1999-1-1 Tablo 3.2b,
    # bellekten, DOĞRULANMALI). Sınıf: iç parça β = (b − 2t)/t, sınıf A kaynaksız β3 = 22ε, kaynaklı 18ε (Tablo 6.2,
    # bellekten, DOĞRULANMALI); ε = √(250/f_o) = 1. Sınıf 4 kesitler elenir (etkin kesit hesabı yapılmadı).
    "6082-T6": dict(E=70000.0, fy=250.0, fu=290.0, rho=2.70e-6, tcor=0.0, sinif=lambda b, t: (b - 2 * t) / t <= 22.0,
                    f_haz=125.0, Gm=26300.0),
    "6082-T6 kaynaklı": dict(E=70000.0, fy=250.0, fu=290.0, rho=2.70e-6, tcor=0.0,
                             sinif=lambda b, t: (b - 2 * t) / t <= 18.0, f_haz=125.0, Gm=26300.0),
}

# ----------------------------------------------------------------- geometri (TAHMİN, konsept öncesi)
BY = 760.0        # kısa uç düzleminde dikme eksenleri arası (800 − 2·20)
BX = 1150.0       # uzun kenarda iki ünitenin dikme eksenleri arası (1200 − 2·25)
Z_BAS = 60.0      # köşe başlığı temas noktası dikme ucundan yukarıda (K4: z = H + 60)
LT_MAX = 1100.0   # teleskop tek boru boyu (katlı en uzun ≈ 1150 − uç parçaları, TAHMİN)
LOV_MIN = 150.0   # en kısa bindirme (TAHMİN; mandal + kılavuz için)
GAP = 1.0         # nominal çap boşluğu (0,5/taraf), δ_max = GAP + 2·0,25 + 0,2·t (§13.8 genellemesi)
D_DELIK = 10.0    # mandal kademe penceresi genişliği, iç boruda 2 karşı yüz (TAHMİN)
PHI_K = 3.65      # LC-K3a (δ_eş 5 mm, §14.4 / v13), TAHMİN — T-14.6 ile ölçülecek
FE = None         # eksantriklik çarpanı, aşağıda


def f_eks(bx=BX, by=BY, ex=200.0, ey=133.0):
    """Rijit üst palet, 4 köşe mesnedi: en yüklü köşe çarpanı (LC6 eksantrikliği)."""
    return 1 + 2 * ex / bx + 2 * ey / by


FE = f_eks()


# ----------------------------------------------------------------- kesit
def kutu(b, t, mat, delik=0.0):
    """Kare boru (köşe radyüsü ihmal), t tasarım = t − tcor; delik: iki karşı yüzde pencere (eğilme
    muhafazakâr: delik basınç/çekme flanşında)."""
    tt = t - MAT[mat]["tcor"]
    s = C.kare_boru(b, tt, perf_d=delik, yuz=2)
    s["kg_m"] = (b * b - (b - 2 * t) ** 2) * MAT[mat]["rho"] * 1000
    s["ad"] = f"□{b:g}×{t:g}"
    s["bnom"], s["tnom"] = b, t
    return s


def ncr_kademeli(L, EI_alt, EI_ust, z_ov0, z_ov1, n=40):
    """İki ucu mafsallı kademeli çubuk (alt: dış boru, üst: iç boru, bindirme: EI toplamı) — sonlu eleman özdeğeri."""
    h = L / n
    ndof = 2 * (n + 1)
    K = np.zeros((ndof, ndof)); Kg = np.zeros((ndof, ndof))
    for e in range(n):
        zm = (e + 0.5) * h
        EI = EI_alt if zm < z_ov0 else (EI_ust if zm > z_ov1 else EI_alt + EI_ust)
        k = EI / h ** 3 * np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h],
                                    [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]])
        kg = 1 / (30 * h) * np.array([[36, 3 * h, -36, 3 * h], [3 * h, 4 * h * h, -3 * h, -h * h],
                                      [-36, -3 * h, 36, -3 * h], [3 * h, -h * h, -3 * h, 4 * h * h]])
        i = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        K[np.ix_(i, i)] += k; Kg[np.ix_(i, i)] += kg
    fr = [d for d in range(ndof) if d not in (0, 2 * n)]
    from scipy import linalg
    mu = linalg.eigh(Kg[np.ix_(fr, fr)], K[np.ix_(fr, fr)], eigvals_only=True)
    return 1.0 / mu.max()


def alfa(N, M, s, Ncr, e, fy):
    """§13.1.4 kapalı form (N > 0 basınç, N)."""
    if N <= 1e-9:
        return fy / max(M / s["W_net"], 1e-9)
    a = N / s["A_net"]; m = (M + N * e) / s["W_net"]; r = N / Ncr
    B = a + m + fy * r
    return (B - math.sqrt(B * B - 4 * a * r * fy)) / (2 * a * r)


def teleskop_eleman(dis, ic, L, mat, Lt=LT_MAX, Lcr_oran=1.0):
    """Teleskop eleman (2 kademe, n − 1 = 1 eklem): Ncr kademeli, e_tot = L_cr/200 + 0,248·θ·L_cr.
    Dönen: dict(Ncr, e_tot, Lov) ya da None (bindirme yetmez)."""
    Lov = 2 * Lt - L
    if Lov < LOV_MIN:
        return None
    Lc = Lcr_oran * L
    E = MAT[mat]["E"]
    z0 = (L - Lov) / 2; z1 = (L + Lov) / 2       # bindirme ortada (en kötü: kırık ortada)
    Ncr = ncr_kademeli(Lc, E * dis["Iy"], E * ic["Iy"], z0 * Lcr_oran, z1 * Lcr_oran)
    dmax = GAP + 0.5 + 0.2 * dis["tnom"]
    e_tot = Lc / 200 + 0.248 * (dmax / Lov) * Lc
    return dict(Ncr=Ncr, e=e_tot, Lov=Lov, dmax=dmax)


def ic_boru(dis, mat, delik):
    b = dis["bnom"] - 2 * dis["tnom"] - GAP
    return kutu(b, dis["tnom"], mat, delik)


# ----------------------------------------------------------------- aday kesitler
# Pratik en küçük et (TAHMİN): pim ezilmesi/mandal penceresi, ezilme-çarpma (LC-K1c), kaynak/perçin ve elle taşıma
# hasarı için çelik t ≥ 1,5, Al t ≥ 2,0 (12-08 Al seçeneklerinde kol 1,7, bacak 2,5 kullanılmıştı).
T_MIN = {"S350": 1.5, "6082": 2.0}
SENARYO = {"x_oran": 0.5, "x_bol": 2.0}   # iyimser: X kesişimi pimli (L/2) + kısa uç traversi (2 çapraza bölünür)
def adaylar(mat):
    if mat == "S350GD":
        bs = range(20, 105, 5); ts = (1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0)
    else:
        bs = range(20, 125, 5); ts = (1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0)
    out = []
    for b in bs:
        for t in ts:
            if b - 2 * t - GAP < 15:
                continue
            ok = MAT[mat]["sinif"](b, t) and MAT[mat]["sinif"](b - 2 * t - GAP, t) and t >= T_MIN[mat[:4]]
            if ok:
                out.append((b, t))
    return out


# ----------------------------------------------------------------- yük durumları (eleman kuvvetleri, kafes)
def lc_dikme(m, H):
    W = m * G / 1000 * 1000  # N
    F4 = 0.5 * W             # LC-K4 μ·W (μ 0,5, TAHMİN)
    L = [  # (ad, N [N], M_I [N·mm], hangi boru, gerekli α)
        ("K3a φK·eks", W / 4 * PHI_K * FE, 0.0, "ic", 3.0),
        ("K2b köşe", 0.6 * W * 1.5, 0.0, "ic", 3.0),
        ("K2c tek ünite", W * 1.5 / 2, 0.0, "ic", 3.0),
        ("K4y", W / 4 + F4 * (H + Z_BAS) / BY, F4 * Z_BAS, "ic", 3.0),
        ("K4x", W / 4 + F4 * (H + Z_BAS) / BX, F4 * Z_BAS, "ic", 3.0),
        ("K1a z400 yüklü", W / 4, 2500 * 400 * (H - 400) / H, "dis", 2.0),
        ("F3 direk H/2", W / 4 * FE, 1840 * H / 4, "ic", 2.0),
    ]
    return L


def lc_x(m, H):
    W = m * G; F4 = 0.5 * W
    Ld = math.hypot(H, BY)
    return Ld, [("K4y", F4 * Ld / BY / SENARYO["x_bol"], 0.0, 3.0),
                ("K2c yatay W·sin3°", 0.0, 0.0, 3.0)]


def lc_kol_capraz(m, H):
    W = m * G; F4 = 0.5 * W
    La = math.hypot(H, BX)
    return La, [("K4x (tek çapraz)", F4 * La / BX, 0.0, 3.0),
                ("K2c + yatay", (W * math.sin(math.radians(3)) + 0.1 * W) * La / BX, 0.0, 3.0)]


def lc_kol_yatay(m, H):
    W = m * G; F4 = 0.5 * W
    return BX, [("K1b 1 kN orta", 0.0, 1000 * BX / 4, 2.0),
                ("K4x eksenel", F4, F4 * 0.0, 3.0)]


def en_hafif(tip, m, H, mat):
    """Eleman tipi için en hafif geçen kesit. Dönen dict ya da None."""
    fy = MAT[mat]["fy"]; fh = MAT[mat]["f_haz"]
    best = None
    for b, t in adaylar(mat):
        dis = kutu(b, t, mat)
        if tip == "kol_yatay":
            s = kutu(b, t, mat)
            L, lcs = lc_kol_yatay(m, H)
            Ncr = math.pi ** 2 * MAT[mat]["E"] * s["Iy"] / L ** 2
            amin = 1e9; kr = ""
            for ad, N, M, req in lcs:
                a = alfa(N, M, s, Ncr, L / 200, fy) / req
                a_uc = fh / max(N / s["A"], 1e-9) / 2.0   # uç (HAZ) kesiti, S_y ≥ 2
                a = min(a, a_uc)
                if a < amin:
                    amin, kr = a, ad
            kg = s["kg_m"] * L / 1000
        else:
            ic = ic_boru(dis, mat, D_DELIK)
            if tip == "dikme":
                L = H; lcs = [(ad, N, M, br, req) for ad, N, M, br, req in lc_dikme(m, H)]; oran = 1.0
            elif tip == "x":
                L, l2 = lc_x(m, H); lcs = [(ad, N, M, "ic", req) for ad, N, M, req in l2]; oran = SENARYO["x_oran"]
            else:
                L, l2 = lc_kol_capraz(m, H); lcs = [(ad, N, M, "ic", req) for ad, N, M, req in l2]; oran = 1.0
            Lt = min(LT_MAX, 1150.0) if tip != "kol_capraz" else 1150.0
            te = teleskop_eleman(dis, ic, L, mat, Lt=Lt, Lcr_oran=oran)
            if te is None:
                continue
            amin = 1e9; kr = ""
            for ad, N, M, br, req in lcs:
                s = ic if br == "ic" else kutu(b, t, mat, D_DELIK)
                a = alfa(N, M, s, te["Ncr"], te["e"], fy) / req
                if N > 0:
                    a = min(a, fh / (N / ic["A"]) / 2.0)   # uç bağlantı kesiti (HAZ / delik), S_y ≥ 2
                if a < amin:
                    amin, kr = a, ad
            kg = (dis["kg_m"] + ic["kg_m"]) * Lt / 1000
        if amin >= 1.0 and (best is None or kg < best["kg"]):
            best = dict(kesit=dis["ad"], b=b, t=t, kg=round(kg, 2), oran=round(amin, 3), kritik=kr, L=round(L))
    return best


M_EK = {"S350GD": 5.0, "6082-T6": 3.8, "6082-T6 kaynaklı": 3.8}   # kg/ünite: 2 başlık, 2 ayak/pençe, 4–6 mandal,
# senkron bağlantılar, pimler (TAHMİN: önceki "ek parçalar" 3,98 kg + senkron mekanizma ≈ 1,0 kg; Al'de başlık/ayak çelik kalır)


def unite(m, H, mat):
    d = en_hafif("dikme", m, H, mat); x = en_hafif("x", m, H, mat)
    kc = en_hafif("kol_capraz", m, H, mat); ky = en_hafif("kol_yatay", m, H, mat)
    if None in (d, x, kc, ky):
        return dict(m=m, H=H, mat=mat, gecer=False, kg=None, dikme=d, x=x, kol_c=kc, kol_y=ky)
    kg = 2 * d["kg"] + 2 * x["kg"] + kc["kg"] + ky["kg"] + M_EK[mat]
    return dict(m=m, H=H, mat=mat, kg=round(kg, 1), gecer=kg <= 25.0, dikme=d, x=x, kol_c=kc, kol_y=ky,
                dikme2_kg=round(2 * d["kg"], 2), x2_kg=round(2 * x["kg"], 2), kol_kg=round(kc["kg"] + ky["kg"], 2))


def alt_sinir():
    rows = []
    for sen, (xo, xb, dek) in {"iyimser": (0.5, 2.0, 0.0), "kötümser": (1.0, 1.0, 1.0)}.items():
        SENARYO["x_oran"], SENARYO["x_bol"] = xo, xb
        for mat in ("S350GD", "6082-T6", "6082-T6 kaynaklı"):
            for H in (1000, 1250, 1500, 1750):
                for m in (250, 375, 500, 625, 750):
                    r = unite(m, H, mat)
                    r["senaryo"] = sen
                    if r["kg"] is not None and dek:
                        r["kg"] = round(r["kg"] + dek, 1); r["gecer"] = r["kg"] <= 25.0
                    rows.append(r)
    SENARYO["x_oran"], SENARYO["x_bol"] = 0.5, 2.0
    return rows


if __name__ == "__main__":
    ne = sys.argv[1] if len(sys.argv) > 1 else "alt"
    res = {}
    p = os.path.join(OUT, "konsept_senkron.json")
    if os.path.exists(p):
        res = json.load(open(p))
    if ne in ("alt", "hepsi"):
        rows = alt_sinir()
        res["alt_sinir"] = rows
        for r in rows:
            if r["kg"] is None:
                print(r["mat"], r["H"], r["m"], "kesit yok"); continue
            print(f"{r['senaryo'][:4]} {r['mat']:<17} H{r['H']} {r['m']:>3} kg → ünite {r['kg']:5.1f} kg {'≤25' if r['gecer'] else '>25'} | "
                  f"dikme {r['dikme']['kesit']} {r['dikme']['kg']} ({r['dikme']['kritik']}) | X {r['x']['kesit']} {r['x']['kg']} "
                  f"({r['x']['kritik']}) | kolÇ {r['kol_c']['kesit']} {r['kol_c']['kg']} | kolY {r['kol_y']['kesit']} {r['kol_y']['kg']}")
    json.dump(res, open(p, "w"), ensure_ascii=False, indent=1, default=float)
