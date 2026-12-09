#!/usr/bin/env python3
"""DD-L8 ince dış dikme — tam 3D çerçeve modeli (Deniz Arslan, 2026-12-09).

Model: bir set = iki ünite (x = 0 ve x = 1200 kısa uçları). Dört köşede teleskopsuz köşe L (dikme),
z = 0 köşe kavrama (mafsal + burulma tutulu, ankraj), z = H'de kayar oturak bileziği (rijit gövde:
dikme düğümüne rijit bağlarla oturak noktası, lama üst pimleri, kiriş uçları), dikme uç konsolu z = 1810'a.
X çekme lamaları (yalnız çekme, iki ucu mafsallı) dört yüzde, kısa uç üst kirişi (yassı boru),
uzun kenar üst basma çubuğu (L60×40×4). Statik: PyNite (FEModel3D, tension_only iterasyonu).
Çapraz kontrol + burkulma özdeğeri: analiz/cerceve.py (numpy, doğrulanmış) aynı geometriyle.

Yöntem şartname §13 (G1–G4, 13.1.1–13.1.4, 13.2): her basınç elemanında
  α = kapalı form (13.1.4), a = N/A_net, m = σ_eğilme(M_I + N·e_tot) (simetrik olmayan eğilme, net kesit),
  Ncr,el = λ_cr · N (dikme: dikmelerin kendi Kg'si ile özdeğer; ayrıca λ_cr,sis raporlanır), e_tot = H/200 + e_k.
Çekme lamaları: S = min(brüt fy, net fu/1,25) / T. Bilezik pimi, ankraj kalkması ayrıca.
Yük durumları: §5.4 LC6D, §14.1 LC-F1x/y, §14.4 LC-K1a/K1b/K2/K2b/K2c/K4x/K4y (değerler şartnameden).
Geometri kaçıklıkları GEOM sözlüğünde; Emre'nin CAD değerleri gelene kadar TAHMİN (12-07 fizibilite ile aynı).

Çalıştırma:
  python3 analiz/ddl8_cerceve.py                → analiz/sonuclar/ddl8_cerceve.json (+ ekran tablosu)
"""
import json
import math
import os
import sys
import copy

import numpy as np
import warnings
warnings.filterwarnings('ignore')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dis_dikme_fizibilite import kesit, sigma_egilme, L_kesit, alfa_s, rho_cikinti  # noqa: E402
from cerceve import Model  # noqa: E402

from Pynite import FEModel3D  # noqa: E402

E, G, FY, FU = 210000.0, 80769.0, 350.0, 420.0
TCOR = 0.04
LX, LY = 1200.0, 800.0                      # palet (x uzun kenar, y kısa uç)
RIJIT = dict(A=1e5, Iy=1e9, Iz=1e9, J=1e9)

# ---------------------------------------------------------------- geometri (köşe yerel: palet içi +x, +y)
GEOM = dict(
    a=80.0, t=8.0,           # köşe L a×a×t (S355 / S350GD)
    k=3.0, ky=1.0,           # L iç yüzü: x = −k (bilezik iç duvarı 3), y = −ky (montaj payı 1)  [12-07]
    z_tepe=1810.0,           # dikme üst ucu (K1b konsolu)
    z_ek=900.0,              # orta katlanma eki (TAHMİN)
    oturak=(47.5, 47.5),     # üst palet köşe yükü: 80×80 ped merkezi 40 + yakalama 7,5 (TAHMİN, 12-07)
    z_lama_alt=-30.0,        # X lama alt pimi köşe kavrama dilinde (DL-3: L ucunun ötesindeki dil; z TAHMİN)
    dz_lama_ust=-40.0,       # X lama üst pimi bilezikte, z = H − 40 (TAHMİN)
    lama_kisa=(-14.0, 35.0),  # kısa uç lama pim noktası (x, y): S-levha dışı, kanat ortası (TAHMİN)
    lama_uzun=(35.0, -5.0),   # uzun kenar lama pim noktası: L-levha düzleminde yarıkta (TAHMİN)
    delik_y=31.0,            # bilezik pim deliği Ø10,5 merkezi S-levhada (y; kanat ortası, TAHMİN)
    d0=10.5,
    x_sabit=True, z_xust=1750.0,   # K-58: X üst düğümü dikmede sabit, z 1750 (palet üstü, Kerem KARAR 12-09)
    delta_ek=0.5, Lov_ek=150.0,   # orta ek kırığı (12-07 TAHMİN)
    lama_kisa_kesit=(40.0, 3.0), lama_uzun_kesit=(30.0, 3.0),
)
HK4, Z_K4, HK1, HK1B = 3.7, 60.0, 2.5, 1.0   # §14.4 (K4: μ·W, μ = 0,5 → kütleyle ölçeklenir)
MU_K4 = 0.5


