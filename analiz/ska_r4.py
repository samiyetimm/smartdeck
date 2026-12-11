#!/usr/bin/env python3
"""SK-a İÇ R4 — sürgü diş (K-80/K-83), Al iç dikme pencere köprüsü (K-79), R4 çerçeve (Deniz Arslan, 2026-12-12).

Bölümler
  el      : sürgü eğilme/kesme, bilezik pencere alt kenarı ezilmesi, kısa kılavuz (K-83) kuyruk tepkisi, Al iç dikme pencere
            köprüsü (ezilme + yırtılma) iki yerleşimle: "k79" (sıra A ±y, sıra B ±x yüzleri) / "r3" (iki sütun aynı yüzde,
            2 mm ara şerit — Emre R3 CAD).
  fea     : pencere köprüsü CalculiX (fea_ortak), 2 ağ, iki yerleşim → analiz/sonuclar/fea/ska_kopru_*.json
  cerceve : R4 çerçeve (konsept_senkron.r3_modeli, □75×3/□68×3, X lama 34×3) + PyNite statik çapraz kontrol.

Yük yolu (K-83, Kerem 12-12): iç borunun pencere ÜST kenarı sürgü burnunun üst yüzüne basar (n 8 = iç cidar ortası) →
sürgü, çelik bilezik penceresinin ALT kenarına oturur (bilezik t3, n 0…3, temas merkezi n 1,5) → bilezik → Al dış boru
(bağlantı: Emre). Al dış boru deliği sürgüye değmez. Kılavuz (U, dışarıda) yalnız yön + kuyruk tepkisi (devrilme çifti).
Kirişte statik: F (burun, aşağı) – R1 (bilezik kenarı, yukarı) – R2 (kuyruk, kılavuz üst yüzü, aşağı):
  R2 = F·a / d_t,  R1 = F + R2;  a = 8 − 1,5 = 6,5 (kol),  d_t = kuyruk temasının bilezik kenarına uzaklığı.

Malzeme (TAHMİN / DOĞRULANMADI): C45 +QT f_y 430 / f_u 650 (EN 10083-2, 16 < d ≤ 40; d ≤ 16 için 490/700 — muhafazakâr
alt değer); S355 bilezik/kılavuz f_y 355 / f_u 490 (S355: t ≤ 16 → f_y 355; S350GD+Z 350/420 ise aşağıdaki 1,5·f_y ≈ aynı);
Al EN AW-6082-T6 ekstrüzyon t ≤ 5: f_o 250, f_u 290, HAZ 125/185 (EN 1999-1-1 Tablo 3.2b, BELLEKTEN — Elif doğrulayacak).
Emniyet tanımları 12-11 ile aynı: akma modları S = f_y/σ (γ yok); kopma modları f_u/1,25 (γ_M2) ile; ezilme sınırı
1,5·f_y (EN 1993-1-8 Tablo 3.10 pim ezilmesi biçimi; Al için 1,5·f_o).
"""
import json, math, os, sys

KOK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(KOK, "sonuclar")
G = 9.81
PHI_K, FE = 3.65, None


def f_eks(bx=1150.0, by=760.0, ex=200.0, ey=133.0):
    return 1 + 2 * ex / bx + 2 * ey / by


FE = f_eks()          # 1,70 (12-11 değerleri korunur; R4 BX 1135 / BY 735 ile 1,71 — fark %0,4)
W = 750 * G
F_KOSE = W / 4 * PHI_K * FE                 # 11,42 kN — K3a köşe
F_KAC = W / 4 * PHI_K * (FE + 1.0)          # 18,11 kN — traversli çiftte bir köşe oturmamış (Kerem: kaza S ≥ 1)

YUK = {   # (ad, sürgü başına F, gerekli S)
    "K3a: köşede 2 sürgü": (F_KOSE / 2, 2.0),
    "kaçırma-1: çiftin bir sürgüsü oturmamış (tek sürgü köşe yükü)": (F_KOSE, 2.0),
    "kaçırma-2: bir köşe oturmamış, öbür köşe 2 sürgü": (F_KAC / 2, 1.0),
    "kaçırma-3: bir köşe oturmamış + öbür köşede tek sürgü (çift arıza)": (F_KAC, 1.0),
}
# Not: Kerem K-83 "kaçırma 18,1 kN kaza S ≥ 1". kaçırma-1 (bağımsız yay, tek sürgü oturmamış) olası tolerans durumu
# sayılır → S ≥ 2 (12-11 kuralı); Kerem kaza sayarsa ≥ 1 (tabloda iki eşik de yazılır).

