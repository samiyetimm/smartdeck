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
D_DELIK = 22.0    # mandal penceresi genişliği (diş 22), iç boruda aynı z'de 2 karşı yüz (K-79: 4 yüz, iki sıra yarım adım kaydırılmış;
                  # her z'de yalnız bir sıranın 2 karşı yüzü delikli). 12-11 ilk koşuda 10 idi.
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
    if N <= 1.0:   # 1 N altı sayısal gürültü (0/0 önlemi)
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
            if (b - 2 * t - GAP) - 2 * t < D_DELIK + 8:   # iç boru düz yüzü pencere (22) + 2×4 köprü payı (TAHMİN)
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



# ================================================================= BÖLÜM 2 — konsept çerçeveleri (cerceve.py)
def kesit_c(b, t, mat, delik=0.0):
    s = kutu(b, t, mat, delik)
    return s


def lama_kesit(b=25.0, t=3.0, mat_lama="S350GD", mat_model="6082-T6", d0=10.5):
    """Yalnız çekme lama (teleskop: iki kayan lama, mandallı). Modelde E oranı ile eşdeğer alan."""
    Er = MAT[mat_lama]["E"] / MAT[mat_model]["E"]
    s = C.gergi(f"lama {b:g}×{t:g}", b * t, Er, 1.0, b * t * MAT[mat_lama]["rho"] * 1000)
    s.update(A_net_gercek=(b - d0) * t, fy_l=MAT[mat_lama]["fy"], fu_l=MAT[mat_lama]["fu"], ad=f"lama {b:g}×{t:g}")
    return s


def yassi(b, h, t, mat):
    """Dikdörtgen boru b (yatay) × h (düşey) × t — üst 20 mm bandı için."""
    bi, hi = b - 2 * t, h - 2 * t
    A = b * h - bi * hi
    Iz = (h * b ** 3 - hi * bi ** 3) / 12; Iy = (b * h ** 3 - bi * hi ** 3) / 12
    J = 2 * t * ((b - t) * (h - t)) ** 2 / ((b - t) + (h - t))
    return dict(b=b, t=t, A=A, Iy=Iy, Iz=Iz, J=J, W=Iy / (h / 2), A_net=A, W_net=Iy / (h / 2), kg_m=A * MAT[mat]["rho"] * 1000,
                ad=f"▭{b:g}×{h:g}×{t:g}", tnom=t)


RIJIT = dict(b=50, t=10, A=5e3, Iy=5e6, Iz=5e6, J=5e6, W=1e5, A_net=5e3, W_net=1e5, kg_m=0.0)   # ≈ 10× dikme EI, kısa kol
OFS = {"x_e": 0.0, "kol_e": 0.0}   # X uç düğümü dikme ekseninden y yönünde içeri; çapraz kol alt düğümü x yönünde içeri (Emre CAD 62 / 57)


def set_modeli(H, mat, sec, X="kilitli", kol="ucgen", travers=True, kesisim=True):
    """2 ünite seti. Ünite A x = 0, B x = BX; dikmeler y = 0 / BY. Dikme tabanı mafsallı mesnet (köşe kavrama).
    X: "kilitli" (teleskop boyu mandallı, çekme+basınç), "yok" (serbest kayan X → taşıyıcı değil).
    kol: "ucgen" (yatay kol üstte dikme tepeleri arası + çapraz kol bir dikmenin altından diğerinin tepesine, her uzun
         kenarda) | "emre" (Emre 12-11 (a): yarım kollar x 600'de birleşir — yatay A tepesinden, çapraz B altından).
    travers: kısa uç üst traversi iç dikmelere kaynaklı (rijit)."""
    E = MAT[mat]["E"]; Gm = MAT[mat]["Gm"]
    M = C.Model(E=E, Gm=Gm)
    Lov = 2 * LT_MAX - H
    z_ek = (H + Lov) / 2      # iç boru bindirme bitişi (üstünde yalnız iç boru)
    dis, ic, xs, kc, ky, tr = sec["dikme_dis"], sec["dikme_ic"], sec["x"], sec["kol_c"], sec["kol_y"], sec["travers"]
    dik = {}
    for u, x in (("A", 0.0), ("B", BX)):
        for k, y in ((1, 0.0), (2, BY)):
            zs = sorted(set([0.0, 50.0, 400.0, H / 2, z_ek, H - 30.0, H]))
            nd = [M.dugum_ekle([x, y, z]) for z in zs]
            M.sabitle(nd[0], (0, 1, 2))
            M.sabitle(nd[0], (5,))           # dikme kendi ekseni etrafında dönmesin (burulma tekilliği)
            for a, b, za, zb in zip(nd[:-1], nd[1:], zs[:-1], zs[1:]):
                M.cubuk(a, b, dis if zb <= z_ek + 1e-6 else ic, n=2, ad=f"dikme {u}{k}", grup="dikme")
            dik[(u, k)] = dict(zip(zs, nd))
    # X (kısa uç düzlemi)
    xel = []
    def ofs(nd, dy=0.0, dx=0.0):
        if abs(dy) < 1e-9 and abs(dx) < 1e-9:
            return nd
        q = M.dugum_ekle(M.dugum[nd] + np.array([dx, dy, 0.0]))
        M.eleman_ekle(nd, q, RIJIT, ad="ofset", grup="ofset")
        return q
    def xu(u, k, z):   # X ucu: kısa uç düzleminde dikme ekseninden içeri OFS["x_e"]
        return ofs(dik[(u, k)][z], dy=OFS["x_e"] if k == 1 else -OFS["x_e"])
    if X == "lama":     # kısa uç: iki yalnız-çekme lama (K-78 seçenek 2)
        for u in ("A", "B"):
            a1, a2 = dik[(u, 1)], dik[(u, 2)]
            for pa, pb, k in ((xu(u, 1, 50.0), xu(u, 2, H - 30.0), 1), (xu(u, 2, 50.0), xu(u, 1, H - 30.0), 2)):
                M.eleman_ekle(M.mafsal(pa), M.mafsal(pb), sec.get("lama_X", sec["lama"]), ad=f"X lama {u}{k}", grup="lama_X", cekme=True)
    if X == "kilitli":
        for u in ("A", "B"):
            a1, a2 = dik[(u, 1)], dik[(u, 2)]
            p1 = (xu(u, 1, 50.0), xu(u, 2, H - 30.0)); p2 = (xu(u, 2, 50.0), xu(u, 1, H - 30.0))
            if kesisim:
                c = M.dugum_ekle((M.dugum[p1[0]] + M.dugum[p1[1]]) / 2)
                M.cubuk(p1[0], c, xs, n=2, ad=f"X {u}1", grup="X", mafsal_i=True)
                M.cubuk(c, p1[1], xs, n=2, ad=f"X {u}1", grup="X", mafsal_j=True)
                cm = M.mafsal(c)
                M.cubuk(p2[0], cm, xs, n=2, ad=f"X {u}2", grup="X", mafsal_i=True)
                M.cubuk(cm, p2[1], xs, n=2, ad=f"X {u}2", grup="X", mafsal_j=True)
            else:
                M.cubuk(p1[0], p1[1], xs, n=4, ad=f"X {u}1", grup="X", mafsal_i=True, mafsal_j=True)
                M.cubuk(p2[0], p2[1], xs, n=4, ad=f"X {u}2", grup="X", mafsal_i=True, mafsal_j=True)
    if travers:
        for u in ("A", "B"):
            M.cubuk(dik[(u, 1)][H], dik[(u, 2)][H], tr, n=4, ad=f"travers {u}", grup="travers")
    # uzun kenar kolları
    if kol == "lama":   # K-78: uzun kenar = iki çapraz yalnız-çekme lama + üst bantta (z ≥ H−20) yatay yassı bağlantı
        for k in (1, 2):
            a, b_ = dik[("A", k)], dik[("B", k)]
            M.cubuk(a[H], b_[H], sec["ust_bag"], n=4, ad=f"üst bağ {k}", grup="kol_y", mafsal_i=True)   # bir uç mafsal: iki uç mafsalda burulma yalnız 1e3 yayla tutulur → sahte burulma modu
            for pa, pb, j in ((ofs(a[50.0], dx=OFS["kol_e"]), b_[H - 30.0], 1), (ofs(b_[50.0], dx=-OFS["kol_e"]), a[H - 30.0], 2)):
                M.eleman_ekle(M.mafsal(pa), M.mafsal(pb), sec["lama"], ad=f"kol lama {k}{j}", grup="lama_kol", cekme=True)
    if kol == "ucgen":
        for k, (ua, ub) in ((1, ("A", "B")), (2, ("B", "A"))):
            M.cubuk(dik[(ua, k)][H - 30.0], dik[(ub, k)][H - 30.0], ky, n=4, ad=f"kol yatay {k}", grup="kol_y",
                    mafsal_i=True, mafsal_j=True)
            M.cubuk(dik[(ub, k)][50.0], dik[(ua, k)][H - 30.0], kc, n=4, ad=f"kol çapraz {k}", grup="kol_c",
                    mafsal_i=True, mafsal_j=True)
    elif kol == "emre":  # Emre (a): yarım kollar ortada birleşir (rijit düğüm, uçlar mafsallı)
        for k, (ua, ub) in ((1, ("A", "B")), (2, ("B", "A"))):
            ya = dik[(ua, k)][H - 30.0]; yb = dik[(ub, k)][50.0]
            xm = BX / 2; y = 0.0 if k == 1 else BY
            m_ = M.dugum_ekle([xm, y, H - 30.0])
            M.cubuk(ya, m_, ky, n=2, ad=f"kol yatay {k}", grup="kol_y", mafsal_i=True)
            M.cubuk(yb, m_, kc, n=4, ad=f"kol çapraz {k}", grup="kol_c", mafsal_i=True)
    tepe = {key: v[H] for key, v in dik.items()}
    return M, dik, tepe