GEOM_CAD = dict(GEOM, cad=True,
    oturak=(37.3 + 7.5, 38.3 + 7.5),   # Emre: ped merkezi (37,3; 38,3) + yakalama 7,5 (TAHMİN)
    z_taban=-144.0, z_kavrama=-27.0,   # zemine basar; kavrama sürgü dili z −31…−23
    z_lama_alt=-100.0, z_xust=1750.0,  # X sabit düğümler (K-58, Emre)
    lama_kisa=(-8.5, 125.0),           # kısa uç düğüm (lama x −10…−7 orta), y 125 (dil dikmeye kaynaklı)
    lama_uzun=(125.0, -6.5),           # uzun kenar düğüm x 125, lama y −8…−5
    kiris_k=(18.0, 58.0), kiris_u=(58.0, 18.0),   # UB-01 / UB-02 ped pimleri
    dz_lama_ust=-40.0,                 # UB kirişleri z H−70…H−10 → ağırlık merkezi ≈ H−40
    z_ek=740.0,                        # orta ek z 680…800
)


def koseler():
    """(ad, X0, Y0, sx, sy): sx, sy palet içine doğru işaret."""
    return [("A0", 0.0, 0.0, 1, 1), ("B0", 0.0, LY, 1, -1), ("A1", LX, 0.0, -1, 1), ("B1", LX, LY, -1, -1)]


def gl(c, p, z):
    _, X0, Y0, sx, sy = c
    return (X0 + sx * p[0], Y0 + sy * p[1], z)


# ---------------------------------------------------------------- kesitler
def dikme_kesit(g):
    a, t = g["a"], g["t"]
    tc = t - TCOR
    rect = L_kesit(a, a, tc, k=g["k"], ky=g["ky"])
    r = rho_cikinti(a - t, tc, E, FY)
    rect_eff = L_kesit(t + r * (a - t), t + r * (a - t), tc, k=g["k"], ky=g["ky"])
    ox = -g["k"] - tc
    rect_net = rect_eff + [(ox, ox + tc, g["delik_y"] - g["d0"] / 2, g["delik_y"] + g["d0"] / 2, -1)]
    gs, ns = kesit(rect), kesit(rect_net)
    Jm = np.array([[gs["Ix"], 0], [0, gs["Iy"]]])
    # ∫xy: Imin/Imax'tan geri kur
    Jxy = math.sqrt(max((gs["Ix"] - gs["Imin"]) * (gs["Iy"] - gs["Imin"]), 0.0))
    Jm[0, 1] = Jm[1, 0] = Jxy if gs["yon_min"][0] * gs["yon_min"][1] < 0 else -Jxy
    u = np.array([1, 1]) / math.sqrt(2)
    v = np.array([-1, 1]) / math.sqrt(2)
    Iu = float(u @ Jm @ u)          # kesit u (simetri ekseni) yönünde ötelenme rijitliği
    Iv = float(v @ Jm @ v)
    Jt = (2 * a - t) * tc ** 3 / 3
    return dict(gross=gs, net=ns, A=gs["A"], A_net=ns["A"], Iu=Iu, Iv=Iv, J=Jt, rho=round(r, 3),
                xc=gs["xc"], yc=gs["yc"], kg_m=(2 * a - t) * t * 7.85e-3)


def L_ayri(b1, b2, t):
    """L60×40×4 (Imin her iki eksende, muhafazakâr)."""
    tc = t - TCOR
    s = kesit([(-tc, 0, 0, b1, 1), (0, b2, b1 - tc, b1, 1)])
    return dict(A=s["A"], Iy=s["Imin"], Iz=s["Imin"], J=(b1 + b2 - t) * tc ** 3 / 3, W=s["Wmin"], Imin=s["Imin"])


def yassi_boru(d, b, t):
    tc = t - TCOR
    A = 2 * (d + b) * tc - 4 * tc * tc
    Imin = (b * d ** 3 - (b - 2 * tc) * (d - 2 * tc) ** 3) / 12
    J = 4 * ((d - tc) * (b - tc)) ** 2 * tc / (2 * (d + b - 2 * tc))
    return dict(A=A, Iy=Imin, Iz=Imin, J=J, W=Imin / (d / 2), Imin=Imin)


def lama(b, t):
    tc = t - TCOR
    A = b * tc
    return dict(A=A, Iy=b * tc ** 3 / 12, Iz=tc * b ** 3 / 12, J=b * tc ** 3 / 3,
                T_kap=min(b * tc * 355.0, (b - 10.5) * tc * 430.0 / 1.25) / 1e3)


# ---------------------------------------------------------------- model tanımı (nötr)
RIJIT_KG_YOK = True   # bkz. numpy_coz
MESNET = {}   # düğüm → (DX, DY, DZ, RX, RY, RZ); model_tanim doldurur