# ---------------------------------------------------------------------------------------------------- sürgü (K-83)
B_S, H_S = 22.0, 13.5      # sürgü genişlik × yükseklik bilezik kenarında (Emre 22×14; pahlı alt yüz → n 1,5'te 13,5)
H_BURUN = 11.0             # iç cidarda burun yüksekliği (pencere 12)
A_KOL = 6.5                # yük (n 8) – bilezik kenarı temas merkezi (n 1,5)
T_BIL = 3.0
FY_C45, FU_C45 = 430.0, 650.0
FY_ST, FU_ST = 355.0, 490.0
FO_AL, FU_AL = 250.0, 290.0


def surgu(d_t=11.5, u_b=10.0, u_L=27.0, u_t=3.0):
    """d_t: kuyruk tepkisi kolu (K-83 kısa kılavuz ≈ 11,5). Kılavuz üst parçası (kuyruk tepkisini alan): genişlik u_b (n),
    açıklık u_L (iki yan plaka arası, basit mesnet, tekil yük ortada → M = R2·L/4; 12-11 R3 U üst plakası 10 × 27 × t3)."""
    rows = []
    for ad, (F, Sreq) in YUK.items():
        R2 = F * A_KOL / d_t
        R1 = F + R2
        M = F * A_KOL
        sig = 6 * M / (B_S * H_S ** 2)
        tau = 1.5 * max(F, R2) / (B_S * H_S)
        tau_b = 1.5 * F / (B_S * H_BURUN)          # burun kesiti (iç cidar ile bilezik arası)
        vm = math.sqrt(sig ** 2 + 3 * (tau * 0) ** 2)   # en dış lifte τ = 0; tarafsız eksende σ = 0 → ayrı kontrol
        S_eg = FY_C45 / sig
        S_ks = FU_C45 / math.sqrt(3) / 1.25 / max(tau, tau_b)
        S_bil = 1.5 * FY_ST / (R1 / (B_S * T_BIL))           # bilezik pencere alt kenarı ezilmesi (R1, F değil!)
        S_al = 1.5 * FO_AL / (F / (B_S * 3.0))                # Al iç cidar pencere üst kenarı (temas 22 × 3)
        S_al_r = 1.5 * FO_AL / (F / ((24 - 2 * 3.0) * 3.0))   # pencere köşe R3 → düz kenar 18 (sürgü köşeleri radyüse biner)
        sig_u = (R2 * u_L / 4) / (u_b * u_t ** 2 / 6)
        S_u = FY_ST / sig_u
        t_u_gerek = math.sqrt(6 * R2 * u_L / 4 / (u_b * FY_ST / Sreq))
        rows.append(dict(durum=ad, F_kN=round(F / 1e3, 2), S_gerekli=Sreq, R1_bilezik_kN=round(R1 / 1e3, 2),
                         R2_kuyruk_kN=round(R2 / 1e3, 2), sigma_egilme=round(sig, 0), S_egilme=round(S_eg, 2),
                         S_kesme=round(S_ks, 2), S_bilezik_ezilme=round(S_bil, 2), S_Al_ezilme_b22=round(S_al, 2),
                         S_Al_ezilme_R3_b18=round(S_al_r, 2), S_kilavuz_ust_t3=round(S_u, 2),
                         t_kilavuz_ust_gerek=round(t_u_gerek, 1)))
    return rows


def kilavuz_bosluk(d_t=11.5, c_bil=0.2, n_ust=(0.0, 3.0)):
    """Kuyruk tepkisi kılavuzda alınmalı, bilezik pencere ÜST kenarında değil: sürgü bilezik kenarında (n 1,5) dönerken
    kılavuz temasına kadar dönme θ = c_g/d_t; bilezik pencere üst kenarında (n 0…3 → kola uzaklık ≤ 1,5) yükselme 1,5·θ.
    Şart 1,5·θ < c_bil → c_g < c_bil·d_t/1,5. Aksi halde R2 kolu 11,5 → ≈ 1,5 olur, R2 ≈ 4,3·F (RED)."""
    return dict(c_g_max=round(c_bil * d_t / 1.5, 2), R2_kol_1v5_F_kat=round(A_KOL / 1.5, 2))


