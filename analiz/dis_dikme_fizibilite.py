#!/usr/bin/env python3
"""İnce dış dikme fizibilitesi (Deniz Arslan, 2026-12-07, Sami canlı).

Soru: dikme palet ayak izinin DIŞINA (kısa uçta x ≤ 15 mm, uzun kenarda y ≤ 10 mm)
alınırsa §13 yöntemiyle S_b ≥ 3,0 / S ≥ 2,0 sağlanır mı; en hafif kombinasyon hangisi?

Yöntem (kaba fizibilite, §13.1.4 kapalı form; çerçeve özdeğeri yok):
  * Dikme tek eleman, alt mesnet z = 0 (köşe kavrama, yanal tutma), üst mesnet z = H.
  * Mod (i)  portal: x ya da y yönünde çapraz yok, rijit üst kiriş + mafsallı taban → K = 2,0
    (yatıklık modu), yatay kuvvet dikme tepesine moment V·H yapar.
  * Mod (ii) çaprazlı: uzun kenar dışında (y ≤ 10) ve kısa uç dışında (x ≤ 15) çekme lamaları (X),
    dikme yatıklıksız → K = 1,0; yatay kuvvet lama + dikme ekseni kuvvetine döner.
  * Mod (iii) form kilidi: kurulumda (LC-K) komşu yok → güvenilmez, hesapta 0 (§14.3, §14.4).
  * Teleskopta tek parça bölgesi belirleyici: kesit = tek parça (iç boru / tek L / tek lama).
  * Kusur e_tot = H/200 + 0,248·(δ_max / L_ov)·H (§13.1.1, n = 2).
  * Ncr zayıf asal eksende (I_min, brüt kesit). Eğilme gerilmesi simetrik olmayan eğilme formülüyle
    (σ = rᵀJ⁻¹M̃), kusur zayıf asal yönde ve en kötü işarette; bütün eğilme 1/(1 − αN/Ncr,min) ile büyütülür.
  * Yerel burkulma (sınıf 4): EN 1993-1-5 §4.4 etkin genişlik (çıkıntı: kσ 0,43, ρ = (λp − 0,188)/λp²;
    iç levha: kσ 4, ρ = (λp − 0,22)/λp²), düzgün basınç kabulü (muhafazakâr). Gerilme ve kaçıklık etkin kesitle.
  * t_tasarım = t − 0,04 (G4).
Bütün yük durumu değerleri şartnameden (§5.4, §14.1, §14.4); ek varsayımlar TAHMİN diye işaretli.

Çalıştırma: python3 analiz/dis_dikme_fizibilite.py   → analiz/sonuclar/dis_dikme_fizibilite.json
"""
import json
import math
import os

import numpy as np

E_ST, FY_ST, FU_ST, RHO_ST = 210000.0, 350.0, 420.0, 7.85e-6   # S350GD (§13.7-2)
E_AL, FY_AL, RHO_AL = 70000.0, 250.0, 2.70e-6                  # 6082-T6; kaynaksız (HAZ ~125, TAHMİN)
TCOR = 0.04
W = 750 * 9.81 / 1000.0          # kN, üst palet + yük
HS = [1000, 1500, 1750]
DMAX = 2.0                       # mm, bindirmede en büyük dik boşluk (TAHMİN: 1 nominal + sac/düzlük toleransı)
LOV = 250.0                      # mm, en kısa bindirme (TAHMİN)
SEAT = (40.0, 40.0)              # üst palet köşe yükü: 80×80 oturak pedi merkezi (§21.2 köşe izi; TAHMİN)
CAPTURE = 7.5                    # mm, ±15 yakalama → temas merkezi en çok 7,5 içeri kayar (TAHMİN)
X_BUDGET, Y_BUDGET = 15.0, 10.0  # mm, dorse sınırları (uçta 19,1'in toleranslı hali TAHMİN; yanda §21.1)
HK4 = 3.7                        # kN, LC-K4 sürtme (§14.4)
Z_K4 = 60.0                      # mm, K4 kuvvetinin düğüm üstü kolu (başlık üstü, §14.4)
HK1 = 2.5                        # kN, LC-K1a forklift, z = 400 (§14.4)