def model_tanim(H, g):
    """Düğüm ve eleman listesi. Eleman: (ad, i, j, kesit_adı, tip, grup, ref_u)."""
    dk = dikme_kesit(g)
    sec = dict(dikme=dict(A=dk["A"], Iy=dk["Iu"], Iz=dk["Iv"], J=dk["J"]),
               rijit=RIJIT, kiris=L_ayri(60, 40, 4) if g.get("kiris_L") else yassi_boru(15, 80, 2), basma=L_ayri(60, 40, 4),
               lk=lama(*g["lama_kisa_kesit"]), lu=lama(*g["lama_uzun_kesit"]))
    N, M = {}, []
    # K-58 (Kerem 12-09): X üst düğümü dikmede SABİT z = z_xust (bilezikten bağımsız); bilezik H'de kayar,
    # ped + kiriş/basma çubuğunu taşır. x_sabit = False → eski düzen (X üst pimi bilezikte, H + dz).
    zl_u = g["z_xust"] if g.get("x_sabit") else H + g["dz_lama_ust"]
    for c in koseler():
        ad = c[0]
        cen = (dk["xc"], dk["yc"])
        zs = sorted(set([0.0, 400.0, g["z_ek"], zl_u, H, g["z_tepe"]] + ([H + g["dz_lama_ust"]] if g.get("x_sabit") else [])
                        + ([g["z_taban"], g["z_kavrama"], g["z_lama_alt"]] if g.get("cad") else [])
                        + ([g["z_xorta"]] if g.get("z_xorta") else [])))
        zs = [z for z in zs if z <= g["z_tepe"]]
        for z in zs:
            N[f"{ad}_z{z:.0f}"] = gl(c, cen, z)
        for z0, z1 in zip(zs[:-1], zs[1:]):
            M.append((f"D{ad}_{z0:.0f}", f"{ad}_z{z0:.0f}", f"{ad}_z{z1:.0f}", "dikme", "dikme", f"dikme_{ad}",
                      (c[3], c[4])))
        # bilezik rijit gövdesi (z = H düğümü merkez)
        hb = f"{ad}_z{H:.0f}"
        N[f"{ad}_otr"] = gl(c, g["oturak"], H)
        M.append((f"R{ad}_otr", hb, f"{ad}_otr", "rijit", "rijit", "rijit", None))
        for tip, p in (("k", g["lama_kisa"]), ("u", g["lama_uzun"])):
            # üst lama pimi: ayrı tanımlıysa (lama_kisa_ust / lama_uzun_ust, CAD-K60) onu kullan
            pu = g.get("lama_kisa_ust" if tip == "k" else "lama_uzun_ust", p)
            N[f"{ad}_l{tip}u"] = gl(c, pu, zl_u)
            M.append((f"R{ad}_l{tip}u", f"{ad}_z{zl_u:.0f}", f"{ad}_l{tip}u", "rijit", "rijit", "rijit", None))
            # kiriş/basma uç noktası bilezikte (H + dz)
            zb = H + g["dz_lama_ust"]
            if g.get("ub_ust") and not g.get("x_sabit"):   # v0.2 (Emre 12-10): UB-01/02 yatay pimli kulak, ayrı nokta
                N[f"{ad}_b{tip}"] = gl(c, g["ub_ust"][tip], H + g["ub_dz"])
                M.append((f"R{ad}_b{tip}", f"{ad}_z{zl_u:.0f}", f"{ad}_b{tip}", "rijit", "rijit", "rijit", None))
            if g.get("x_sabit"):
                N[f"{ad}_b{tip}"] = gl(c, g["kiris_k" if tip == "k" else "kiris_u"] if g.get("cad") else p, zb)
                M.append((f"R{ad}_b{tip}", f"{ad}_z{zb:.0f}", f"{ad}_b{tip}", "rijit", "rijit", "rijit", None))
            N[f"{ad}_l{tip}a"] = gl(c, p, g["z_lama_alt"])      # kavrama dili: ayrı mesnet (DL-3)
            if g.get("z_xorta"):   # iki katlı X: ara düğüm dikmede (öneri)
                N[f"{ad}_l{tip}m"] = gl(c, p, g["z_xorta"])
                M.append((f"R{ad}_l{tip}m", f"{ad}_z{g['z_xorta']:.0f}", f"{ad}_l{tip}m", "rijit", "rijit", "rijit", None))
            if g.get("cad"):   # Emre CAD: alt düğüm dili dikmeye kaynaklı (z −100), rijit
                M.append((f"R{ad}_l{tip}a", f"{ad}_z{g['z_lama_alt']:.0f}", f"{ad}_l{tip}a", "rijit", "rijit", "rijit", None))
            # lama üst noktası bilezikte de rijit: z_lama_üst düğümü dikme üzerinde; bilezik ↔ dikme rijit kabul
    # X lamaları (yalnız çekme, mafsallı); z_xorta varsa iki panel (a/b alt, c/d üst)
    pan = [("a", "m", "ab"), ("m", "u", "cd")] if g.get("z_xorta") else [("a", "u", "ab")]
    for lo, hi, nm in pan:
        for u in ("0", "1"):                 # kısa uç: A_u ↔ B_u
            M.append((f"LK{u}{nm[0]}", f"A{u}_lk{lo}", f"B{u}_lk{hi}", "lk", "lama", "lama_kisa", None))
            M.append((f"LK{u}{nm[1]}", f"B{u}_lk{lo}", f"A{u}_lk{hi}", "lk", "lama", "lama_kisa", None))
        for s_ in ("A", "B"):                # uzun kenar: s0 ↔ s1
            M.append((f"LU{s_}{nm[0]}", f"{s_}0_lu{lo}", f"{s_}1_lu{hi}", "lu", "lama", "lama_uzun", None))
            M.append((f"LU{s_}{nm[1]}", f"{s_}1_lu{lo}", f"{s_}0_lu{hi}", "lu", "lama", "lama_uzun", None))
    # kısa uç üst kirişi ve uzun kenar basma çubuğu: lama üst pim noktalarına (bilezik üzerinde) mafsallı
    for u in ("0", "1"):
        bk = "bk" if (g.get("x_sabit") or g.get("ub_ust")) else "lku"
        M.append((f"KK{u}", f"A{u}_{bk}", f"B{u}_{bk}", "kiris", "kiris", "kiris", None))
    for s in ("A", "B"):
        bu = "bu" if (g.get("x_sabit") or g.get("ub_ust")) else "luu"
        M.append((f"BU{s}", f"{s}0_{bu}", f"{s}1_{bu}", "basma", "basma", "basma", None))
    MESNET.clear()
    cad = g.get("cad")
    for c in koseler():
        ad = c[0]
        if cad:
            # Emre CAD 12-09: dikme zemine basar (z −144, düşey + kalkma kavrama üzerinden), kavrama z −27 yanal + burulma
            MESNET[f"{ad}_z{g['z_taban']:.0f}"] = (False, False, True, False, False, False)
            MESNET[f"{ad}_z{g['z_kavrama']:.0f}"] = (True, True, False, False, False, True)
        else:
            MESNET[f"{ad}_z0"] = (True, True, True, False, False, True)
            for tip in ("k", "u"):
                MESNET[f"{ad}_l{tip}a"] = (True,) * 6
    return N, M, sec, dk