def baglanti():
    """Bilezik → Al dış boru bağlantısına geçen kuvvet (köşe toplamı; kılavuz çifti bilezik içinde öz-dengeli)."""
    return {"K3a köşe (S ≥ 2 → kapasite ≥ 22,8 kN)": round(F_KOSE / 1e3, 2),
            "kaçırma köşe (kaza S ≥ 1 → kapasite ≥ 18,1 kN)": round(F_KAC / 1e3, 2),
            "gerekli tasarım kapasitesi kN": round(max(2 * F_KOSE, F_KAC) / 1e3, 1),
            "seçenek A: bilezik flanşı dış boru üst ucuna oturur (alan 4·72·3 = 864 mm²)":
                round(1.5 * FO_AL * 864 / max(2 * F_KOSE, F_KAC), 1),
            "seçenek B: perçin/cıvata Ø6 Al t3 ezilmesi (k1 2,5, α_b 0,67, /1,25) adet gerek":
                math.ceil(max(2 * F_KOSE, F_KAC) / (2.5 * 0.67 * FU_AL * 6 * 3 / 1.25))}


# ---------------------------------------------------------------------------------------------------- Al pencere köprüsü
P_PEN, H_PEN, B_PEN, T_IC = 40.0, 12.0, 24.0, 3.0


def kopru():
    """İç boru (Al □68×3) pencere köprüsü. Sürgü pencere üst kenarını yukarı iter; köprü (pencere üstü → aynı sütundaki bir
    sonraki pencere altı, e1 = p − h = 28) iki dikey kesme düzlemiyle sökülür:
      k79: iki düzlem tam e1 (öbür sıra komşu yüzlerde)
      r3 : iç düzlemin yanında 2 mm şerit + öbür sıranın penceresi (20 kaydırılmış, 12 yüksek) → etkin 28 − 12 = 16
    V_R = Σl·t·f_u/√3/1,25 (EN 1993-1-8 3.10.2 blok yırtılma biçimi, saf kesme). Köprü eğilmesi ankastre kiriş
    (açıklık 24, yük 22 yayılı) M = F·L/12, W = t·e1²/6 (düzlem içi, köprü yüksekliği e1)."""
    e1 = P_PEN - H_PEN
    out = {}
    for yer, l_ic in (("k79", e1), ("r3", e1 - H_PEN)):
        rows = []
        VR = (e1 + l_ic) * T_IC * FU_AL / math.sqrt(3) / 1.25
        for ad, (F, Sreq) in YUK.items():
            M = F * B_PEN / 12
            sig = M / (T_IC * e1 ** 2 / 6)
            rows.append(dict(durum=ad, F_kN=round(F / 1e3, 2), S_gerekli=Sreq, S_yirtilma=round(VR / F, 2),
                             S_kopru_egilme=round(FO_AL / sig, 2)))
        out[yer] = dict(V_R_kN=round(VR / 1e3, 1), l_kesme=(e1, l_ic), satir=rows)
    # net kesit (aynı z'de 2 karşı yüzde pencere): □68×3 A ≈ 4·(68−3)·3 = 780, net 780 − 2·24·3 = 636 mm²
    out["net_kesit"] = dict(A=780.0, A_net=636.0, S_basinc_K3a_kose=round(FO_AL * 636 / F_KOSE, 1))
    return out


