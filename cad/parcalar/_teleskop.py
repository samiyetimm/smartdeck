"""Teleskop kol yardımcıları (X çaprazı SD-XC, bacak SD-KL-1x, yatay kol SD-KL-0x) — Kerem KARAR a1.9 (2026-12-04).
Yerel kol çerçevesi (a, b, c) = (x: pim ekseni, n: kol düzleminde dik, s: boru ekseni). Boru kesitleri parametrik
(P.XC_B0, P.XC_T, P.XC_ADIM, P.XC_N). Delik konumları her H için hesaplanır (I-09 rev, a1.9-4):
  kademe 1 (dış) — H'ye göre delikler (alt uçtan L/2 − 280); kademe 2 — iki sabit delik (uçlardan 40);
  kademe 3 (iç) — H'ye göre delikler (alt uçtan 1000 − L/2). Pim 1: kademe 2 alt deliği ↔ kademe 1; pim 2: kademe 2 üst
  deliği ↔ kademe 3. Böylece her pimin geçtiği yerde yalnız iki boru bulunur (üçüncü kademe orada yok, kontrol edildi).
"""
import numpy as np
from _ortak import P, AG

RENK_H = P.RAL_HEX + ["#8D9399"]   # 7 kademe + katlı taşıma deliği (gri, RAL 7004 TAHMİN)


def yildiz_plaka(poly, c, r, t, n=64, ad="", renk=(0.7, 0.72, 0.75)):
    """(u, v) düzleminde c merkezine göre yıldız biçimli dış çokgen, c'de Ø2r delik, kalınlık w ∈ [0, t].
    Döner Ag (u, v, w)."""
    poly = np.asarray(poly, float); c = np.asarray(c, float)
    ang_v = np.arctan2(poly[:, 1] - c[1], poly[:, 0] - c[0])
    angs = np.unique(np.round(np.concatenate([ang_v, np.linspace(-np.pi, np.pi, n, endpoint=False)]), 9))
    dis = []
    for a in angs:
        d = np.array([np.cos(a), np.sin(a)]); best = None
        for k in range(len(poly)):
            p, q = poly[k], poly[(k + 1) % len(poly)]
            M = np.array([d, p - q]).T
            if abs(np.linalg.det(M)) < 1e-12:
                continue
            tt, ss = np.linalg.solve(M, p - c)
            if tt > 1e-9 and -1e-9 <= ss <= 1 + 1e-9 and (best is None or tt < best):
                best = tt
        dis.append(c + best * d)
    dis = np.array(dis); ic = c + r * np.column_stack([np.cos(angs), np.sin(angs)])
    m = len(angs)
    V = [(*p, 0.0) for p in dis] + [(*p, 0.0) for p in ic] + [(*p, t) for p in dis] + [(*p, t) for p in ic]
    D0, I0, D1, I1 = 0, m, 2 * m, 3 * m
    T = []
    for k in range(m):
        j = (k + 1) % m
        T += [(D0 + k, I0 + j, D0 + j), (D0 + k, I0 + k, I0 + j)]        # alt yüz
        T += [(D1 + k, D1 + j, I1 + j), (D1 + k, I1 + j, I1 + k)]        # üst yüz
        T += [(D0 + k, D0 + j, D1 + j), (D0 + k, D1 + j, D1 + k)]        # dış kenar
        T += [(I0 + k, I1 + j, I0 + j), (I0 + k, I1 + k, I1 + j)]        # delik duvarı
    a = AG.Ag(V, T, ad, renk)
    if AG.hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