# ---------------------------------------------------------------- kesit
def kesit(rects, t_nom_for_mass=None, rho=RHO_ST):
    """rects: (x0, x1, y0, y1, işaret). Dönüş: A, merkez, I_x(x-yönü eğilme), I_min, W_min, W_x."""
    A = sum(s * (x1 - x0) * (y1 - y0) for x0, x1, y0, y1, s in rects)
    xc = sum(s * (x1 - x0) * (y1 - y0) * (x0 + x1) / 2 for x0, x1, y0, y1, s in rects) / A
    yc = sum(s * (x1 - x0) * (y1 - y0) * (y0 + y1) / 2 for x0, x1, y0, y1, s in rects) / A
    Jxx = Jyy = Jxy = 0.0   # ∫x², ∫y², ∫xy merkeze göre
    for x0, x1, y0, y1, s in rects:
        b, h = x1 - x0, y1 - y0
        a = b * h
        dx, dy = (x0 + x1) / 2 - xc, (y0 + y1) / 2 - yc
        Jxx += s * (h * b ** 3 / 12 + a * dx * dx)
        Jyy += s * (b * h ** 3 / 12 + a * dy * dy)
        Jxy += s * a * dx * dy
    M = np.array([[Jxx, Jxy], [Jxy, Jyy]])
    ev, evec = np.linalg.eigh(M)
    n = evec[:, 0]                       # zayıf yönde ötelenme doğrultusu
    pts = [(x, y) for x0, x1, y0, y1, s in rects if s > 0 for x in (x0, x1) for y in (y0, y1)]
    cmin = max(abs(n[0] * (x - xc) + n[1] * (y - yc)) for x, y in pts)
    cx = max(abs(x - xc) for x, y in pts)
    return dict(A=A, xc=xc, yc=yc, Ix=Jxx, Iy=Jyy, Imin=ev[0], Wmin=ev[0] / cmin, Wx=Jxx / cx,
                yon_min=(round(float(n[0]), 3), round(float(n[1]), 3)), n=n, Jinv=np.linalg.inv(M),
                pts=[(x - xc, y - yc) for x, y in pts])


def sigma_egilme(sec, Mvec):
    """Simetrik olmayan eğilme: σ = rᵀ J⁻¹ M̃ (M̃ = (∫σx, ∫σy)), N·mm → MPa; en büyük |σ|."""
    ab = sec["Jinv"] @ np.asarray(Mvec, float)
    return max(abs(ab[0] * x + ab[1] * y) for x, y in sec["pts"])


def L_kesit(ax, by, t, k=0.0, ky=None):
    """Köşe L. İç yüzler x = −k, y = −ky. S-levha kısa uç dışında (y boyunca by), U-levha uzun kenar dışında (x boyunca ax)."""
    ky = k if ky is None else ky
    ox, oy = -k - t, -ky - t
    return [(ox, ox + t, oy, oy + by, 1), (ox + t, ox + ax, oy, oy + t, 1)]


def rho_cikinti(c, t, E, fy):
    lp = math.sqrt(fy / sigma_cr_levha(c, t, 0.43, E))
    return 1.0 if lp <= 0.748 else min(1.0, (lp - 0.188) / lp ** 2)


def rho_ic(b, t, E, fy):
    lp = math.sqrt(fy / sigma_cr_levha(b, t, 4.0, E))
    return 1.0 if lp <= 0.673 else min(1.0, (lp - 0.22) / lp ** 2)