# ---------------------------------------------------------------------------------------------------- R4 sürgü (Emre geometrisi)
def surgu_r4():
    """Emre R4 (12-12): sürgü 22 × 16 C45 QT, bilezik t4 (s 0…4), yük iç cidar ağırlık merkezi s 9,5; bilezik kenarı temas
    merkezi s 2 → a 7,5 (muhafazakâr; iç kenara yığılırsa 5,5). −x kuyruk s −7 → d_t 9 (merkezden). Kılavuz üst et 12,
    açıklık 22,5, boy (s) 12; kuyruk tepkisi sürgü genişliği boyunca yayılı → M = R2·L/8. +x sürgü kuyruk s −28 → d_t 30."""
    rows = []
    for yuz, a, dt, ub in (("−x (uç bandı)", 7.5, 9.0, 12.0), ("+x (palet içi)", 7.5, 30.0, 33.0)):
        for ad, (F, Sreq) in YUK.items():
            R2 = F * a / dt; R1 = F + R2
            sig = 6 * F * a / (22 * 16 ** 2)
            tau = 1.5 * max(F, R2) / (22 * 16); tau_b = 1.5 * F / (22 * 11.3)
            sig_u = (R2 * 22.5 / 8) / (ub * 12 ** 2 / 6)
            rows.append(dict(yuz=yuz, durum=ad, F_kN=round(F / 1e3, 2), S_gerekli=Sreq, R1_kN=round(R1 / 1e3, 2), R2_kN=round(R2 / 1e3, 2),
                             S_egilme=round(FY_C45 / sig, 2), S_kesme=round(FU_C45 / math.sqrt(3) / 1.25 / max(tau, tau_b), 2),
                             S_bilezik_t4=round(1.5 * FY_ST / (R1 / (22 * 4.0)), 2),
                             S_Al_pencere_ezilme=round(1.5 * FO_AL / (F / (22 * 4.0)), 2),
                             S_kilavuz_ust_t12=round(FY_ST / sig_u, 2),
                             surtunme_kN=round(0.15 * (F + R1 + R2) / 1e3, 2)))
    flans = dict(alan_mm2=864, S_K3a_kose=round(1.5 * FO_AL * 864 / F_KOSE, 1), S_kacirma_kose=round(1.5 * FO_AL * 864 / F_KAC, 1))
    return dict(satir=rows, flans_dis_boru_alni=flans)


# ---------------------------------------------------------------------------------------------------- R4 çerçeve
import numpy as np                       # noqa: E402
sys.path.insert(0, KOK)
import konsept_senkron as KS             # noqa: E402
import cerceve as C                      # noqa: E402