def boru(b, t, s0, s1, delik_n=(), delik_x=(), ad="", renk=(0.74, 0.77, 0.80), renkli=None, d=None):
    """□b×t boru, eksen c (s0…s1), merkez (0, 0). delik_n: ±n (b) yüzlerinde s konumları; delik_x: ±a yüzlerinde.
    renkli: [(s, renk_hex)] → deliğin çevresinde 20 mm renk bandı (dış yüz)."""
    dn = P.XC_KADEME_D if d is None else d      # ±n: X/bacak kademe delikleri (rev D K-28: Ø12,5)
    dx = P.XC_DELIK_D if d is None else d       # ±a: kol kilit delikleri Ø10,5
    pr, S, sab, yuz = AG.kare_profil(b, P.XC_RO_K * t, 0.0, 0.0)
    dl = [(yuz[f], s - s0, dn, dn / 2 + 3.0) for s in delik_n for f in ("-y", "+y")]
    dl += [(yuz[f], s - s0, dx, dx / 2 + 3.0) for s in delik_x for f in ("-x", "+x")]
    a = AG.kalin_sac(pr, S, sab, 0.0, s1 - s0, [], t, dl, True, hs=8.0, hz=25.0, ad=ad, renk=renk).tasi((0, 0, s0))
    if renkli:
        C = np.tile(renk, (len(a.T), 1)); cc = a.V[a.T].mean(1)
        dis = np.maximum(np.abs(cc[:, 0]), np.abs(cc[:, 1])) > b / 2 - 0.6
        for s, h in renkli:
            C[dis & (np.abs(cc[:, 2] - s) < 10.0)] = AG_hex(h)
        a.yuz_renk = C
    return a