def lc_set(m, H):
    """Set yük durumları: (ad, {köşe: Fz düşey aşağı N}, [(köşe, z, Fx, Fy, Mx, My)], gerekli α)."""
    W = m * G; F4 = 0.5 * W
    K = [("A", 1), ("A", 2), ("B", 1), ("B", 2)]
    def eks(ex, ey, fak):
        out = {}
        for (u, k) in K:
            sx = -1 if u == "A" else 1; sy = -1 if k == 1 else 1
            out[(u, k)] = W / 4 * fak * (1 + sx * 2 * ex / BX + sy * 2 * ey / BY)
        return out
    duz = {c: W / 4 for c in K}
    hG = 750.0   # üst yük ağırlık merkezi başlık üstünde (TAHMİN)
    L = [
        ("K3a φK·eks", eks(-200, -133, PHI_K), [], 3.0),
        ("K2b köşe", {("A", 1): 0.6 * 1.5 * W, ("A", 2): 0.2 * 1.5 * W, ("B", 1): 0.2 * 1.5 * W, ("B", 2): 0.0}, [], 3.0),
        ("K2c tek ünite", {("A", 1): 0.75 * W, ("A", 2): 0.75 * W, ("B", 1): 0, ("B", 2): 0},
         [(("A", 1), "H", W * math.sin(math.radians(3)) / 2, 0, 0, 0), (("A", 2), "H", W * math.sin(math.radians(3)) / 2, 0, 0, 0)], 3.0),
        ("K4y", duz, [(("A", 1), "H", 0, F4, -F4 * Z_BAS, 0)], 3.0),
        ("K4x", duz, [(("A", 1), "H", F4, 0, 0, F4 * Z_BAS)], 3.0),
        ("K1a x", duz, [(("A", 1), 400.0, 2500.0, 0, 0, 0)], 2.0),
        ("K1a y", duz, [(("A", 1), 400.0, 0, 2500.0, 0, 0)], 2.0),
        ("F3 direk x", eks(-200, -133, 1.0), [(("A", 1), "H2", 1840.0, 0, 0, 0)], 2.0),
        ("F3 direk y", eks(-200, -133, 1.0), [(("A", 1), "H2", 0, 1840.0, 0, 0)], 2.0),
    ]
    for yon in ("x", "y"):
        aF = 0.25 * W
        dz = {}
        for (u, k) in K:
            s_ = (-1 if u == "A" else 1) if yon == "x" else (-1 if k == 1 else 1)
            b_ = BX if yon == "x" else BY
            dz[(u, k)] = W / 4 + s_ * aF * hG / (2 * b_)
        yat = [(c, "H", aF / 4 if yon == "x" else 0, aF / 4 if yon == "y" else 0, 0, 0) for c in K]
        L.append((f"F1 0,25g {yon}", dz, yat, 3.0))
    return L