def boru_rect(x1, d, b, y0, t, rho_b=1.0):
    """Dikdörtgen boru, pozitif dikdörtgenlerle; geniş duvarlarda (b yönü) etkin genişlik ρ (ortası atılır)."""
    xa = x1 - d
    r = [(xa, x1, y0, y0 + t, 1), (xa, x1, y0 + b - t, y0 + b, 1)]          # dar duvarlar (d yönü)
    c = b - 2 * t
    e = rho_b * c / 2
    for xw0, xw1 in ((xa, xa + t), (x1 - t, x1)):                              # geniş duvarlar
        r += [(xw0, xw1, y0 + t, y0 + t + e, 1), (xw0, xw1, y0 + b - t - e, y0 + b - t, 1)]
    return r


def secenekler():
    out = []
    # --- S1 yassı dikdörtgen boru, kısa uç yüzüne yaslı (iç-dış teleskop; iç boru belirleyici)
    for d, b, t, ti in [(15, 120, 2.0, 1.5), (15, 200, 2.0, 1.5), (19, 150, 3.0, 2.0), (19, 200, 3.0, 2.0)]:
        g = 1.0
        di, bi = d - 2 * t - g, b - 2 * t - g
        tc = ti - TCOR
        x1 = -(t + g / 2)
        rect = boru_rect(x1, di, bi, 0.0, tc)
        rb = rho_ic(bi - 3 * ti, tc, E_ST, FY_ST)
        rect_eff = boru_rect(x1, di, bi, 0.0, tc, rb)
        m_dis = (2 * (d + b) - 4 * t) * t * RHO_ST * 1000
        m_ic = (2 * (di + bi) - 4 * ti) * ti * RHO_ST * 1000
        out.append(dict(ad=f"S1 yassı boru {d}×{b}×{t} / iç {di:.0f}×{bi:.0f}×{ti}", tip="S1", mat="çelik",
                        rect=rect, rect_eff=rect_eff, rho=round(rb, 2), E=E_ST, fy=FY_ST, kgm=(m_dis + m_ic) / 2,
                        x_der=d, y_der=0, dmax=DMAX, lov=LOV, boy=2.145, tel="iç-dış boru (iç et ≤ 2, iç derinlik ≤ 10–12)"))
    # --- S2 iki lama üst üste kayan (lap); bindirme dışında tek lama taşır
    for t, b in [(6, 150), (7, 200)]:
        tc = t - TCOR
        out.append(dict(ad=f"S2 lap 2× lama {b}×{t}", tip="S2", mat="çelik",
                        rect=[(-2 * t - 1, -t - 1 - (t - tc), 0, b, 1)], rect_eff=[(-2 * t - 1, -t - 1 - (t - tc), 0, b, 1)],
                        rho=1.0, E=E_ST, fy=FY_ST, kgm=b * t * RHO_ST * 1000, x_der=2 * t + 1, y_der=0,
                        dmax=DMAX, lov=LOV, boy=2.145, tel="iki lama + kılavuz kroşe + pim"))
    # --- S3 köşe L (dıştan saran), iç içe iki L; tek L belirleyici (dış L, büyük kaçıklık)
    for mat, E, fy, rho in [("çelik", E_ST, FY_ST, RHO_ST), ("Al 6082", E_AL, FY_AL, RHO_AL)]:
        for t in (3.0, 4.0, 4.5):
            for ax in (60, 80, 100, 120, 150):
                for by in (60, 80, 100):
                    tc = t - TCOR
                    rect = L_kesit(ax, by, tc, k=t + 1.0)   # dış L: iç L (t) + 1 boşluk ötede
                    rx, ry = rho_cikinti(ax - t, tc, E, fy), rho_cikinti(by - t, tc, E, fy)
                    rect_eff = L_kesit(t + rx * (ax - t), t + ry * (by - t), tc, k=t + 1.0)
                    kgm = (ax + by - t) * t * rho * 1000
                    out.append(dict(ad=f"S3 köşe L {ax}(x)×{by}(y)×{t:g} {mat}", tip="S3", mat=mat,
                                    rect=rect, rect_eff=rect_eff, rho=round(min(rx, ry), 2), E=E, fy=fy, kgm=kgm,
                                    x_der=2 * t + 1, y_der=2 * t + 1, dmax=DMAX, lov=LOV, boy=2.145, tel="iç içe iki L, S-levhada kılavuz + pim (eksen x)"))
    # --- S4 sabit boy köşe L (TELESKOPSUZ): zeminden H_max + 60'a tek L, ortada kilitli katlanma eki;
    #     H ayarı L üzerinde kayan oturak bileziği (pim eksen x, renk kodlu delik). Bilezik saç 2 (y) / 3 (x).
    for t in (5.0, 6.0, 7.0, 8.0):
        for a in (70, 80, 90, 100):
            tc = t - TCOR
            # bilezik yalnız S-levhayı sarar (x: iç duvar 3 + L + dış duvar 3, gömme pim başı); y'de 1 mm montaj payı
            rect = L_kesit(a, a, tc, k=3.0, ky=1.0)
            r = rho_cikinti(a - t, tc, E_ST, FY_ST)
            rect_eff = L_kesit(t + r * (a - t), t + r * (a - t), tc, k=3.0, ky=1.0)
            out.append(dict(ad=f"S4 teleskopsuz köşe L {a}×{a}×{t:g} çelik", tip="S4", mat="çelik",
                            rect=rect, rect_eff=rect_eff, rho=round(r, 2), E=E_ST, fy=FY_ST,
                            kgm=(2 * a - t) * t * RHO_ST * 1000, x_der=t + 6, y_der=t + 1,
                            dmax=0.5, lov=150.0, boy=1.954 + 0.10,
                            tel="tek L, ortada 2 pimli bindirmeli katlanma eki; kayar oturak bileziği"))
    return out