# ---------------------------------------------------------------- yük durumları
def yukler(H, m, g):
    """{LC adı: {düğüm: [Fx,Fy,Fz,Mx,My,Mz]}} (N, N·mm). Köşe oturak düğümlerine ya da dikmeye."""
    W = m * 9.81
    hG = max(500.0, (2940 - 144 - H - 144) / 2)
    kol = 144 + hG                                   # oturak üstü ağırlık merkezi kolu (§13.5)
    K = [c[0] for c in koseler()]
    pay = {}                                         # LC6/F1 eksantrik payı, A0 kritik (§5.4)
    for c in koseler():
        _, X0, Y0, sx, sy = c
        fx = 1 + 2 * 200 / 1200 * (1 if X0 == 0 else -1)
        fy = 1 + 2 * 133 / 800 * (1 if Y0 == 0 else -1)
        pay[c[0]] = 0.25 * fx * fy
    L = {}

    def dus(d, otr, Fz):
        d.setdefault(f"{otr}_otr", np.zeros(6))[2] -= Fz

    def yat(d, otr, Fx=0.0, Fy=0.0, dz=0.0):
        v = d.setdefault(f"{otr}_otr", np.zeros(6))
        v[0] += Fx; v[1] += Fy
        v[3] += -Fy * dz; v[4] += Fx * dz            # z + dz'de etki (M = r × F)

    # LC6D φ = 2, eksantrik + sway (φ ≈ 1/231 her düşey yükün %0,43'ü, x ve y)
    for sg in (1, -1):
        d = {}
        for k in K:
            dus(d, k, 2.0 * W * pay[k])
            yat(d, k, Fx=sg * 2.0 * W * pay[k] / 231, Fy=sg * 2.0 * W * pay[k] / 231)
        L[f"LC6D φ2 eks. sway{'+' if sg > 0 else '−'}"] = d
    # LC-F1 0,25 g (x ve y, ±), form kilitli taşıma; yatay oturaklara eşit, devirme çifti (kol)
    for yon in ("x", "y"):
        for sg in (1, -1):
            d = {}
            Fh = 0.25 * W
            for c in koseler():
                k, X0, Y0 = c[0], c[1], c[2]
                Nv = W * pay[k]
                if yon == "y":
                    Nv += sg * Fh * kol / LY / 2 * (1 if Y0 == 0 else -1) * -1
                    dus(d, k, Nv); yat(d, k, Fy=sg * Fh / 4)
                else:
                    Nv += sg * Fh * kol / LX / 2 * (1 if X0 == 0 else -1) * -1
                    dus(d, k, Nv); yat(d, k, Fx=sg * Fh / 4)
            L[f"LC-F1{yon} 0,25g {'+' if sg > 0 else '−'}"] = d
    # LC-K2b köşeye bırakma: %60 × 1,5 A0'da, komşu iki köşe %20 × 1,5 (TAHMİN), + 0,1 g (A0 payı) ±x/±y
    for yon in ("x", "y"):
        for sg in (1, -1):
            d = {}
            for k, p in (("A0", 0.6), ("B0", 0.2), ("A1", 0.2)):
                dus(d, k, 1.5 * p * W)
            Hs = 0.1 * 0.6 * W * sg
            yat(d, "A0", Fx=Hs if yon == "x" else 0, Fy=Hs if yon == "y" else 0, dz=Z_K4)
            L[f"LC-K2b köşe bırakma 0,1g{yon}{'+' if sg > 0 else '−'}"] = d
    # LC-K2 tek uzun kenar (y = 0): A0, A1 her biri 0,5·1,5·W + 0,1 g y
    for sg in (1, -1):
        d = {}
        for k in ("A0", "A1"):
            dus(d, k, 0.75 * W); yat(d, k, Fy=sg * 0.05 * W)
        L[f"LC-K2 uzun kenar {'+' if sg > 0 else '−'}"] = d
    # LC-K2c tek ünite (x = 0): A0, B0 her biri 0,75·W + W·sin3° x
    for sg in (1, -1):
        d = {}
        for k in ("A0", "B0"):
            dus(d, k, 0.75 * W); yat(d, k, Fx=sg * W * math.sin(math.radians(3)) / 2)
        L[f"LC-K2c tek ünite {'+' if sg > 0 else '−'}"] = d
    # LC-K4 sürtme μ·W tek başlık (A0), z = H + 60, x/y ±; düşey 0,25 W her köşe
    F4 = MU_K4 * W
    for yon in ("x", "y"):
        for sg in (1, -1):
            d = {}
            for k in K:
                dus(d, k, 0.25 * W)
            yat(d, "A0", Fx=sg * F4 if yon == "x" else 0, Fy=sg * F4 if yon == "y" else 0, dz=Z_K4)
            L[f"LC-K4{yon} sürtme {'+' if sg > 0 else '−'}"] = d
    # LC-K1a forklift 2,5 kN, A0 dikmesi z = 400, x/y ±; düşey 0,25 W
    for yon in ("x", "y"):
        for sg in (1, -1):
            d = {}
            for k in K:
                dus(d, k, 0.25 * W)
            v = d.setdefault("A0_z400", np.zeros(6))
            v[0 if yon == "x" else 1] += sg * HK1 * 1e3
            L[f"LC-K1a forklift z400 {yon}{'+' if sg > 0 else '−'}"] = d
    # LC-K1b 1,0 kN dikme ucu (z = 1810), x/y ±; düşey 0,25 W
    for yon in ("x", "y"):
        for sg in (1, -1):
            d = {}
            for k in K:
                dus(d, k, 0.25 * W)
            v = d.setdefault(f"A0_z{g['z_tepe']:.0f}", np.zeros(6))
            v[0 if yon == "x" else 1] += sg * HK1B * 1e3
            L[f"LC-K1b uç itme {yon}{'+' if sg > 0 else '−'}"] = d
    return L