def konsept_kontrol(H, m, mat, sec, **kw):
    """Her LC: çöz + özdeğer; dikme (Ncr = λ·N), X/kollar (kademeli eleman Ncr) §13.1.4 α. En zayıf noktayı döner."""
    fy = MAT[mat]["fy"]
    sonuc = []
    for ad, dusey, yatay, req in lc_set(m, H):
        M, dik, tepe = kw.get("model", set_modeli)(H, mat, sec, **{k: v for k, v in kw.items() if k != "model"})
        Y = {}
        for c, F in dusey.items():
            Y.setdefault(tepe[c], np.zeros(6))[2] -= F
        for c, z, fx, fy_, mx, my in yatay:
            zz = H if z == "H" else (H / 2 if z == "H2" else z)
            nd = dik[c][zz]
            v = Y.setdefault(nd, np.zeros(6)); v[0] += fx; v[1] += fy_; v[3] += mx; v[4] += my
        try:
            r = M.coz(Y)
            # yalnız-çekme lamalar: düşey yükte kuvvetsiz/pasif kalır ama yatıklık modunda biri gerilir → özdeğerde
            # her lama ÇİFTİNDEN biri etkin sayılır (tüm lamalar etkin, alan yarıya; kuvvetleri Kg'ye girmez)
            gecici = []
            for e in M.eleman:
                if e["cekme"]:
                    gecici.append((e, e["aktif"], e["s"]))
                    e["aktif"] = True; e["s"] = dict(e["s"], A=e["s"]["A"] / 2)
            NN = r["N"].copy()
            for n, e in enumerate(M.eleman):
                if e["cekme"] or e["grup"] == "ofset":   # rijit ofset Kg'si sahte burkulma verir (12-10 RIJIT_KG_YOK dersi)
                    NN[n] = 0.0
            lam = float(M.burkulma(NN, 1)[0][0])
            for e, a_, s_ in gecici:
                e["aktif"] = a_; e["s"] = s_
        except Exception as ex:  # mekanizma
            sonuc.append(dict(lc=ad, hata=str(ex)[:60], alfa_min=0.0)); continue
        u_tepe = max(np.linalg.norm(M.oteleme(r["u"], n)[:2]) for n in tepe.values())
        # eleman grupları
        en = {}
        for n, e in enumerate(M.eleman):
            g = e["grup"]; f = r["uc"][n]
            N = -r["N"][n]  # basınç +
            Mm = max(math.hypot(f[4], f[5]), math.hypot(f[10], f[11]))
            if g in ("travers", "kol_y") and "Iz" in e["s"] and e["s"]["Iz"] > 1.5 * e["s"]["Iy"]:
                # yassı kesit: çift eksenli eğilme → zayıf eksen (düşey, Iy) eşdeğeri: |My| + |Mz|·W_y/W_z
                ss = e["s"]; Wy = ss["Iy"] / (ss["W"] and (ss["Iy"] / ss["W"])); Wz = ss["Iz"] / (ss["b"] / 2)
                Mm = max(abs(f[4]) + abs(f[5]) * Wy / Wz, abs(f[10]) + abs(f[11]) * Wy / Wz)
            key = e["ad"]
            d = en.setdefault(key, dict(g=g, N=0.0, M=0.0, T=0.0, s=e["s"]))
            d["N"] = max(d["N"], N); d["M"] = max(d["M"], Mm); d["T"] = max(d["T"], -N)
        amin, kr = 1e9, ""
        for key, d in en.items():
            g = d["g"]
            if g == "ofset":
                continue
            if g == "dikme":
                s = sec["dikme_ic_net"]
                N = d["N"]
                Lov = 2 * LT_MAX - H
                e_tot = H / 200 + 0.248 * ((GAP + 0.5 + 0.2 * sec["dikme_dis"]["tnom"]) / Lov) * H
                Ncr = max(lam, 1e-6) * max(N, 1.0)
                a = alfa(max(N, 0), d["M"], s, Ncr, e_tot, fy) if N > 0 else fy / max(d["M"] / s["W_net"], 1e-9)
            elif g in ("lama_X", "lama_kol"):
                s = d["s"]; Nt = d["T"]
                a = min(s["fy_l"] * s["A_net_gercek"], s["fu_l"] * s["A_net_gercek"] / 1.25) / max(Nt, 1.0)
                req_e = 2.0
                if a / req_e < amin:
                    amin, kr = a / req_e, f"{key} (S {a:.2f}, T {Nt/1e3:.1f} kN)"
                continue
            elif g in ("X", "kol_c"):
                Lm = math.hypot(H - 80, BY) if g == "X" else math.hypot(H - 80, BX)
                oran = 0.5 if (g == "X" and kw.get("kesisim", True)) else 1.0
                te = teleskop_eleman(sec["x" if g == "X" else "kol_c"], sec["x_ic" if g == "X" else "kol_c_ic"],
                                     Lm, mat, Lt=1150.0, Lcr_oran=oran)
                s = sec["x_ic" if g == "X" else "kol_c_ic"]
                if te is None:
                    a = 0.0
                else:
                    a = alfa(max(d["N"], 0), d["M"], s, te["Ncr"], te["e"], fy) if d["N"] > 0 else \
                        fy / max((abs(d["N"]) / s["A_net"] + d["M"] / s["W_net"]), 1e-9)
            else:
                s = d["s"]; Lm = BX if g == "kol_y" else BY
                Ncr = math.pi ** 2 * MAT[mat]["E"] * min(s["Iy"], s["Iz"]) / Lm ** 2
                a = alfa(max(d["N"], 0), d["M"], s, Ncr, Lm / 200, fy) if d["N"] > 0 else fy / max(d["M"] / s["W_net"] + abs(d["N"]) / s["A_net"], 1e-9)
            a = min(a, lam) if g == "dikme" else a
            if a / req < amin:
                amin, kr = a / req, f"{key} (α {a:.2f}, N {d['N']/1e3:.1f} kN, M {d['M']/1e6:.2f} kN·m)"
        sonuc.append(dict(lc=ad, lam=round(lam, 2), oran=round(amin, 3), kritik=kr, u_tepe=round(u_tepe, 1)))
    return sonuc


def kesit_seti(mat, d=(65, 3), x=(45, 2), kc=(55, 2.5), ky=(35, 2), tr=(40, 2)):
    dd = kutu(*d, mat)
    S = dict(dikme_dis=dd, dikme_ic=ic_boru(dd, mat, 0.0), dikme_ic_net=ic_boru(dd, mat, D_DELIK),
             x=kutu(*x, mat), kol_c=kutu(*kc, mat), kol_y=kutu(*ky, mat), travers=kutu(*tr, mat))
    S["x_ic"] = ic_boru(S["x"], mat, D_DELIK); S["kol_c_ic"] = ic_boru(S["kol_c"], mat, D_DELIK)
    return S


def kutle_seti(S, H):
    kg = 2 * (S["dikme_dis"]["kg_m"] + S["dikme_ic"]["kg_m"]) * LT_MAX / 1000
    kg += 2 * (S["x"]["kg_m"] + S["x_ic"]["kg_m"]) * 1.15
    kg += (S["kol_c"]["kg_m"] + S["kol_c_ic"]["kg_m"]) * 1.15 + S["kol_y"]["kg_m"] * BX / 1000
    kg += S["travers"]["kg_m"] * BY / 1000
    return kg