# ---------------------------------------------------------------- §13.1.4
def alfa(N, M, A, Wm, Ncr, f):
    """Kapalı form küçük kök. N, M: kN, kN·m (birim yük). f: MPa."""
    N, M = N * 1e3, M * 1e6
    if N <= 1e-9:
        return f / (M / Wm)
    a, m, r = N / A, M / Wm, N / Ncr
    B = a + m + f * r
    disc = B * B - 4 * a * r * f
    return (B - math.sqrt(max(disc, 0.0))) / (2 * a * r)


def sigma_cr_levha(b, t, k, E):
    return k * math.pi ** 2 * E / (12 * (1 - 0.3 ** 2)) * (t / b) ** 2


def yuk_durumlari(H, mod, es, m=750.0, uzanti=0.0):
    """Köşe dikmesi için (ad, N kN, Mx kN·m, My kN·m). Mx: x yönünde öteleyen eğilme (dikmenin x-z düzlemi).
    es: başlık yükü kaçıklığı (ex, ey) m; kaçıklık momenti iki bileşenli."""
    Wm = m * 9.81 / 1000
    hG = max(500.0, (2940 - 144 - H - 144) / 2)
    zG = H + 144 + hG
    Hm = H / 1000
    L = []
    ex, ey = es
    # LC6D: eksantrik + dinamik, köşe payı 0,25(1+2·200/1200)(1+2·133/800) = 0,444 (§5.4)
    N = 0.444 * 2.0 * Wm
    L.append(("LC6D φ2 eksantrik", N, N * ex, N * ey))
    # LC-K2b: köşeye bırakma, %60 × 1,5 (§14.4) + 0,1 g sürtünme
    N = 0.6 * 1.5 * Wm
    Hs = 0.1 * 0.6 * Wm
    if mod == "ii":
        L.append(("LC-K2b köşe bırakma", N + Hs * (H + Z_K4) / 800, N * ex, N * ey + Hs * Z_K4 / 1000))
    else:
        L.append(("LC-K2b köşe bırakma", N, N * ex, N * ey + Hs * Hm))
    # LC-F1: form kilitli taşıma 0,25 g, y (devirme 800 tabanında, iki ünite → bir uçta 2 dikme)
    Nf = 0.444 * Wm + 0.25 * Wm * zG / 800 / 2
    if mod == "ii":
        L.append(("LC-F1y 0,25 g", Nf, 0.444 * Wm * ex, 0.444 * Wm * ey))
    else:
        L.append(("LC-F1y 0,25 g", Nf, 0.444 * Wm * ex, 0.444 * Wm * ey + 0.25 * Wm / 4 * Hm))
    # LC-K4: tek köşe başlığına 3,7 kN, z = H + 60; y ve x ayrı
    Ng = 0.25 * Wm
    for yon, acik, pay in (("y", 800.0, 2), ("x", 1200.0, 4)):
        dN = HK4 * (H + Z_K4) / acik
        Mh = HK4 * Z_K4 / 1000 if mod == "ii" else HK4 / pay * Hm + HK4 * Z_K4 / 1000
        # portal: kesme dikmelere paylaşılır (y: bir uçtaki 2 dikme; x: 4 dikme, TAHMİN)
        if yon == "x":
            L.append(("LC-K4x sürtme", Ng + dN, Ng * ex + Mh, Ng * ey))
        else:
            L.append(("LC-K4y sürtme", Ng + dN, Ng * ex, Ng * ey + Mh))
    # LC-K1a forklift çarpması 2,5 kN, z = 400, dikme z 0–H arasında basit kiriş (ii) / konsol-portal (i)
    a = 0.4
    Mk = HK1 * a * (Hm - a) / Hm if mod == "ii" else HK1 * a
    L.append(("LC-K1a forklift z400 (x)", Ng, Ng * ex + Mk, Ng * ey))
    L.append(("LC-K1a forklift z400 (y)", Ng, Ng * ex, Ng * ey + Mk))
    # LC-K1b: 1,0 kN dikme ucunda (§14.4). Teleskopsuz dikmede uç, oturağın (H) üstünde 'uzanti' kadar konsol.
    if uzanti > 0:
        L.append(("LC-K1b uç itme (konsol)", Ng, Ng * ex + 1.0 * uzanti / 1000, Ng * ey))
    return L