# ---------------------------------------------------------------- PyNite çözümü
def pynite_coz(N, M, sec, yuk, max_it=20):
    """PyNite doğrusal statik. Yalnız-çekme lamalar kendi döngümüzle: basınca düşen lama 1e-4·A ile
    (gevşek lama, Ncr ≈ 60 N) yeniden çözülür (PyNite tension_only tam silme yapıyor → saf düşey yükte
    yatıklık mekanizması, tekil matris)."""
    pasif = set()
    for it_ in range(max_it):
        m = FEModel3D()
        m.add_material("S", E, G, 0.3, 7.85e-6)
        for ad, s in sec.items():
            m.add_section(ad, s["A"], s["Iy"], s["Iz"], s["J"])
            m.add_section(ad + "_off", s["A"] * 1e-4, s["Iy"] * 1e-4, s["Iz"] * 1e-4, s["J"])
        for ad, (x, y, z) in N.items():
            m.add_node(ad, x, y, z)
        for ad, i, j, s, tip, grup, ref in M:
            rot = math.degrees(math.atan2(ref[1], ref[0])) if tip == "dikme" else 0.0
            m.add_member(ad, i, j, "S", s + ("_off" if ad in pasif else ""), rotation=rot)
            if tip in ("lama", "kiris", "basma"):
                m.def_releases(ad, Rxi=True, Ryi=True, Rzi=True, Ryj=True, Rzj=True)
        for ad, dof in MESNET.items():
            m.def_support(ad, *dof)
        for nd, f in yuk.items():
            for k, dname in enumerate(("FX", "FY", "FZ", "MX", "MY", "MZ")):
                if abs(f[k]) > 0:
                    m.add_node_load(nd, dname, float(f[k]), case="L")
        m.add_load_combo("C", {"L": 1.0})
        m.analyze(check_statics=False, check_stability=False, sparse=False)
        yeni = set(pasif) if it_ >= 8 else set()      # 8. iterasyondan sonra pasif küme yalnız büyür (salınım önlemi)
        for ad, i, j, s, tip, grup, ref in M:
            if tip == "lama":
                Nl = -float(np.asarray(m.members[ad].f("C")).ravel()[0])
                if Nl < -1e-6 or (ad in pasif and Nl <= 0):
                    yeni.add(ad)
        if yeni == pasif:
            break
        pasif = yeni
    else:
        raise RuntimeError("lama döngüsü yakınsamadı")
    out = {}
    for ad, i, j, s, tip, grup, ref in M:
        mem = m.members[ad]
        T = np.asarray(mem.T())
        f = np.asarray(mem.f("C")).ravel()
        fg = T.T @ f
        if tip == "dikme":
            ez = T[2, :3]
            u = np.array([ref[0], ref[1], 0]) / math.sqrt(2)
            assert abs(abs(ez @ u) - 1) < 1e-6, "dikme yerel ekseni simetri eksenine hizalı değil"
        out[ad] = dict(N=-f[0] if ad not in pasif else 0.0, fg=fg, pasif=ad in pasif)
    R = {}
    for ad in MESNET:
        if True:
            k = ad.split("_")[0]
            R.setdefault(k, np.zeros(3))
            R[k] += np.array([m.nodes[ad].RxnFX["C"], m.nodes[ad].RxnFY["C"], m.nodes[ad].RxnFZ["C"]])
    return out, R