def konsept(m=750):
    out = {}
    durumlar = {
        "a-Al □ kilitli X + travers + üçgen kol": dict(mat="6082-T6", S=kesit_seti("6082-T6"), kw=dict(X="kilitli", kol="ucgen")),
        "a-Al □ serbest kayan X (mandalsız) + travers": dict(mat="6082-T6", S=kesit_seti("6082-T6"), kw=dict(X="yok", kol="ucgen")),
        "a-Al □ kilitli X + Emre yarım kollar (x 600 düğüm)": dict(mat="6082-T6", S=kesit_seti("6082-T6"), kw=dict(X="kilitli", kol="emre")),
        "a-Al □ kilitli X, kesişim pimsiz": dict(mat="6082-T6", S=kesit_seti("6082-T6"), kw=dict(X="kilitli", kol="ucgen", kesisim=False)),
        "a-S350 □ (60×1,75) kilitli X": dict(mat="S350GD", S=kesit_seti("S350GD", d=(60, 1.75), x=(35, 1.5), kc=(50, 1.5), ky=(35, 1.5), tr=(40, 1.5)),
                                              kw=dict(X="kilitli", kol="ucgen")),
    }
    for ad, D in durumlar.items():
        for H in (1000, 1750):
            res = konsept_kontrol(H, m, D["mat"], D["S"], **D["kw"])
            ok = [r for r in res if "hata" not in r]
            w = min(ok, key=lambda r: r["oran"]) if ok else None
            lmin = min((r["lam"] for r in ok), default=0)
            kg = kutle_seti(D["S"], H) + M_EK[D["mat"]]
            out[f"{ad} H{H}"] = dict(H=H, kg_unite=round(kg, 1), oran_min=w["oran"] if w else 0, en_zayif=w, lam_min=lmin,
                                     tum=res)
            print(f"{ad:<52} H{H}: oran_min {w['oran'] if w else 0:.2f} [{w['lc'] if w else '-'}: {w['kritik'] if w else ''}] "
                  f"λ_min {lmin:.2f}  ünite ≈ {kg:.1f} kg")
    return out



# ================================================================= (b) makas / pantograf  ve  (c) halat-tambur
def makas(m=750, n=3, Lb=811.5, b=50.0, t=6.0, mat="S350GD"):
    """Emre (b): kısa uç düzleminde n katlı makas, lama b×t, pim-pim Lb. Alt kızak pawl ile kilitli.
    Düzlem içi: cerceve.py 2B (x serbestlikleri tutulu); düzlem dışı: zayıf eksen Ncr el hesabı.
    Kızak kuvveti (sanal iş): F = P·n·w/h."""
    W = m * G; fy = MAT[mat]["fy"]; E = MAT[mat]["E"]
    s = dict(b=b, t=t, A=b * t, Iy=b * t ** 3 / 12, Iz=t * b ** 3 / 12, J=b * t ** 3 / 3, W=t * b * b / 6,
             A_net=(b - 13) * t, W_net=t * (b * b - 13 ** 2) / 6, kg_m=b * t * MAT[mat]["rho"] * 1000)
    s_ip = dict(s, Iy=s["Iz"])  # düzlem içi rijitlik (x tutulu olduğu için Iy/Iz yalnız düzlem içinde anlamlı)
    out = []
    for H in (1000, 1250, 1500, 1750):
        h = H / n
        if h >= Lb:
            out.append(dict(H=H, hata="h ≥ çubuk boyu")); continue
        w = math.sqrt(Lb ** 2 - h ** 2)
        M = C.Model(E=E, Gm=MAT[mat]["Gm"])
        sol = [M.dugum_ekle([0, 0, k * h]) for k in range(n + 1)]
        sag = [M.dugum_ekle([0, w, k * h]) for k in range(n + 1)]
        for k in range(n):
            c = M.dugum_ekle([0, w / 2, (k + 0.5) * h])
            M.cubuk(sol[k], c, s_ip, n=2, grup="makas", ad=f"k{k}a", mafsal_i=True, ref=np.array([1.0, 0, 0]))
            M.cubuk(c, sag[k + 1], s_ip, n=2, grup="makas", ad=f"k{k}a", mafsal_j=True, ref=np.array([1.0, 0, 0]))
            cm = M.mafsal(c)
            M.cubuk(sag[k], cm, s_ip, n=2, grup="makas", ad=f"k{k}b", mafsal_i=True, ref=np.array([1.0, 0, 0]))
            M.cubuk(cm, sol[k + 1], s_ip, n=2, grup="makas", ad=f"k{k}b", mafsal_j=True, ref=np.array([1.0, 0, 0]))
        for nd in range(len(M.dugum)):
            M.sabitle(nd, (0, 4, 5))        # düzlem dışı + düzlem dışı dönmeler tutulu (2B)
        M.sabitle(sol[0], (0, 1, 2)); M.sabitle(sag[0], (0, 1, 2))   # sabit mafsal + kilitli kızak
        res = {}
        for ad, P in (("statik W/2", W / 2), ("K2c 1,5W", 1.5 * W), ("K3a köşe çifti", W / 4 * PHI_K * (FE + 1.0))):
            Y = {sol[n]: np.array([0, 0, -P / 2, 0, 0, 0.0]), sag[n]: np.array([0, 0, -P / 2, 0, 0, 0.0])}
            r = M.coz(Y)
            Nmax = float(max(-r["N"])); Mmax = float(max(max(abs(f[3]), abs(f[9])) for f in r["uc"]))  # düzlem içi moment (yerel x etrafında değil) — aşağıda ayrıca
            Mip = float(max(max(math.hypot(f[4], f[5]), math.hypot(f[10], f[11])) for f in r["uc"]))
            F_kizak = P * n * w / h
            # düzlem dışı burkulma: yarım çubuk (kesişim pimi düzlem dışını tutarsa) ve tam çubuk
            Ncr_dis_yarim = math.pi ** 2 * E * s["Iy"] / (Lb / 2) ** 2
            Ncr_dis_tam = math.pi ** 2 * E * s["Iy"] / Lb ** 2
            sd = dict(A_net=s["A_net"], W_net=s["W_net"])
            a_ip = alfa(Nmax, Mip, sd, math.pi ** 2 * E * s["Iz"] / (Lb / 2) ** 2, Lb / 2 / 200, fy)
            sw = dict(A_net=s["A_net"], W_net=(b - 13) * t * t / 6)
            a_oop_y = alfa(Nmax, 0.0, sw, Ncr_dis_yarim, Lb / 2 / 200, fy)
            a_oop_t = alfa(Nmax, 0.0, sw, Ncr_dis_tam, Lb / 200, fy)
            res[ad] = dict(P_kN=round(P / 1e3, 2), F_kizak_kN=round(F_kizak / 1e3, 1), N_max_kN=round(Nmax / 1e3, 1),
                           M_ip_kNm=round(Mip / 1e6, 3), S_ic=round(a_ip, 2), S_b_dis_yarim=round(a_oop_y, 2),
                           S_b_dis_tam=round(a_oop_t, 2), Ncr_dis_yarim_kN=round(Ncr_dis_yarim / 1e3, 1))
        out.append(dict(H=H, h=round(h), w=round(w), aci_deg=round(math.degrees(math.atan2(h, w)), 1),
                        kg_cubuklar_unite=round(2 * n * Lb / 1000 * s["kg_m"], 2), lc=res))
    return out