def degerlendir(s, H, mod):
    sec = kesit(s["rect"])                 # brüt: Ncr, kusur doğrultusu
    se = kesit(s["rect_eff"])              # etkin: gerilme, kaçıklık (merkez kayması dahil)
    ex = (SEAT[0] - se["xc"] + CAPTURE) / 1000
    ey = (SEAT[1] - se["yc"] + CAPTURE) / 1000
    if s["tip"] in ("S1", "S2"):
        ey = CAPTURE / 1000          # y'de yük boru genişliği içinde
    K = 1.0 if mod == "ii" else 2.0
    Ncr = math.pi ** 2 * s["E"] * sec["Imin"] / (K * H) ** 2
    etot = H / 200 + 0.248 * (s["dmax"] / s["lov"]) * H
    n = sec["n"]
    sonuc = []
    uz = (max(HS) + Z_K4 - H) if s["tip"] == "S4" else 0.0
    for ad, N, Mx, My in yuk_durumlari(H, mod, (ex, ey), uzanti=uz):
        # M̃ = (∫σx, ∫σy): x yönü ötelemesi yapan moment ∫σx bileşenidir. Kusur zayıf asal yönde, en kötü işaret.
        sig = sigb = 0.0
        exg = (SEAT[0] - sec["xc"] + CAPTURE) - (SEAT[0] - se["xc"] + CAPTURE)
        eyg = (SEAT[1] - sec["yc"] + CAPTURE) - (SEAT[1] - se["yc"] + CAPTURE)
        for sg in (1, -1):
            Mv = np.array([Mx, My]) * 1e6 + sg * N * 1e3 * etot * n
            sig = max(sig, sigma_egilme(se, Mv))
            # brüt kesit (yerel burkulma yok sayılır → üst sınır): kaçıklık brüt merkeze göre
            Mg = Mv + N * 1e3 * np.array([exg, eyg])
            sigb = max(sigb, sigma_egilme(sec, Mg))
        # kapalı forma eşdeğer: m = sig (birim yükte en büyük eğilme gerilmesi), W = 1
        a_y = alfa_s(N, sig, se["A"], Ncr, s["fy"])
        a_b = alfa_s(N, sigb, sec["A"], Ncr, s["fy"])
        sonuc.append(dict(lc=ad, N=round(N, 2), Mx=round(Mx, 3), My=round(My, 3), sig_egilme=round(float(sig), 1),
                          alfa=round(a_y, 2), alfa_brut=round(a_b, 2)))
    kritik = min(sonuc, key=lambda r: r["alfa"])
    return dict(H=H, mod=mod, Ncr_kN=round(Ncr / 1e3, 1), lam_cr=round(Ncr / 1e3 / max(r["N"] for r in sonuc), 2),
                ex_mm=round(ex * 1000, 1), ey_mm=round(ey * 1000, 1), etot_mm=round(etot, 1), rho=s["rho"], A_eff=round(se["A"]),
                min_alfa=kritik["alfa"], kritik=kritik["lc"],
                min_brut=min(r["alfa_brut"] for r in sonuc),
                min_brut_K1a_haric=min(r["alfa_brut"] for r in sonuc if "K1a" in r["lc"]) if False else
                min(r["alfa_brut"] for r in sonuc if "K1a" not in r["lc"]),
                min_etkin_K1a_haric=min(r["alfa"] for r in sonuc if "K1a" not in r["lc"]),
                K1a_brut=min(r["alfa_brut"] for r in sonuc if "K1a" in r["lc"]),
                K1a_etkin=min(r["alfa"] for r in sonuc if "K1a" in r["lc"]),
                lcler=sonuc), sec