# ---------------------------------------------------------------- cerceve.py (çapraz kontrol + burkulma)
def numpy_model(N, M, sec):
    md = Model(E=E, Gm=G)
    idx = {ad: md.dugum_ekle(xyz, ad) for ad, xyz in N.items()}
    eidx = {}
    for ad, i, j, s, tip, grup, ref in M:
        sd = dict(sec[s])
        r = None if ref is None else np.array([ref[0], ref[1], 0.0]) / math.sqrt(2)
        n = 4 if tip in ("dikme", "basma", "kiris") else 1
        if tip == "lama":
            sd.update(WLL=1e9)
            a = md.mafsal(idx[i]); b = md.mafsal(idx[j])
            eidx[ad] = [md.eleman_ekle(a, b, sd, None, ad, grup, cekme=True)]
        else:
            n0 = len(md.eleman)
            md.cubuk(idx[i], idx[j], sd, n=n, ad=ad, grup=grup, mafsal_i=tip in ("kiris", "basma"),
                     mafsal_j=tip in ("kiris", "basma"), ref=r)
            eidx[ad] = list(range(n0, len(md.eleman)))
    for ad, dof in MESNET.items():
        md.sabitle(idx[ad], tuple(k for k in range(6) if dof[k]))
    return md, idx, eidx


def numpy_coz(md, idx, eidx, yuk, pasif):
    """PyNite'ın aktif lama kümesiyle tek çözüm (çapraz kontrol) + burkulma. Burkulmada her yüzde en az bir
    diyagonal aktif sayılır: iki diyagonal da gevşekse (kolon kısalması) yatıklık modunda biri gerilir
    (simetrik, hangisi olduğu fark etmez)."""
    yk = {idx[nd]: f for nd, f in yuk.items()}
    for n, e in enumerate(md.eleman):
        e["aktif"] = not (e["cekme"] and e["ad"] in pasif)
    r = md._coz1(yk)
    Nel = r["N"].copy()
    for yuz in [(f"{f}a", f"{f}b") for f in ("LK0", "LK1", "LUA", "LUB")] + [(f"{f}c", f"{f}d") for f in ("LK0", "LK1", "LUA", "LUB")]:
        if all(y in pasif for y in yuz):
            for e in md.eleman:
                if e["ad"] == yuz[0]:
                    e["aktif"] = True
    # 2026-12-10 (Deniz): rijit ofset bağlarının (R*) geometrik rijitliği burkulmaya katılmaz. Rijit gövde kendi
    # eksenel kuvvetiyle "dönmez"; uçtaki kuvvetin yön değişimi bağlı elemanın (KK/BU/lama) kendi Kg'sinde zaten var.
    # Katılırsa v0.2 UB kulak kolları (116 mm) λ_sis'i 5,18 → 2,42 düşürüyordu (çift sayım, sahte mod).
    if RIJIT_KG_YOK:
        for k, e in enumerate(md.eleman):
            if e["ad"].startswith("R"):
                Nel[k] = 0.0
    lam_sis, _ = md.burkulma(Nel, 1)
    grup_lam = {}
    for grp in ("dikme", "basma", "kiris"):
        Ng = np.array([Nel[k] if md.eleman[k]["grup"].startswith(grp) else 0.0 for k in range(len(md.eleman))])
        if (Ng < -1e-3).any():
            lam, _ = md.burkulma(Ng, 1)
            grup_lam[grp] = float(lam[0]) if len(lam) else float("inf")
        else:
            grup_lam[grp] = float("inf")
    Nmem = {ad: [float(Nel[k]) for k in ks] for ad, ks in eidx.items()}
    return dict(lam_sis=float(lam_sis[0]) if len(lam_sis) else float("inf"), lam_grup=grup_lam, N=Nmem)