def makas_gerekli(m=750, n=3, Lb=811.5, H=1000, mat="6082-T6"):
    """Makas çubuğu için S_b ≥ 3 sağlayan en hafif □ kesit (düzlem dışı tam boy, iyimser: eğilme yok) — kütle alt sınırı."""
    W = m * G; h = H / n; w = math.sqrt(Lb ** 2 - h ** 2)
    P = W / 4 * PHI_K * (FE + 1.0)
    # çubuk eksenel kuvveti alt sınırı: kızak kuvveti F = P·n·w/h, iki çubuk paylaşır, çubuk doğrultusuna izdüşüm
    N = P * n * w / h / 2 / (w / Lb)
    best = None
    for b, t in adaylar(mat):
        s = kutu(b, t, mat, 13.0)
        a = alfa(N, 0.0, s, math.pi ** 2 * MAT[mat]["E"] * s["Iy"] / Lb ** 2, Lb / 200, MAT[mat]["fy"])
        kg = 2 * n * Lb / 1000 * s["kg_m"]
        if a >= 3.0 and (best is None or kg < best[2]):
            best = (s["ad"], round(a, 2), round(kg, 2))
    return dict(H=H, N_cubuk_kN=round(N / 1e3, 1), en_hafif=best)


def halat(m=750):
    """Emre (c): iç L halatla asılı, Ø5 halat, makara z 926, alt mil Ø16×2, tambur Ø40, tek pawl."""
    W = m * G
    F_kose = W / 4 * PHI_K * FE                      # K3a en yüklü köşe
    F_unite = W / 4 * PHI_K * (FE + 1.0)             # aynı ünitenin iki köşesi
    MBL = 15.5e3   # Ø5 6×19 IWRC, 1770 sınıfı ≈ 15–16 kN (TAHMİN, katalog değeri DOĞRULANMADI)
    r_t = 20.0
    T = F_unite * r_t                                # mil burulması (iki tambur ortak milde, pawl ucunda)
    def Wt(D, t):
        d = D - 2 * t
        return math.pi * (D ** 4 - d ** 4) / (16 * D)
    tau_y = 350 / math.sqrt(3)
    mil = {f"Ø{D}×{t}": round(tau_y / (T / Wt(D, t)), 2) for D, t in ((16, 2), (25, 2.5), (30, 3), (40, 3))}
    # pawl: 6 dişli çark, taban dairesi Ø ≈ 60 (TAHMİN) → diş kuvveti T / 30
    F_pawl = T / 30.0
    return dict(F_kose_kN=round(F_kose / 1e3, 1), F_unite_kN=round(F_unite / 1e3, 1),
                S_halat_tek=round(MBL / F_kose, 2), not_halat="halat (f_u modu) için §13.0-G2 S ≥ 2,5; kaldırma halatlarında yaygın ≥ 5",
                T_mil_Nm=round(T / 1e3), S_mil_burulma=mil, F_pawl_kN=round(F_pawl / 1e3, 1),
                uzama_halat_mm=round(F_kose * 2 * 1900 / (0.55 * 19.6 * 100e3), 1))   # Ø5 metalik alan ≈ 0,55·19,6 = 10,8 mm², E_halat ≈ 100 GPa, halat boyu ≈ 2 × 1900 (TAHMİN)


# ================================================================= BÖLÜM 3 — mandal dişi
def mandal(m=750, t_al=3.0, b_dis=22.0):
    """Yaylı mandal dişi: dikme eksenel kuvvetinin tamamı (teleskop eklemi) dişten geçer.
    Diş: dış boru üst bileziğinde (çelik yuva) yataklı, iç borunun penceresine girer. Kol a = t_dış + boşluk + t_iç/2.
    Pencere köprüsü (iç boru, Al): ezilme EN 1999-1-8 / 1993-1-8 Tablo 3.4 biçimi F_b = 2,5·α_b·f_u·b·t, α_b = e1/(3·h_w)
    (dikdörtgen pencereye uyarlama, TAHMİN) ve köprü kesme-sökülmesi V = 2·e1·t·f_u/√3; f_u modları /1,25 (G2).
    Köprü kuralı p ≥ 2,2·h_w (EN 1993-1-8 Tablo 3.3 p1 ≥ 2,2·d0; Al için aynı kabul, DOĞRULANMALI)."""
    W = m * G
    yukler = {
        "K3a köşe (φK 3,65 × eks 1,70)": W / 4 * PHI_K * FE,
        "Kaçırma: traversle bağlı iki dikmede tek mandal taşır (K3a ünite)": W / 4 * PHI_K * (FE + 1.0),
        "K2b köşe 0,6·1,5W": 0.6 * 1.5 * W,
    }
    fu_al = MAT["6082-T6"]["fu"]
    out = dict(yukler_kN={k: round(v / 1e3, 1) for k, v in yukler.items()})
    # kaçırma → bir sonraki dişe kayma: düşme h = p, φ = 1 + √(1 + 2h/δ_st), δ_st 5 mm (§14.4 TAHMİN)
    out["kayma_phi"] = {f"p {p}": round(1 + math.sqrt(1 + 2 * p / 5.0), 2) for p in (10, 15, 25, 30, 50)}
    rows = []
    for p in (25, 30, 40, 50):
        for hw in (10, 12, 14):
            if p < 2.2 * hw:
                continue
            e1 = p - hw
            for t in (2.5, 3.0, 4.0):
                for nd in (1, 2):
                    ab = min(e1 / (3 * hw), 1.0)
                    Fb = nd * 2.5 * ab * fu_al * b_dis * t / 1.25
                    Vs = nd * 2 * e1 * t * fu_al / math.sqrt(3) / 1.25
                    F = yukler["K3a köşe (φK 3,65 × eks 1,70)"]; Fk = yukler["Kaçırma: traversle bağlı iki dikmede tek mandal taşır (K3a ünite)"]
                    rows.append(dict(p=p, h_w=hw, t_al=t, dis_sayisi=nd, S_ezilme=round(Fb / F, 2), S_kopma=round(Vs / F, 2),
                                     S_kacirma=round(min(Fb, Vs) / Fk, 2), gecer=min(Fb, Vs) / F >= 2.0))
    out["kopru"] = rows
    # diş (çelik): kesme + eğilme; kol a
    disler = []
    for ad, (b, s_, fy_, fu_) in {"yaprak yay 20×2,5 (yük taşıyan)": (20, 2.5, 1100, 1500),
                                  "yaprak yay 20×4": (20, 4.0, 1100, 1500),
                                  "blok diş 22×10 C45 QT": (22, 10, 430, 650),
                                  "blok diş 22×12 C45 QT": (22, 12, 430, 650)}.items():
        a_kol = 3.0 + 0.5 + 1.5 + 1.0    # t_dış + boşluk + t_iç/2 + yuva payı (TAHMİN)
        for lad, F in yukler.items():
            if not lad.startswith("K3a"):
                continue
            tau = F / (b * s_)
            sig = F * a_kol / (b * s_ ** 2 / 6)
            disler.append(dict(dis=ad, S_kesme=round(fu_ / math.sqrt(3) / 1.25 / tau, 2), S_egilme=round(fy_ / sig, 2)))
    out["dis"] = disler
    return out