def r4_modeli(H, mat, sec, z_kol=40.0, **kw):
    """R4 (Emre 12-12): dikme eksenleri (37,5; 37,5)/(37,5; 762,5), ünite B 180° → (1162,5; 762,5)/(1162,5; 37,5); BX 1125, BY 725.
    Dış □75×3 z 0…948, iç □68×4 z H−968…H−8; travers ▭100×20×2,5 z H−10 (rijit kaynak). X lama 34×3 (yalnız çekme):
    alt (x −12,5 / −6, y 45, z 30) → üst (y 755, z H−15) → dikme ekseninden dx −50 / −43,5, dy ±7,5. Yatay kol ▭100×20×2,5 z H−10,
    uçlar dikme yüzünde dx ±37,5, dy 20,5 (TAHMİN, R3 ile aynı), iki ucu mafsal. Çapraz kol lama 34×3: alt (dx +20, dy 42,5, z z_kol)
    → karşı dikme (dx −20, dy 42,5, z H−30). Ofsetler rijit (Kg'siz)."""
    E = KS.MAT[mat]["E"]
    M = C.Model(E=E, Gm=KS.MAT[mat]["Gm"])
    z_ek = 948.0
    dis, ic = sec["dikme_dis"], sec["dikme_ic"]
    pos = {("A", 1): (37.5, 37.5), ("A", 2): (37.5, 762.5), ("B", 1): (1162.5, 762.5), ("B", 2): (1162.5, 37.5)}
    zs = sorted(set([0.0, z_kol, 30.0, 400.0, H / 2, z_ek, H - 30.0, H - 15.0, H - 10.0, H]))
    dik = {}
    for c, (x, y) in pos.items():
        nd = [M.dugum_ekle([x, y, z]) for z in zs]
        M.sabitle(nd[0], (0, 1, 2)); M.sabitle(nd[0], (5,))
        for a, b, za, zb in zip(nd[:-1], nd[1:], zs[:-1], zs[1:]):
            M.cubuk(a, b, dis if zb <= z_ek + 1e-6 else ic, n=2, ad=f"dikme {c[0]}{c[1]}", grup="dikme")
        dik[c] = dict(zip(zs, nd))

    def ofs(nd, dx=0.0, dy=0.0):
        q = M.dugum_ekle(M.dugum[nd] + np.array([dx, dy, 0.0]))
        M.eleman_ekle(nd, q, KS.RIJIT, ad="ofset", grup="ofset")
        return q
    for u in ("A", "B"):
        s_ = 1.0 if u == "A" else -1.0
        k1, k2 = (u, 1), (u, 2)
        M.cubuk(dik[k1][H - 10.0], dik[k2][H - 10.0], sec["travers"], n=4, ad=f"travers {u}", grup="travers")
        for j, (ka, kb, dxl) in enumerate(((k1, k2, -50.0), (k2, k1, -43.5)), 1):
            pa = ofs(dik[ka][30.0], dx=s_ * dxl, dy=s_ * (7.5 if ka == k1 else -7.5))
            pb = ofs(dik[kb][H - 15.0], dx=s_ * dxl, dy=s_ * (7.5 if kb == k1 else -7.5))
            M.eleman_ekle(M.mafsal(pa), M.mafsal(pb), sec["lama_X"], ad=f"X lama {u}{j}", grup="lama_X", cekme=True)
    KX, KY = kw.get("kol_ofs", (63.5, 15.5))   # Emre R4 düzeltme: yatay kol ucu travers ucuna bitişik (x 101), y 3…103
    for (ka, kb, dy) in ((("A", 1), ("B", 2), KY), (("B", 1), ("A", 2), -KY)):
        xa = pos[ka][0]; xb = pos[kb][0]
        pa = ofs(dik[ka][H - 10.0], dx=KX if xa < 600 else -KX, dy=dy)
        pb = ofs(dik[kb][H - 10.0], dx=KX if xb < 600 else -KX, dy=dy)
        M.cubuk(pa, pb, sec["ust_bag"], n=4, ad=f"yatay kol {ka[0]}", grup="kol_y", mafsal_i=True, mafsal_j=True,
                ref=np.array([0, 0, 1.0]))
    for (ka, kb, dy) in ((("A", 2), ("B", 1), 42.5), (("B", 2), ("A", 1), -42.5)):
        xa = pos[ka][0]; xb = pos[kb][0]
        pa = ofs(dik[ka][z_kol], dx=20.0 if xa < 600 else -20.0, dy=dy)
        pb = ofs(dik[kb][H - 30.0], dx=-20.0 if xb > 600 else 20.0, dy=dy)
        M.eleman_ekle(M.mafsal(pa), M.mafsal(pb), sec["lama"], ad=f"çapraz kol {ka[0]}", grup="lama_kol", cekme=True)
    tepe = {c: v[H] for c, v in dik.items()}
    return M, dik, tepe