def alfa_s(N, m, A, Ncr, f):
    """§13.1.4 kapalı form; m: birim yükte eğilme gerilmesi (MPa), N kN, Ncr N."""
    N = N * 1e3
    if N <= 1e-9:
        return f / m
    a, r = N / A, N / Ncr
    B = a + m + f * r
    return (B - math.sqrt(max(B * B - 4 * a * r * f, 0.0))) / (2 * a * r)


# ---------------------------------------------------------------- yardımcı elemanlar
def lama_kontrol(b, t, d0=10.5, fy=355.0, fu=430.0):
    """Çekme laması (S355MC): brüt akma / net kopma (G2: /1,25). Dönüş: kapasite kN."""
    tc = t - TCOR
    return min(b * tc * fy, (b - d0) * tc * fu / 1.25) / 1e3


def capraz_kontrol():
    r = []
    for H in HS:
        Ly = math.hypot(800, H)
        Lx = math.hypot(1200, H)
        Ty = HK4 * Ly / 800
        Tx = HK4 * Lx / 1200
        Cy, Cx = lama_kontrol(40, 3), lama_kontrol(30, 3)
        r.append(dict(H=H, L_kisa_uc=round(Ly), T_kisa_uc_kN=round(Ty, 2), S_kisa_uc_40x3=round(Cy / Ty, 2),
                      L_uzun_kenar=round(Lx), T_uzun_kN=round(Tx, 2), S_uzun_30x3=round(Cx / Tx, 2),
                      kalkma_y_kN=round(HK4 * (H + Z_K4) / 800, 2), kalkma_x_kN=round(HK4 * (H + Z_K4) / 1200, 2)))
    return r


def ust_dikme_kontrol():
    """Uzun kenar üst basma çubuğu: köşebent 60 (dikey, kenar dışında, y ≤ 10) × 40 (yatay, z ≥ H − 4) × 4,
    1200 boy, ortada iki pimli ek (moment taşır, TAHMİN). N = 3,7 kN (LC-K4x)."""
    t = 4 - TCOR
    rect = [(-t, 0, 0, 60, 1), (0, 40, 60 - t, 60, 1)]   # (y, z) düzleminde
    sec = kesit(rect)
    Ncr = math.pi ** 2 * E_ST * sec["Imin"] / 1200 ** 2
    e = 1200 / 200 + 1.0
    a = alfa(HK4, HK4 * e / 1000, sec["A"], sec["Wmin"], Ncr, FY_ST)
    return dict(kesit="L60×40×4", A=round(sec["A"]), Imin=round(sec["Imin"]), Ncr_kN=round(Ncr / 1e3, 1),
                alfa=round(a, 2), kg_m=round((60 + 40 - 4) * 4 * RHO_ST * 1000, 2))