def AG_hex(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def burc(L, ad="SD-BK-01-1", renk=(0.55, 0.57, 0.60)):
    """Çapraz burç Ø16×2,75 (Ø10,5), eksen a, a ∈ [−L/2, L/2]."""
    r = P.BK1_BURC_D2 / 2

    def profil(s):
        a = s / r; nn = np.array([np.cos(a), np.sin(a)]); return r * nn, nn
    S = 2 * np.pi * r
    g = AG.kalin_sac(profil, S, list(np.linspace(0, S, 33)), 0.0, L, [], P.BK1_BURC_T2, [], True, hs=S / 32,
                     hz=L / 2, ad=ad, renk=renk)
    return g.dondur(AG.Ry(np.pi / 2)).tasi((-L / 2, 0, 0))


def pim(L, ad="SD-PM-10", renk=(0.45, 0.47, 0.50), d=None, bas_d=None):
    """Ø10 bilyeli tutsak pim (kademe pimi rev D: SD-PM-13 Ø12, d=P.PM13_D), eksen b (n), gövde b ∈ [−L/2, L/2],
    baş +b ucunda, halka."""
    d = P.PM10_D if d is None else d; bas_d = P.PM10_BAS_D if bas_d is None else bas_d
    g = AG.silindir(d / 2, L, 20, ad, renk).tasi((0, 0, -L / 2))
    b = AG.silindir(bas_d / 2, P.PM10_BAS_L, 20, ad + " baş", renk).tasi((0, 0, L / 2))
    Rh = P.PM10_HALKA_D / 2
    h = AG.simit(Rh, 1.5, 30, 8, ad + " halka", (0.80, 0.16, 0.12)).tasi((0, 0, L / 2 + P.PM10_BAS_L + 1.5))  # düz (eksene dik)
    R = AG.Rx(-np.pi / 2)   # z -> y (n)
    return [m.dondur(R) for m in (g, b, h)]


def cerceve(P0, P1, kacik, uzak):
    """Kol çerçevesi. P0 alt pim, P1 üst pim (global). Boru ekseni (P0 + kacik·en) → P1.
    uzak: alt dikmeden uzaklaşan yön (global birim, kol düzleminde). Döner dict(O, ex, en, es, L, p0, p1) — p0, p1 yerel."""
    P0, P1 = np.asarray(P0, float), np.asarray(P1, float)
    es0 = (P1 - P0) / np.linalg.norm(P1 - P0)
    en0 = np.asarray(uzak, float) - np.dot(uzak, es0) * es0; en0 /= np.linalg.norm(en0)
    O = P0 + kacik * en0
    es = (P1 - O) / np.linalg.norm(P1 - O)
    en = en0 - np.dot(en0, es) * es; en /= np.linalg.norm(en)
    ex = np.cross(en, es)
    M = np.column_stack([ex, en, es])
    yerel = lambda p: M.T @ (np.asarray(p, float) - O)
    return {"O": O, "ex": ex, "en": en, "es": es, "M": M, "L": float(np.linalg.norm(P1 - O)), "p0": yerel(P0),
            "p1": yerel(P1)}


def yerlestir(a, cf):
    b = a.kopya(); b.V = a.V @ cf["M"].T + cf["O"]
    if np.linalg.det(cf["M"]) < 0:
        b.T = b.T[:, ::-1]
    return b


# ---------------------------------------------------------------- uç parçaları (yerel a, b=n, c=s)
def _x_plaka(poly_sn, c_sn, r, a0, t, ad, renk):
    """(s, n) düzleminde yıldız plaka, kalınlık a ∈ [a0, a0 + t]."""
    g = yildiz_plaka(poly_sn, c_sn, r, t, 64, ad, renk)
    # (u = s, v = n, w) -> (a = w + a0, b = n, c = s)
    V = g.V; g.V = np.column_stack([V[:, 2] + a0, V[:, 1], V[:, 0]])
    g.T = g.T[:, ::-1]
    if AG.hacim(g) < 0:
        g.T = g.T[:, ::-1]
    return g


def alt_uc(b, t, kacik, ad="SD-XC-01 alt uç", renk=(0.74, 0.77, 0.80)):
    """□b dış kademe alt ucu (Kerem a1.9-3): pim (s = 0, n = −kacik), dikme tarafında R = b/2 − kacik yay,
    x-duvarları yıldız plaka (burç deliği Ø16), n+ duvarı s −R…R, n− duvarı s 0…R, uç plakası s −R. Döner dict."""
    h = b / 2; R = h - kacik; pc = (0.0, -kacik)
    arc = [(R * np.cos(f), -kacik + R * np.sin(f)) for f in np.linspace(-np.pi / 2, -np.pi, 9)]
    poly = [(R, -h)] + arc + [(-R, h), (R, h)]
    rb = P.BK1_BURC_D2 / 2
    p = {ad + " x-duvar −": _x_plaka(poly, pc, rb, -h, t, ad, renk),
         ad + " x-duvar +": _x_plaka(poly, pc, rb, h - t, t, ad, renk),
         ad + " n+ duvar": AG.kutu(-h + t, h - t, h - t, h, -R, R, 8.0, ad, renk),
         ad + " n− duvar": AG.kutu(-h + t, h - t, -h, -h + t, 0.0, R, 8.0, ad, renk),
         ad + " uç plakası": AG.kutu(-h + t, h - t, -kacik, h - t, -R, -R + t, 8.0, ad, renk),
         "SD-BK-01-1 burç (alt)": burc(b).tasi((0, -kacik, 0))}
    return p


def ust_uc(b, t, ad="SD-XC-03 üst uç", renk=(0.74, 0.77, 0.80)):
    """□b iç kademe üst ucu: pim (s' = 0, n = 0), yarım daire R = b/2 (s' > 0), x-duvarları yıldız plaka, n duvarları
    s' −R…0. s' = s − L (üst pim). Döner dict (yerel s' ile; çağıran L kadar öteler)."""
    h = b / 2; R = h
    arc = [(R * np.cos(f), R * np.sin(f)) for f in np.linspace(-np.pi / 2, np.pi / 2, 17)]
    poly = [(-R, -h)] + arc + [(-R, h)]
    rb = P.BK1_BURC_D2 / 2
    return {ad + " x-duvar −": _x_plaka(poly, (0, 0), rb, -h, t, ad, renk),
            ad + " x-duvar +": _x_plaka(poly, (0, 0), rb, h - t, t, ad, renk),
            ad + " n+ duvar": AG.kutu(-h + t, h - t, h - t, h, -R, 0.0, 8.0, ad, renk),
            ad + " n− duvar": AG.kutu(-h + t, h - t, -h, -h + t, -R, 0.0, 8.0, ad, renk),
            "SD-BK-01-1 burç (üst)": burc(b)}


def ust_dil(b, t, ad="SD-XC-03 üst uç", renk=(0.74, 0.77, 0.80)):
    """Paket B (K-39/K-40): □b iç kademe üst ucu dil t8 × b28, pim (s' 0) eksende, uç yayı R14 pim merkezli, Ø10,5 delik
    (Ø10 pim, dil yatak); boru ucu s' −XDIL_BOY, uç plakası □b × t8 (s' −XDIL_BOY … +8), dil boruya XDIL_ICERI girer.
    Döner dict (yerel s'; çağıran L kadar öteler)."""
    r = P.XDIL_B / 2; s0 = -P.XDIL_BOY - P.XDIL_ICERI
    poly = [(s0, -r), (0.0, -r)] + [(r * np.cos(f), r * np.sin(f)) for f in np.linspace(-np.pi / 2, np.pi / 2, 17)][1:] + [(s0, r)]
    h = b / 2
    return {ad + " uç plakası": AG.kutu(-h, h, -h, h, -P.XDIL_BOY, -P.XDIL_BOY + P.XDIL_UC_T, 8.0, ad.split()[0] + "-2", renk),
            ad + " dil": _x_plaka(poly, (0, 0), P.XC_DELIK_D / 2, -P.XDIL_T / 2, P.XDIL_T, ad.split()[0] + "-3", renk)}


# ---------------------------------------------------------------- X ölçü zinciri (a1.9-4)
def L_X(H=None, kol=1):
    """X pimden pime boy. H None → katlı (H1000, B ekseni y P.B_KATLI_Y). kol 1: A alt → B üst; kol 2: B alt → A üst.
    Paket B (K-34): üst pimler A y 77 (e_y 42) / B y 714 (e_y 51) → iki kolun boyu farklı (Δy 614 / 623)."""
    eB_ust = (P.PALET_W - P.DK1_B / 2) - P.X_UST_Y_B          # B ekseni → B üst pimi (rev D 57, paket B 51)
    eB_alt = P.X_PIM_Y_ALT - P.DK1_B / 2                      # B ekseni → B alt pimi (65)
    if H is None:
        dy = (P.B_KATLI_Y - eB_ust) - P.X_PIM_Y_ALT if kol == 1 else (P.B_KATLI_Y - eB_alt) - P.X_UST_Y_A
        return float(np.hypot(dy, 1000.0 + P.DK3_X_PIM_Z - P.X_PIM_Z0))
    dy = (P.X_UST_Y_B - P.X_PIM_Y_ALT) if kol == 1 else (P.PALET_W - P.X_PIM_Y_ALT - P.X_UST_Y_A)
    return float(np.hypot(dy, H + P.DK3_X_PIM_Z - P.X_PIM_Z0))


def x_kademeler(bacak=False):
    """Kesitler: [(b, t)] dıştan içe. X: P.XC_T_K (paket B: 2,5/2,5/3,0); bacak (SD-KL-1x): P.XC_T (K-34: □38×2,5 kalır)."""
    return [(P.XC_B0 - k * P.XC_ADIM, P.XC_T if bacak else P.XC_T_K[k]) for k in range(P.XC_N)]


def x_delikler(kol=1):
    """Her H (ve 'katlı') için: L, b2 (kademe 2 alt ucu, s), kademe 1 deliği (alt uçtan), kademe 3 deliği (alt uçtan),
    bindirmeler. s: alt pim ekseni (kol yerel, boru ekseni doğrultusu)."""
    L1, L2, L3 = P.XC_L; R1 = P.XC_B0 / 2 - P.XC_KACIK; e = P.XC_E_SABIT
    out = {}
    for k, H in enumerate(list(P.H_KADEMELER) + [None]):
        L = L_X(H, kol)
        b2 = (L - (L2 + L3 - L1 + R1)) / 2
        if H is None and getattr(P, "XC_KATLI_B2", None) is not None:
            b2 = P.XC_KATLI_B2          # katlı: orta kademe aşağıda (üst ucu B dikme yüzünden uzak)
        h1 = b2 + e + R1
        h3 = b2 + L2 - e - (L - L3)
        out["katlı" if H is None else f"H{H}"] = {
            "L": round(L, 1), "b2": round(b2, 2), "k1_delik": round(h1, 2), "k3_delik": round(h3, 2),
            "bindirme12": round(L1 - R1 - b2, 1), "bindirme23": round(b2 + L2 - (L - L3), 1),
            "renk": RENK_H[k], "ral": (P.RAL_NO + ["7004"])[k],
            "k3_alt_ust_pim1": round((L - L3) - (b2 + e), 1)}
    return out