def pynite_kontrol(M, Y):
    """cerceve.py modelini (aktif gergi kümesi numpy çözümünden) PyNite'a aktar, aynı yükle çöz, eksenel kuvvet farkı.
    Mafsal düğümleri ana düğüme eşlenir ve eleman ucu dönme serbest (release); dönme yayı (k_m) ihmal."""
    from Pynite import FEModel3D
    ana = {m: a for a, m in M.yay}
    m = FEModel3D(); m.add_material("M", M.E, M.G, 0.3, 1e-9)
    for k, x in enumerate(M.dugum):
        if k not in ana:
            m.add_node(f"N{k}", *map(float, x))
    for d in sorted(M.mesnet):
        pass
    sup = {}
    for k in range(len(M.dugum)):
        dofs = [M.dof[k][i] in M.mesnet for i in range(6)]
        if any(dofs) and k not in ana:
            m.def_support(f"N{k}", *dofs)
    eler = []
    for n, e in enumerate(M.eleman):
        if not e["aktif"]:
            continue
        s = e["s"]; i, j = e["i"], e["j"]
        ri, rj = i in ana, j in ana
        ii, jj = ana.get(i, i), ana.get(j, j)
        sn = f"S{n}"; m.add_section(sn, s["A"], s["Iy"], s["Iz"], s["J"])
        T, L = M._T(e)
        # yerel y ekseni cerceve.py ile hizalı olsun: PyNite rotation açısını referans vektörden hesapla (yassı kesitler için)
        m.add_member(f"E{n}", f"N{ii}", f"N{jj}", "M", sn)
        mem = m.members[f"E{n}"]
        Tp = np.asarray(mem.T())[:3, :3]
        yc, yp = T[1, :3], Tp[1, :3]
        ang = math.degrees(math.atan2(np.dot(np.cross(yp, yc), Tp[0, :3]), np.dot(yp, yc)))
        if abs(ang) > 1e-6:
            m.members[f"E{n}"].rotation = ang
        if ri or rj:
            m.def_releases(f"E{n}", Ryi=ri, Rzi=ri, Ryj=rj, Rzj=rj, Rxi=ri and s["J"] < 1)
        eler.append(n)
    for d, f in Y.items():
        dd = ana.get(d, d)
        for k, nm in enumerate(("FX", "FY", "FZ", "MX", "MY", "MZ")):
            if abs(f[k]) > 0:
                m.add_node_load(f"N{dd}", nm, float(f[k]), case="L")
    m.add_load_combo("C", {"L": 1.0})
    m.analyze(check_statics=False, check_stability=False, sparse=True)
    return {n: -float(np.asarray(m.members[f"E{n}"].f("C")).ravel()[0]) for n in eler}


def r4(m=750, Hs=(1010, 1250, 1500, 1750), t_ic=4.0, Lov1750=166.0, dmax=None, z_kol=40.0, x_lama=(34, 3), etiket=""):
    """Lov(H) = Lov1750 + (1750 − H) (dış üst sabit, iç alt H ile iner). dmax: gerçek boşlukla δ_max (None → §13 genel
    GAP 1 + 0,5 + 0,2·t = 2,1)."""
    eski = (KS.BX, KS.BY, KS.LT_MAX, KS.D_DELIK, KS.GAP)
    KS.BX, KS.BY, KS.D_DELIK = 1125.0, 725.0, 24.0
    KS.LT_MAX = (Lov1750 + 1750.0) / 2
    if dmax is not None:
        KS.GAP = dmax - 0.5 - 0.2 * 3.0
    S = KS.kesit_seti("6082-T6", d=(75, 3))
    S["dikme_ic"] = KS.kutu(68, t_ic, "6082-T6"); S["dikme_ic_net"] = KS.kutu(68, t_ic, "6082-T6", 24.0)
    S["lama"] = KS.lama_kesit(34, 3); S["lama_X"] = KS.lama_kesit(*x_lama)
    S["ust_bag"] = KS.yassi(100, 20, 2.5, "6082-T6"); S["travers"] = KS.yassi(100, 20, 2.5, "6082-T6")
    out = {}
    try:
        for H in Hs:
            res = KS.konsept_kontrol(H, m, "6082-T6", S, model=r4_modeli, z_kol=z_kol)
            ok = [r for r in res if "hata" not in r]
            sb = [r for r in ok if r["lc"].startswith(("K3a", "K2", "K4", "F1"))]
            sy = [r for r in ok if r["lc"].startswith(("K1a", "F3"))]
            wb = min(sb, key=lambda r: r["oran"]); wy = min(sy, key=lambda r: r["oran"])
            lmin = min(r["lam"] for r in ok)
            out[f"H{H}"] = dict(S_b=round(3 * wb["oran"], 2), lc_b=wb["lc"], kritik_b=wb["kritik"],
                                S_y=round(2 * wy["oran"], 2), lc_y=wy["lc"], kritik_y=wy["kritik"], lam_min=lmin,
                                hata=[r["lc"] for r in res if "hata" in r], Lov=2 * KS.LT_MAX - H)
            print(f"R4{etiket} H{H} Lov {2*KS.LT_MAX-H:.0f}: S_b {3*wb['oran']:.2f} [{wb['lc']}: {wb['kritik']}] | S_y {2*wy['oran']:.2f} "
                  f"[{wy['lc']}: {wy['kritik']}] | λ_min {lmin:.2f}")
    finally:
        KS.BX, KS.BY, KS.LT_MAX, KS.D_DELIK, KS.GAP = eski
    return out