def bx_duyarlilik(m=750):
    """Kerem: dikmeler uçta dışarıda → BX ≈ 1200 + 2·35 (TAHMİN 1270), BY aynı."""
    global BX
    eski = BX; out = {}
    for bx in (1150.0, 1270.0):
        BX = bx
        r = konsept_kontrol(1750, m, "6082-T6", kesit_seti("6082-T6"), X="kilitli", kol="ucgen")
        w = min(r, key=lambda q: q["oran"])
        out[f"BX {bx:.0f}"] = dict(oran_min=w["oran"], lc=w["lc"], kritik=w["kritik"], lam_min=min(q["lam"] for q in r))
    BX = eski
    return out



UST_BAG = (100, 20, 2.5, "6082-T6")


def konsept_k78(m=750):
    """K-78 (Kerem): uzun kenarda boru yok → yalnız-çekme lama çaprazlar + üst bantta (z ≥ H−20) yassı bağlantı.
    V1: dikme uçta dışarıda (BX 1270), kısa uç □45×2 X (kesişim pimli) + travers □40×2.
    V2: köşe içi (BX 1150), kısa uç da lama X + yassı travers. Lama: S350 25×3 / 30×4 (iki kayan lama, mandal deliği Ø10,5)."""
    global BX
    out = {}
    eski = BX
    for vad, bx, Xt, lam_b, lam_t in (("V1 uçta dışarıda, □ X + lama uzun kenar", 1270.0, "kilitli", 25, 3),
                                      ("V1 uçta dışarıda, □ X + lama uzun kenar (30×4)", 1270.0, "kilitli", 30, 4),
                                      ("V2 köşe içi, lama X + lama uzun kenar", 1150.0, "lama", 25, 3),
                                      ("V2 köşe içi, lama X + lama uzun kenar (30×4)", 1150.0, "lama", 30, 4)):
        BX = bx
        S = kesit_seti("6082-T6")
        S["lama"] = lama_kesit(lam_b, lam_t)
        # üst bant (z ≥ H − 20) bağlantısı: ▭50×15×2 ilk denemede K4x'te α 0,87 RED → ▭100×20×2,5 (Al) seçildi
        S["ust_bag"] = yassi(*UST_BAG)
        if Xt == "lama":
            S["travers"] = yassi(*UST_BAG)
        for H in (1000, 1750):
            res = konsept_kontrol(H, m, "6082-T6", S, X=Xt, kol="lama")
            ok = [r for r in res if "hata" not in r]
            w = min(ok, key=lambda r: r["oran"])
            lmin = min(r["lam"] for r in ok)
            umax = max(r["u_tepe"] for r in ok)
            # kütle / ünite
            kg = 2 * (S["dikme_dis"]["kg_m"] + S["dikme_ic"]["kg_m"]) * LT_MAX / 1000
            Ld_kol = math.hypot(H - 80, BX); Ld_x = math.hypot(H - 80, BY)
            lama_kgm = S["lama"]["kg_m"]
            kg += 2 * lama_kgm * 2 * max(Ld_kol / 2 + 100, 1150) / 1000          # ünite payı: 2 lama çapraz × (2 kayan lama)
            kg += S["ust_bag"]["kg_m"] * BX / 1000
            if Xt == "lama":
                kg += 2 * lama_kgm * 2 * 1150 / 1000
            else:
                kg += 2 * (S["x"]["kg_m"] + S["x_ic"]["kg_m"]) * 1.15
            kg += S["travers"]["kg_m"] * BY / 1000 + M_EK["6082-T6"]
            out[f"{vad} H{H}"] = dict(oran_min=w["oran"], lc=w["lc"], kritik=w["kritik"], lam_min=lmin, u_tepe_max=umax,
                                     kg_unite=round(kg, 1), tum=res)
            print(f"{vad:<50} H{H}: oran {w['oran']:.2f} [{w['lc']}: {w['kritik']}] λ_min {lmin:.2f} u_tepe {umax:.1f} mm  ≈ {kg:.1f} kg")
    BX = eski
    return out



def konsept_cad(m=750):
    """Emre CAD f000b68 (cad/cikti/SK-a/<A|B>): dikme Al □65×3/□58×3; A köşe içi (bindirme H1750 166 → LT 958),
    B uçta dışarıda (bindirme 322 → LT 1036, BX 1150 + 2·35 ≈ 1220 TAHMİN); X A: yalnız çekme (lama 34×2,5 S350, U40
    katmanı ihmal), B: Al □35×2/□30×2 pimsiz kesişim; X uçları eksenden 62 mm, çapraz kol alt düğümü 57 mm kaçık;
    çapraz kol yalnız çekme (lama 34×3); yatay üst kol Al ▭40×20×2 (teleskop, iç boru ihmal → iyimser); travers ▭60×20×2.
    Ayrıca öneri: üst kol + travers ▭100×20×2,5 tek parça."""
    global BX, LT_MAX
    eski = (BX, LT_MAX); out = {}
    for ad, bx, lt, Xt, ub in (("SK-a A (köşe içi), CAD", 1150.0, 958.0, "lama", (40, 20, 2)),
                               ("SK-a A + üst kol/travers ▭100×20×2,5", 1150.0, 958.0, "lama", (100, 20, 2.5)),
                               ("SK-a B (uçta dışarıda), CAD", 1220.0, 1036.0, "kilitli", (40, 20, 2)),
                               ("SK-a B + üst kol ▭100×20×2,5", 1220.0, 1036.0, "kilitli", (100, 20, 2.5))):
        BX, LT_MAX = bx, lt
        S = kesit_seti("6082-T6")
        S["lama"] = lama_kesit(34, 3); S["lama_X"] = lama_kesit(34, 2.5)
        S["ust_bag"] = yassi(*ub, "6082-T6")
        S["travers"] = yassi(60, 20, 2, "6082-T6") if Xt == "lama" else kutu(40, 2, "6082-T6")
        if Xt == "kilitli":
            S["x"] = kutu(35, 2, "6082-T6"); S["x_ic"] = kutu(30, 2, "6082-T6", 10.0)
        for ofs_ in ((0.0, 0.0), (62.0, 57.0)):
            OFS["x_e"], OFS["kol_e"] = ofs_
            for H in (1000, 1750):
                res = konsept_kontrol(H, m, "6082-T6", S, X=Xt, kol="lama", kesisim=False)
                w = min(res, key=lambda r: r["oran"]); lmin = min(r["lam"] for r in res)
                key = f"{ad} | ofset X {ofs_[0]:.0f} / kol {ofs_[1]:.0f} | H{H}"
                out[key] = dict(oran_min=w["oran"], lc=w["lc"], kritik=w["kritik"], lam_min=lmin)
                print(f"{key:<75} oran {w['oran']:.2f} [{w['lc']}: {w['kritik']}] λ {lmin:.2f}")
    OFS["x_e"], OFS["kol_e"] = 0.0, 0.0
    BX, LT_MAX = eski
    return out