def pim_kontrol(Nmax):
    """Teleskop kademe pimi: 2 × Ø10 tek kesme (lap), S-levha t4 (S355MC). §13.3 P1, P3 (f_u modları /1,25)."""
    d, t = 10.0, 4 - TCOR
    Fv = 0.6 * math.pi * d * d / 4 * 600 / 1.25 / 1e3          # C45 f_up 600 (TAHMİN)
    Fb = 2.5 * 1.0 * 420 * d * t / 1.25 / 1e3                    # k1 2,5, αb 1,0 (e1, p1 ≥ 3d0)
    Fb_lap = 1.5 * 420 * d * t / 1.25 / 1e3                       # tek bindirme, tek sıra sınırı (3.6.1(10))
    F1 = min(Fv, Fb, Fb_lap)
    return dict(pim="2 × Ø10 tek kesme", F_pim_kN=round(F1, 2), N_max_kN=round(Nmax, 2), S=round(2 * F1 / Nmax, 2))


def kutle_tahmini(oneri, S, ust):
    """Ünite (bir kısa uç) kütle tahmini, kg. Hepsi TAHMİN (el hesabı, CAD yok)."""
    boy = next(x["boy"] for x in S if x["ad"] == oneri["ad"])
    k = {
        f"2 köşe dikmesi ({oneri['ad']}, {boy:.3f} m/dikme)": 2 * boy * oneri["kg_m"],
        "S4 ise: ortada katlanma eki 2 × 1,0 + kayar oturak bileziği 2 × 1,2 (TAHMİN)": 4.4 if "S4" in oneri["ad"] else 0.0,
        "kısa uç X lama 40×3 (2 adet, H1750 boyu + delik payı)": 2 * 2.0 * 40 * 3 * RHO_ST * 1000,
        "uzun kenar X lama 30×3 (4 adet/set → 2/ünite)": 2 * 2.2 * 30 * 3 * RHO_ST * 1000,
        "uzun kenar üst köşebent L60×40×4 (2 × 600)": 2 * 0.6 * ust["kg_m"],
        "kısa uç üst kiriş yassı boru 15×80×2 (0,6 m)": 0.6 * (2 * (15 + 80) - 8) * 2 * RHO_ST * 1000,
        "köşe başlığı/oturak 2 × 0,8 (S3; S4'te bilezik içinde) (TAHMİN)": 0.0 if "S4" in oneri["ad"] else 1.6,
        "köşe kavrama (ankraj) 2 × 1,5 (TAHMİN)": 3.0,
        "pimler, yaylar, menteşe/kulak plakaları (TAHMİN)": 2.5,
    }
    return {a: round(v, 2) for a, v in k.items()}, round(sum(k.values()), 1)