# ---------------------------------------------------------------- kontroller
def dikme_kontrol(H, g, dk, res, lam_dikme, kose):
    """Bir köşe dikmesi: z ≤ H bölgesi (basınç) + konsol bölgesi. α (13.1.4)."""
    c = [x for x in koseler() if x[0] == kose][0]
    sx, sy = c[3], c[4]
    gs, ns = dk["gross"], dk["net"]
    Lb = max(g["z_xust"], H) if g.get("x_sabit") else H        # tutulu boy: kavrama → X üst düğümü (K-58)
    etot = Lb / 200 + 0.248 * (g["delta_ek"] / g["Lov_ek"]) * Lb
    nmin = gs["n"]
    uyeler = [(ad, v) for ad, v in res.items() if ad.startswith(f"D{kose}_")]
    Ncomp = max(max(-v["N"], 0.0) for ad, v in uyeler)            # N (+ basınç), en büyük
    Ncr = lam_dikme * Ncomp * 1.0 if Ncomp > 1e-6 else float("inf")
    worst = None
    for ad, v in uyeler:
        fg = v["fg"]
        for o in (0, 6):
            Mg = fg[o + 3:o + 6] * (1 if o == 6 else -1)           # kesit iç momenti (j ucu işareti)
            Mt = np.array([-Mg[1], Mg[0]])                         # (∫σx, ∫σy) global
            Mt = np.array([sx * Mt[0], sy * Mt[1]])                # köşe yereline
            z0 = float(ad.split("_")[1])
            Nsec = max(-v["N"], 0.0)
            ek = etot if z0 < Lb else 0.0
            sig = 0.0
            for sg in (1, -1):
                sig = max(sig, sigma_egilme(ns, Mt + sg * Ncomp * ek * nmin if ek else Mt))
            Nuse = Ncomp if z0 < Lb else Nsec
            a = alfa_s(Nuse / 1e3, max(sig, 1e-9) / 1.0 if Nuse > 0 else max(sig, 1e-9), ns["A"],
                       Ncr if z0 < Lb else float("inf"), FY) if Nuse > 1e-6 else FY / max(sig, 1e-9)
            if worst is None or a < worst["alfa"]:
                worst = dict(alfa=a, eleman=ad, uc="i" if o == 0 else "j", N_kN=Nuse / 1e3, sig_b=sig,
                             M_kNm=float(np.hypot(*Mt)) / 1e6)
    Tmax = max(abs(v["fg"][5]) for ad, v in uyeler)                # burulma (dikme ekseni z), N·mm
    tau = Tmax * (g["t"] - TCOR) / dk["J"]
    worst.update(Ncr_kN=Ncr / 1e3, etot=etot, Nmax_kN=Ncomp / 1e3, T_kNm=Tmax / 1e6, tau=tau,
                 S_vM=FY / math.sqrt((worst["N_kN"] * 1e3 / ns["A"] + worst["sig_b"]) ** 2 + 3 * tau ** 2))
    return worst


def capraz_kontrol(sec, res):
    out = {}
    for ad, v in res.items():
        if ad.startswith("LK") or ad.startswith("LU"):
            s = sec["lk" if ad.startswith("LK") else "lu"]
            T = max(v["N"], 0.0) / 1e3
            out[ad] = dict(T_kN=T, S=s["T_kap"] / T if T > 1e-6 else float("inf"))
    return out


def basma_kontrol(sec, res, lam, ad_on, L, e_ek=1.0):
    """Üst basma/kiriş: α (13.1.4), e_tot = L/200 + e_ek (ek kırığı, TAHMİN), Ncr = λ·N."""
    out = []
    for ad, v in res.items():
        if not ad.startswith(ad_on):
            continue
        s = sec["basma" if ad_on == "BU" else "kiris"]
        Nc = max(-v["N"], 0.0)
        if Nc < 1e-6:
            out.append(dict(ad=ad, N_kN=-Nc / 1e3, alfa=float("inf")))
            continue
        Ncr = lam * Nc
        m = Nc * (L / 200 + e_ek) / s["W"]
        out.append(dict(ad=ad, N_kN=Nc / 1e3, alfa=alfa_s(Nc / 1e3, m / (Nc / 1e3 * 1e3) * 1e3 if False else m, s["A"], Ncr, FY)))
    return out


def bilezik_pim(Nseat):
    """2 × Ø10 pim, bilezik duvarları 3 + 3 S-levhayı sarar → çift kesme (TAHMİN, Emre teyidi bekliyor).
    C45 f_up 600 (TAHMİN). f_u modları /1,25 (G2). Ezilme: S-levha t8 (S355 f_u 470→420 alındı), bilezik 2×3 (S355MC f_u 430)."""
    d = 10.0
    Fv = 2 * 0.6 * math.pi * d * d / 4 * 600 / 1.25 / 1e3            # çift kesme, 1 pim
    Fb_L = 2.5 * 1.0 * FU * d * (8 - TCOR) / 1.25 / 1e3
    Fb_b = 2.5 * 1.0 * 430 * d * 2 * (3 - TCOR) / 1.25 / 1e3
    F1 = min(Fv, Fb_L, Fb_b)
    return dict(F_pim_kN=round(F1, 2), N_kN=round(Nseat / 1e3, 2), S=round(2 * F1 / (Nseat / 1e3), 2),
                not_="çift kesme TAHMİN; tek kesme (bilezik tek duvar) ise F_v yarıya iner")