# ================================================================= BÖLÜM 8 — SK-a İÇ R3 (Emre 72dd038, cad/konsept_senkron/_ks.py)
def r3_modeli(H, mat, sec, **kw):
    """SK-a A (İÇ) R3 geometrisi, CAD'den (_ks.py): dikme eksenleri (32,5; 32,5) / (32,5; 767,5), karşı ünite 180° döndürülmüş
    (1167,5; 767,5) / (1167,5; 32,5); dış □65×3 z 0…948 (taban z 8 → mesnet z 0), iç □58×3 z H−968…H−8, mandal z 888;
    travers ▭100×20×2,5 z H−10 iç dikmelere kaynaklı (rijit); X: yalnız-çekme lama 34×2,5 (U40 dış katman seri), uçlar
    (x −12,5 / −6, y 45 → 755, z 30 → H−15) → dikme ekseninden dx −45 / −38,5, dy 12,5 (rijit ofset);
    yatay kol ▭100×20×2,5 z H−10, y 53 (dy +20,5), uçlar dikme yüzünde (dx ±33,5), iki ucu mafsal (menteşe);
    çapraz kol: yalnız-çekme lama 34×3, alt (x 52,5, y 805, z 40) → karşı dikme (x 1147,5, y 805, z H−30): ofset (±20, 37,5)."""
    E = MAT[mat]["E"]
    M = C.Model(E=E, Gm=MAT[mat]["Gm"])
    z_ek = 948.0
    dis, ic = sec["dikme_dis"], sec["dikme_ic"]
    pos = {("A", 1): (32.5, 32.5), ("A", 2): (32.5, 767.5), ("B", 1): (1167.5, 767.5), ("B", 2): (1167.5, 32.5)}
    zs = sorted(set([0.0, 30.0, 40.0, 400.0, H / 2, z_ek, H - 30.0, H - 15.0, H - 10.0, H]))
    dik = {}
    for c, (x, y) in pos.items():
        nd = [M.dugum_ekle([x, y, z]) for z in zs]
        M.sabitle(nd[0], (0, 1, 2)); M.sabitle(nd[0], (5,))
        for a, b, za, zb in zip(nd[:-1], nd[1:], zs[:-1], zs[1:]):
            M.cubuk(a, b, dis if zb <= z_ek + 1e-6 else ic, n=2, ad=f"dikme {c[0]}{c[1]}", grup="dikme")
        dik[c] = dict(zip(zs, nd))

    def ofs(nd, dx=0.0, dy=0.0):
        q = M.dugum_ekle(M.dugum[nd] + np.array([dx, dy, 0.0]))
        M.eleman_ekle(nd, q, RIJIT, ad="ofset", grup="ofset")
        return q
    # ünite yerel → global: ünite B için (dx, dy) işaret değiştirir (180° dönme)
    def sg(u):
        return 1.0 if u == "A" else -1.0
    for u in ("A", "B"):
        s_ = sg(u)
        k1, k2 = (u, 1), (u, 2)       # A: k1 y 32,5, k2 y 767,5 ; B: k1 y 767,5, k2 y 32,5 (döndürülmüş)
        # travers (rijit kaynak)
        M.cubuk(dik[k1][H - 10.0], dik[k2][H - 10.0], sec["travers"], n=4, ad=f"travers {u}", grup="travers")
        # X lamaları: katman 1 alt k1 → üst k2 ; katman 2 alt k2 → üst k1
        for j, (ka, kb, dxl) in enumerate(((k1, k2, -45.0), (k2, k1, -38.5)), 1):
            pa = ofs(dik[ka][30.0], dx=s_ * dxl, dy=s_ * (12.5 if ka == k1 else -12.5))
            pb = ofs(dik[kb][H - 15.0], dx=s_ * dxl, dy=s_ * (12.5 if kb == k1 else -12.5))
            M.eleman_ekle(M.mafsal(pa), M.mafsal(pb), sec["lama_X"], ad=f"X lama {u}{j}", grup="lama_X", cekme=True)
    # yatay kollar: A'nın kolu y ≈ 0 kenarında (A1–B2), B'ninki y ≈ 800 kenarında (B1–A2)
    for (ka, kb, dy) in ((("A", 1), ("B", 2), 20.5), (("B", 1), ("A", 2), -20.5)):
        xa = pos[ka][0]; xb = pos[kb][0]
        pa = ofs(dik[ka][H - 10.0], dx=33.5 if xa < 600 else -33.5, dy=dy)
        pb = ofs(dik[kb][H - 10.0], dx=33.5 if xb < 600 else -33.5, dy=dy)
        M.cubuk(pa, pb, sec["ust_bag"], n=4, ad=f"yatay kol {ka[0]}", grup="kol_y", mafsal_i=True, mafsal_j=True,
                ref=np.array([0, 0, 1.0]))
    # çapraz kollar (yalnız çekme): A'nınki y ≈ 800 kenarında: A2 alt → B1 tepe ; B'ninki y ≈ 0: B2 alt → A1 tepe
    for (ka, kb, dy) in ((("A", 2), ("B", 1), 37.5), (("B", 2), ("A", 1), -37.5)):
        xa = pos[ka][0]; xb = pos[kb][0]
        pa = ofs(dik[ka][40.0], dx=20.0 if xa < 600 else -20.0, dy=dy)
        pb = ofs(dik[kb][H - 30.0], dx=-20.0 if xb > 600 else 20.0, dy=dy)
        M.eleman_ekle(M.mafsal(pa), M.mafsal(pb), sec["lama"], ad=f"çapraz kol {ka[0]}", grup="lama_kol", cekme=True)
    tepe = {c: v[H] for c, v in dik.items()}
    return M, dik, tepe