def main():
    S = secenekler()
    rap = []
    for s in S:
        satir = dict(ad=s["ad"], tip=s["tip"], mat=s["mat"], kg_m=round(s["kgm"], 2),
                     x_der=s["x_der"], y_der=s["y_der"], tel=s["tel"])
        sigma = None
        for mod in ("i", "ii"):
            sonuc = []
            for H in HS:
                r, sec = degerlendir(s, H, mod)
                sonuc.append(r)
                sigma = sec
            satir[f"mod_{mod}"] = sonuc
            satir[f"min_{mod}"] = min(r["min_alfa"] for r in sonuc)
        satir.update(A=round(sigma["A"]), Imin=round(sigma["Imin"]), Ix=round(sigma["Ix"]), Wmin=round(sigma["Wmin"]),
                     yon_min=sigma["yon_min"])
        satir["sigar"] = (s["x_der"] <= X_BUDGET and s["y_der"] <= Y_BUDGET)
        rap.append(satir)

    # en hafif geçen (mod ii, S_b ≥ 3,0, dorseye sığan)
    gecen = [r for r in rap if r["min_ii"] >= 3.0 and r["sigar"]]
    for r in gecen:
        r["kolon_kg_unite"] = round(2 * r["kg_m"] * next(x["boy"] for x in S if x["ad"] == r["ad"]), 1)
    gecen.sort(key=lambda r: r["kolon_kg_unite"])
    ust = ust_dikme_kontrol()
    cap = capraz_kontrol()
    oneri = gecen[0] if gecen else None
    sonuc = dict(varsayim=dict(W_kN=round(W, 2), DMAX=DMAX, LOV=LOV, SEAT=SEAT, CAPTURE=CAPTURE,
                               X_BUDGET=X_BUDGET, Y_BUDGET=Y_BUDGET),
                 secenekler=rap, ust_basma=ust, capraz=cap)
    if oneri:
        Nmax = max(l["N"] for r in oneri["mod_ii"] for l in r["lcler"])
        sonuc["oneri"] = oneri["ad"]
        sonuc["pim"] = pim_kontrol(Nmax)
        sonuc["kutle_kalem"], sonuc["kutle_unite"] = kutle_tahmini(oneri, S, ust)

    os.makedirs(os.path.join(os.path.dirname(__file__), "sonuclar"), exist_ok=True)
    with open(os.path.join(os.path.dirname(__file__), "sonuclar", "dis_dikme_fizibilite.json"), "w") as f:
        json.dump(sonuc, f, ensure_ascii=False, indent=1)

    # ----- ekran özeti (rapora aktarılan tablolar)
    print("| Seçenek | kg/m | x/y derinlik | A | I_min (mm⁴) | min α mod (i) portal K2 | min α mod (ii) çaprazlı K1 | belirleyici (ii, H1750) | sığar |")
    print("|---|---|---|---|---|---|---|---|---|")
    goster = [r for r in rap if r["tip"] != "S3" or r["ad"].endswith(("×4 çelik", "×3 çelik", "Al 6082"))]
    for r in goster:
        if r["tip"] == "S3" and not any(k in r["ad"] for k in ("60(x)×60", "80(x)×80", "100(x)×100", "120(x)×100", "150(x)×100")):
            continue
        k = r["mod_ii"][-1]
        print(f"| {r['ad']} | {r['kg_m']:.2f} | {r['x_der']:g}/{r['y_der']:g} | {r['A']} | {r['Imin']:.3g} | "
              f"{r['min_i']:.2f} | {r['min_ii']:.2f} | {k['kritik']} (ρ {k['rho']}) | {'evet' if r['sigar'] else 'HAYIR'} |")
    print()
    if oneri:
        print("ÖNERİ:", oneri["ad"], oneri["kg_m"], "kg/m")
        for r in oneri["mod_ii"]:
            print(f"  H{r['H']}: Ncr {r['Ncr_kN']} kN, λ {r['lam_cr']}, e {r['ex_mm']}/{r['ey_mm']}, e_tot {r['etot_mm']}, ρ {r['rho']}, A_eff {r['A_eff']}, min α {r['min_alfa']} ({r['kritik']})")
            for l in r["lcler"]:
                print(f"     {l['lc']:<26} N {l['N']:6.2f}  Mx {l['Mx']:6.3f} My {l['My']:6.3f} σb {l['sig_egilme']:6.1f}  α {l['alfa']:5.2f}")
        print("  portal (i):", [(r["H"], r["min_alfa"], r["kritik"]) for r in oneri["mod_i"]])
        print("PİM:", sonuc["pim"])
        print("KÜTLE:", sonuc["kutle_kalem"], "TOPLAM", sonuc["kutle_unite"])
    print("ÜST BASMA:", ust)
    for c in cap:
        print("ÇAPRAZ:", c)
    print("Geçenler (ilk 8):", [(r["ad"], r["kg_m"], r["min_ii"]) for r in gecen[:8]])


if __name__ == "__main__":
    main()