def r4_pynite(H=1750, lc="K4y"):
    """Tek LC çapraz kontrol: numpy (cerceve.py) ↔ PyNite eksenel kuvvetleri."""
    eski = (KS.BX, KS.BY)
    KS.BX, KS.BY = 1125.0, 725.0
    S = KS.kesit_seti("6082-T6", d=(75, 3))
    S["dikme_ic"] = KS.kutu(68, 4, "6082-T6"); S["dikme_ic_net"] = KS.kutu(68, 4, "6082-T6", 24.0)
    S["lama"] = KS.lama_kesit(34, 3); S["lama_X"] = KS.lama_kesit(34, 3)
    S["ust_bag"] = KS.yassi(100, 20, 2.5, "6082-T6"); S["travers"] = KS.yassi(100, 20, 2.5, "6082-T6")
    ad, dusey, yatay, _ = [L for L in KS.lc_set(750, H) if L[0].startswith(lc)][0]
    M, dik, tepe = r4_modeli(H, "6082-T6", S)
    Y = {}
    for c, F in dusey.items():
        Y.setdefault(tepe[c], np.zeros(6))[2] -= F
    for c, z, fx, fy_, mx, my in yatay:
        zz = H if z == "H" else (H / 2 if z == "H2" else z)
        v = Y.setdefault(dik[c][zz], np.zeros(6)); v[0] += fx; v[1] += fy_; v[3] += mx; v[4] += my
    r = M.coz(Y)
    Np = pynite_kontrol(M, Y)
    KS.BX, KS.BY = eski
    d = [(abs(Np[n] - r["N"][n]), n) for n in Np if M.eleman[n]["grup"] != "ofset"]
    Nmax = max(abs(r["N"][n]) for n in Np)
    dm, nm = max(d)
    return dict(lc=ad, H=H, max_dN=round(dm, 1), Nmax=round(Nmax, 1), oran=round(dm / Nmax, 4), eleman=M.eleman[nm]["ad"])


# ---------------------------------------------------------------------------------------------------- ana
if __name__ == "__main__":
    ne = sys.argv[1] if len(sys.argv) > 1 else "el"
    p = os.path.join(OUT, "ska_r4.json")
    res = json.load(open(p)) if os.path.exists(p) else {}
    if ne == "el":
        res["yukler_kN"] = dict(K3a_kose=round(F_KOSE / 1e3, 2), kacirma_kose=round(F_KAC / 1e3, 2), FE=round(FE, 3))
        res["surgu_K83"] = surgu()
        res["surgu_K83_dt8"] = surgu(d_t=8.0)
        res["kilavuz_bosluk"] = kilavuz_bosluk()
        res["baglanti"] = baglanti()
        res["kopru_el"] = kopru()
        for r in res["surgu_K83"]:
            print(r)
        print("d_t 8:", [(r["F_kN"], r["S_bilezik_ezilme"], r["S_egilme"]) for r in res["surgu_K83_dt8"]])
        print(res["kilavuz_bosluk"]); print(res["baglanti"])
        for k, v in res["kopru_el"].items():
            print(k, v)
    if ne == "surgu_r4":
        res["surgu_R4"] = surgu_r4()
        for r in res["surgu_R4"]["satir"]:
            print(r)
        print(res["surgu_R4"]["flans_dis_boru_alni"])
    if ne == "cerceve":
        res["cerceve_R4"] = {
            "ic4_Lov166_dmax2.1": r4(),
            "ic4_Lov166_dmax1.8": r4(dmax=1.8, Hs=(1750,), etiket=" δ1,8"),
            "ic4_Lov141_zkol18_dmax2.1": r4(Lov1750=141.0, z_kol=18.0, etiket=" Lov141"),
            "ic3_Lov166_dmax2.1": r4(t_ic=3.0, Hs=(1500, 1750), etiket=" iç t3"),
        }
        res["cerceve_R4_pynite"] = [r4_pynite(1750, "K4y"), r4_pynite(1750, "K3a")]
        print(res["cerceve_R4_pynite"])
    json.dump(res, open(p, "w"), ensure_ascii=False, indent=1, default=float)