# ---------------------------------------------------------------- koşu
def kos(H, m, g):
    N, M, sec, dk = model_tanim(H, g)
    md, idx, eidx = numpy_model(N, M, sec)
    LCS = yukler(H, m, g)
    rap = []
    for lc, yuk in LCS.items():
        res, R = pynite_coz(N, M, sec, yuk)
        nr = numpy_coz(md, idx, eidx, yuk, {k for k, v in res.items() if v.get("pasif")})
        # çapraz kontrol: A0 alt dikme elemanı N
        a0 = f"DA0_0"
        dN = abs(nr["N"][a0][0] - res[a0]["N"]) / max(abs(res[a0]["N"]), 1.0)
        dik = {k: dikme_kontrol(H, g, dk, res, nr["lam_grup"]["dikme"], k) for k in ("A0", "B0", "A1", "B1")}
        kd = min(dik, key=lambda k: dik[k]["alfa"])
        cap = capraz_kontrol(sec, res)
        kc = min(cap, key=lambda k: cap[k]["S"])
        bu = basma_kontrol(sec, res, nr["lam_grup"]["basma"], "BU", LX)
        kk = basma_kontrol(sec, res, nr["lam_grup"]["kiris"], "KK", LY, e_ek=0.0)
        Nseat = max(-yuk[f"{k}_otr"][2] for k in ("A0", "B0", "A1", "B1") if f"{k}_otr" in yuk)
        kalk = max(max(r[2], 0.0) for r in R.values()) / 1e3
        rap.append(dict(lc=lc, dikme_min=round(dik[kd]["alfa"], 3), dikme_kose=kd, dikme_eleman=dik[kd]["eleman"],
                        dikme_N=round(dik[kd]["Nmax_kN"], 2), dikme_M=round(dik[kd]["M_kNm"], 3),
                        dikme_Ncr=round(dik[kd]["Ncr_kN"], 1),
                        burulma_kNm=round(max(dik[k]["T_kNm"] for k in dik), 3),
                        tau_max=round(max(dik[k]["tau"] for k in dik), 1),
                        S_vM_min=round(min(dik[k]["S_vM"] for k in dik), 2),
                        lama_min=round(cap[kc]["S"], 2), lama=kc, lama_T=round(cap[kc]["T_kN"], 2),
                        basma_min=round(min(x["alfa"] for x in bu), 2), kiris_min=round(min(x["alfa"] for x in kk), 2),
                        lam_sis=round(nr["lam_sis"], 2), lam_dikme=round(nr["lam_grup"]["dikme"], 2),
                        pim_S=bilezik_pim(abs(Nseat))["S"] if abs(Nseat) > 0 else None,
                        kalkma_kN=round(kalk, 2), capraz_kontrol_dN=round(dN, 4)))
    return rap, dk


def ozet(rap):
    def mn(key):
        r = min(rap, key=lambda x: x[key] if x[key] is not None else 1e9)
        return r[key], r["lc"]
    d = {}
    for k in ("dikme_min", "lama_min", "basma_min", "kiris_min", "lam_sis", "pim_S", "S_vM_min"):
        v, lc = mn(k)
        d[k] = (v, lc)
    d["kalkma_max"] = max(r["kalkma_kN"] for r in rap)
    d["capraz_kontrol_max_dN"] = max(r["capraz_kontrol_dN"] for r in rap)
    return d


def main():
    sonuc = dict(tarih="2026-12-09", yontem="PyNite statik + cerceve.py özdeğer; §13.1.4", geom=GEOM, kosular={})
    satirlar = []
    plan = [(t, H, 750, "bilezik") for t in (8.0, 7.0) for H in (1000, 1250, 1500, 1750)]   # K-60 seçilen düzen
    plan += [(t, H, 500, "bilezik") for t in (8.0, 7.0) for H in (1500, 1750)]
    plan += [(8.0, H, 750, "CAD") for H in (1000, 1250, 1500, 1750)]                       # K-58 (iptal), Emre CAD
    plan += [(8.0, H, 750, "K58") for H in (1000, 1250, 1500, 1750)]
    plan += [(8.0, H, 750, "CAD_X2") for H in (1000, 1250, 1500, 1750)]
    for t, H, m, var in plan:
        g = dict(GEOM_CAD if var.startswith("CAD") else GEOM, t=t)
        if var == "CAD_X2":
            g["z_xorta"] = 825.0   # iki katlı X öneri: ara düğüm z 825 (bugünkü çapraz noktası), dikmede
        if var == "bilezik":
            g["x_sabit"] = False
        if var == "K58_z1566":
            g["z_xust"] = 1566.0
        rap, dk = kos(H, m, g)
        oz = ozet(rap)
        key = f"{var}_t{t:g}_H{H}_m{m}"
        sonuc["kosular"][key] = dict(varyant=var, t=t, H=H, m=m, ozet=oz, lcler=rap,
                                     kesit=dict(A=round(dk["A"]), A_net=round(dk["A_net"]), Iu=round(dk["Iu"]),
                                                Iv=round(dk["Iv"]), rho=dk["rho"], kg_m=round(dk["kg_m"], 2)))
        satirlar.append((key, oz))
        print(f"{key}: dikme S_b {oz['dikme_min'][0]:.2f} ({oz['dikme_min'][1]}) | lama S {oz['lama_min'][0]:.2f} "
              f"({oz['lama_min'][1]}) | basma {oz['basma_min'][0]:.2f} | kiriş {oz['kiris_min'][0]:.2f} | "
              f"λsis {oz['lam_sis'][0]:.2f} ({oz['lam_sis'][1]}) | pim {oz['pim_S'][0]} | kalkma {oz['kalkma_max']:.2f} kN "
              f"| vM(τ) {oz['S_vM_min'][0]} ({oz['S_vM_min'][1]}) | PyNite↔numpy ΔN {oz['capraz_kontrol_max_dN']:.1e}")
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar", "ddl8_cerceve.json")
    with open(yol, "w") as f:
        json.dump(sonuc, f, ensure_ascii=False, indent=1, default=lambda o: float(o) if isinstance(o, np.floating) else str(o))
    return sonuc


if __name__ == "__main__":
    main()