def r3(m=750, Hs=(1010, 1250, 1500, 1750), d=(65, 3)):
    global BX, BY, LT_MAX, D_DELIK
    eski = (BX, BY, LT_MAX, D_DELIK)
    BX, BY, LT_MAX, D_DELIK = 1135.0, 735.0, 958.0, 24.0      # 2·958 − H = 1916 − H = CAD bindirmesi; pencere 24×12
    S = kesit_seti("6082-T6", d=d)
    S["lama"] = lama_kesit(34, 3); S["lama_X"] = lama_kesit(34, 2.5)
    S["ust_bag"] = yassi(100, 20, 2.5, "6082-T6"); S["travers"] = yassi(100, 20, 2.5, "6082-T6")
    out = {}
    for H in Hs:
        res = konsept_kontrol(H, m, "6082-T6", S, model=r3_modeli)
        ok = [r for r in res if "hata" not in r]
        sb = [r for r in ok if r["lc"].startswith(("K3a", "K2", "K4", "F1"))]
        sy = [r for r in ok if r["lc"].startswith(("K1a", "F3"))]
        wb = min(sb, key=lambda r: r["oran"]); wy = min(sy, key=lambda r: r["oran"])
        lmin = min(r["lam"] for r in ok); lc_l = min(ok, key=lambda r: r["lam"])["lc"]
        out[f"H{H}"] = dict(Sb_grubu=dict(oran=wb["oran"], S=round(3 * wb["oran"], 2), lc=wb["lc"], kritik=wb["kritik"]),
                            Sy_grubu=dict(oran=wy["oran"], S=round(2 * wy["oran"], 2), lc=wy["lc"], kritik=wy["kritik"]),
                            lam_min=lmin, lam_lc=lc_l, u_tepe_max=max(r["u_tepe"] for r in ok), tum=res)
        print(f"R3 İÇ □{d[0]}×{d[1]} H{H}: S_b-grubu oran {wb['oran']:.3f} [{wb['lc']}: {wb['kritik']}] | S_y-grubu oran {wy['oran']:.3f} "
              f"[{wy['lc']}: {wy['kritik']}] | λ_min {lmin:.2f} ({lc_l})")
    BX, BY, LT_MAX, D_DELIK = eski
    return out



def surgu_k80():
    """K-80 yaylı sürgü diş (C45 QT, genişlik b 22, yük yüksekliği h 10; f_y 430 / f_u 650 TAHMİN, EN 10083-2 +QT DOĞRULANMALI).
    Yük noktası: iç Al cidarın ortası. Kılavuz basıncı: doğrusal basınç dağılımı (konsol pim–delik): p_max = F/(b·L)·(4 + 6a/L),
    a = kılavuz ön ucundan yük noktasına, L = kılavuzlu boy. Çelik kılavuz ezilme sınırı 1,5·f_y (S355: 532 MPa; EN 1993-1-8
    Tablo 3.10 pim ezilmesi biçimi, f_y tabanlı → S ≥ 2). CAD R3 (72dd038, _ks.kanca): kılavuz = bilezik deliği (t 3) + dışarıda
    3 mm U plaka (sürgü kuyruğu 5 mm içinde) → L ≈ 8, a ≈ 5 (bilezik iç yüzü n 3 → yük n 8)."""
    W = 750 * G
    yuk = {"K3a, köşede 2 sürgü paylaşır": W / 4 * PHI_K * FE / 2,
           "kaçırma: çiftin bir sürgüsü oturmamış (bağımsız yay)": W / 4 * PHI_K * FE,
           "kaçırma: bir köşe oturmamış, öbür köşenin 2 sürgüsü ünite K3a": W / 4 * PHI_K * (FE + 1.0) / 2,
           "çift arıza: tek sürgü ünite K3a (tasarım durumu değil, bilgi)": W / 4 * PHI_K * (FE + 1.0)}
    b, h, fy, fu, fb = 22.0, 10.0, 430.0, 650.0, 1.5 * 355.0
    kil = {"CAD R3: L 8, a 5": (8.0, 5.0), "bilezik pedi t6 + blok 10 (L 16, a 5)": (16.0, 5.0), "K-80: L 33, a 5": (33.0, 5.0)}
    out = {}
    for ad, F in yuk.items():
        r = dict(F_kN=round(F / 1e3, 2), S_egilme=round(fy / (F * 5.0 / (b * h * h / 6)), 2),
                 S_kesme=round(fu / math.sqrt(3) / 1.25 / (1.5 * F / (b * h)), 2))
        for k, (L, a) in kil.items():
            p = F / (b * L) * (4 + 6 * a / L)
            r[f"S_kilavuz [{k}]"] = round(fb / p, 2)
        # CAD U kılavuz üst plakası: kuyruk tepkisi R_B = F·(a_yük)/(kol) ≈ 1,63 F, 3 mm plaka iki yan plakaya kaynaklı
        RB = 1.63 * F
        sig_yan = (RB * 5.0 / 2) / (3 * 22 ** 2 / 6)          # iki yan plaka konsol (n 10 boy, yük ortası 5)
        r["S_U_yan_plaka (CAD)"] = round(355 / sig_yan, 2)
        r["S_U_ust_plaka (CAD, 27 açıklık, 10 genişlik, t3)"] = round(355 / ((RB * 27 / 8) / (10 * 9 / 6)), 2)
        out[ad] = r
    return out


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
    if ne in ("konsept", "hepsi"):
        res["konsept"] = konsept()
    if ne in ("r3", "hepsi"):
        res["r3_ic_72dd038"] = r3()
        res["r3_ic_72dd038_dikme75x3"] = r3(d=(75, 3))
        res["surgu_k80"] = surgu_k80()
        for k, v in res["surgu_k80"].items():
            print(k, v)
    if ne in ("cad", "hepsi"):
        res["cad_f000b68"] = konsept_cad()
    if ne in ("k78", "hepsi"):
        res["k78"] = konsept_k78()
    if ne in ("diger", "hepsi"):
        res["makas"] = makas(); res["makas_Al_gerekli"] = [makas_gerekli(H=h) for h in (1000, 1750)]
        res["halat"] = halat(); res["mandal"] = mandal(); res["bx_duyarlilik"] = bx_duyarlilik()
        print(json.dumps({k: res[k] for k in ("makas", "makas_Al_gerekli", "halat", "bx_duyarlilik")}, ensure_ascii=False, indent=0, default=float))
        md = res["mandal"]; print(md["yukler_kN"], md["kayma_phi"]); [print(d) for d in md["dis"]]
        [print(r) for r in md["kopru"] if r["t_al"] == 3.0]
    json.dump(res, open(p, "w"), ensure_ascii=False, indent=1, default=float)
