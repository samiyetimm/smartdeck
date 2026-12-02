"""Rev B (arayüzler a1.7) detay kontrolleri — kapalı form / el hesabı, FEA bekliyor (Gmsh/CalculiX yok).
  1. SD-BK-03 manşonlu kulak: L73×73×3 kapalı halka (z 10–190), kulak plakası 37×60×4 S355MC, kulak–manşon a2 çift taraf,
     halka–boru a1,5 çevre. X kulağı (A, +y yüzü, plaka z 20–80) ve bacak kulağı (+x yüzü, plaka z 120–180).
  2. SD-BK-05 kaçık kutu çatal (B alt ucu, X kol-2, e_x = 52): kaçıklık momenti (burulma + eğilme) dikmede, kutu–manşon
     kaynak grubu (U dikiş, a2), kutu kesiti, manşon yüzü.
  3. Dikme pimi Ø16 (P1–P10, P8 servis) → revB_cerceve.py çerçeve koşusundan okunur (yoksa uyarı).
  4. BOM düzeltmesi (Ayşe Y-3): rev B CAD kütleleri (cad/cikti/V2/revB/cakisma_ve_tolerans_revB.json) + BOM boru satırları.
Kuvvetler: analiz/sonuclar/v13_detay_V2_v13_D70.json (v13 tam LC kümesi, olası LC'lerin en büyük uç kuvveti, LC-K4).
Kaynaklar/formüller: EN 1993-1-8 Tablo 3.9 (kulak), 4.5.3.3 (köşe kaynağı basit yöntem, β_w 0,9), Tablo 7.13 biçimi
(boyuna plaka–RHS yüzü) ve akma çizgisi türetmesi (aşağıda), Bredt burulması. Standart metni bu ortamda okunmadı →
formül biçimleri DOĞRULANMADI (Ayşe denetimi). Halka yüzü Tablo 7.13 geçerlilik aralığında (b0/t0 24 ≤ 35, sınıf 1)
ama halka sürekli RHS değil (köşe dikişli, içinde boru var) → sonuç "el hesabı, test 6 / FEA bekliyor".
Kullanım: python3 analiz/revB_detay.py  -> analiz/sonuclar/revB_detay.json (+ ekrana özet)
"""
import os, sys, json
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SON = os.path.join(KOK, "analiz", "sonuclar")

FY_BORU, FU_BORU = 350.0, 420.0        # S350GD+Z275 (boru, manşon L) — parametreler.py ile aynı
FY_SAC, FU_SAC = 355.0, 430.0          # S355MC (kulak, kutu sacı)
GAMMA_FU, BETA_W = 1.25, 0.9
HEDEF = 2.0                            # olası LC, akma
KM = 0.91                              # k_m = 1,3(1 − n), n = 0,3 (v13_detay ile aynı, muhafazakâr)

# geometri (a1.7, cad/parametreler.py DIKME_REV B)
B0_M, T_M = 73.0, 3.0                  # manşon halka dış ölçü, et
B0_D, T_D = 70.0, 2.0                  # dikme dış boru
B0_I = 65.0                            # dikme iç boru
H_K, C_K, T_K = 60.0, 37.0, 4.0        # kulak plakası boy (z), çıkıntı, kalınlık
E_K = 19.0                             # delik ekseni ↔ manşon yüzü
D0, D = 10.5, 10.0
A_KM = 2.0                             # kulak–manşon köşe kaynağı (çift taraf)
A_HB = 1.5                             # halka–boru çevre kaynağı
A_KUTU = 2.0                           # kutu–manşon kaynağı (a ≤ 0,7·3)
E_X = 52.0                             # kol-2 düzlemi x 87 ↔ dikme ekseni x 35
F_WRK = lambda a, fu=FU_BORU: a * fu / (np.sqrt(3) * BETA_W) / GAMMA_FU   # N/mm


def yuz_NRk(b0, t0, h1, t1, fy=FY_BORU, km=KM, uc="iki"):
    """Boyuna plaka (h1 × t1) yüze dik kuvvet: akma çizgisi.
    İki uç serbest yayılım (uzun boru): N = km fy t0² (2h1/b0 + 4√(1−β))/(1−β)   [Tablo 7.13 biçimi]
    Bir uç halka ucuna yakın (yayılım yok, kenar serbest): türetme (rijit bölgeler, c_opt = b/2):
      iki uç: P = 8m(h/b + 2); bir uç serbest: P = 8m((h + a)/b + 1), m = fy t²/4, a = plaka ucu ↔ halka ucu.
      → N = km fy t0² (2(h1 + a)/b0 + 2√(1−β))/(1−β) (a ≥ b0'da iki-uç formülü belirler)."""
    beta = t1 / b0
    if uc == "iki":
        k = 2 * h1 / b0 + 4 * np.sqrt(1 - beta)
    else:
        a = float(uc)
        k = min(2 * (h1 + a) / b0 + 2 * np.sqrt(1 - beta), 2 * h1 / b0 + 4 * np.sqrt(1 - beta))
    return km * fy * t0 ** 2 * k / (1 - beta)


def kulak_bk03(F, th, uc_a=10.0):
    """Çift plaka, plaka başına F/2; dik bileşen Fn = Fp sinθ, paralel (z) Ft = Fp cosθ, kol e = 19."""
    Fp = F / 2
    Fn, Ft = Fp * np.sin(th), Fp * np.cos(th)
    o = {}
    # plaka (Tablo 3.9, S = 2 dahil)
    a = C_K - E_K; c = H_K / 2
    q = 2.0 * Fp / (2 * T_K * FY_SAC)
    o["plaka ezilme 1,5·t·d·fy"] = 1.5 * T_K * D * FY_SAC / Fp
    o["Tablo 3.9 a (≥1)"] = a / (q + 2 * D0 / 3)
    o["Tablo 3.9 c (≥1)"] = c / (q + D0 / 3)
    o["plaka net kesit"] = (H_K - D0) * T_K * FY_SAC / Fp
    # kulak–manşon kaynağı: 2 × 60, a2, dik + kesme + Ft·e momenti (dikiş boyunca doğrusal)
    Lw = 2 * H_K; Ww = 2 * H_K ** 2 / 6
    fw = np.hypot(Ft / Lw, Fn / Lw + Ft * E_K / Ww)
    o["kaynak kulak–manşon a2"] = F_WRK(A_KM) / fw
    # manşon yüzü: çekme (halka tek başına; boru yüzü katkısı yok), plaka ucu halka ucuna 10 mm
    N1 = yuz_NRk(B0_M, T_M, H_K, T_K, uc=uc_a); M1 = 0.5 * N1 * H_K
    o["manşon yüzü (çekme, halka ucu a=10)"] = 1.0 / (Fn / N1 + Ft * E_K / M1)
    N2 = yuz_NRk(B0_M, T_M, H_K, T_K, uc="iki"); M2 = 0.5 * N2 * H_K
    o["manşon yüzü (halka ucu kaynaklı/sürekli, bilgi)"] = 1.0 / (Fn / N2 + Ft * E_K / M2)
    # basınç yönü: halka + boru yüzü birlikte (temas) — bilgi
    Nb = N1 + yuz_NRk(B0_D, T_D, H_K, T_K, uc=uc_a)
    o["yüz (basınç, halka + boru, bilgi)"] = 1.0 / (Fn / Nb + Ft * E_K / (0.5 * Nb * H_K))
    # halka → boru: paralel kuvvet 2·Ft halka uç kaynaklarından (yüklü yüz + 2 yan, tek uç, a1,5)
    o["halka–boru çevre kaynağı a1,5 (tek uç, 3 yüz)"] = F_WRK(A_HB) * 3 * B0_D / (2 * Ft)
    # halka köşe dikişleri: 2·Fn halka yan duvarlarında çekme, dikiş a2 × 180 iki dikiş
    o["halka köşe dikişi a2"] = F_WRK(2.0) * 2 * 180.0 / (2 * Fn)
    return o, {"Fn_plaka_N": Fn, "Ft_plaka_N": Ft, "N_Rk_yuz_a10_N": N1, "N_Rk_yuz_iki_uc_N": N2}


def kutu_bk05(F, th_list):
    """Kaçık kutu çatal. Kol-2 kuvveti birim düzlemi (y–z) içinde, θ düşeyle açı; kaçıklık r = (e_x, 0, 0).
    M = r × F → burulma T = e·Fy, eğilme M_y = e·Fz (Kerem K-2'de bileşenler ters atanmış: 7,6 kN → burulma).
    θ zarfı: burulma için yatık (H1000), eğilme için dik (H1750) açı."""
    o, ek = {}, {}
    Fy = max(F * np.sin(t) for t in th_list); Fz = max(F * np.cos(t) for t in th_list)
    T = E_X * Fy; My = E_X * Fz
    ek.update(Fy_N=Fy, Fz_N=Fz, T_Nmm=T, My_Nmm=My)
    # dikme dış boru □70×2 (B alt ucu) — Bredt + W_el (köşe radyüsü ihmal, ≈ +%3 tutucu değil → not)
    Am = (B0_D - T_D) ** 2
    I = (B0_D ** 4 - (B0_D - 2 * T_D) ** 4) / 12; W = I / (B0_D / 2)
    tau = T / (2 * Am * T_D); sig = My / W
    ek.update(tau_dis_MPa=tau, sig_dis_MPa=sig, W_dis=W)
    o["dikme dış boru yalnız kaçıklık (von Mises, bilgi)"] = FY_BORU / np.hypot(sig, np.sqrt(3) * tau)
    # A tepesi (SD-DK-03 entegre kaçık çatal) iç boru □65×2 — aynı moment (kol-2 üst ucu)
    Am_i = (B0_I - T_D) ** 2
    I_i = (B0_I ** 4 - (B0_I - 2 * T_D) ** 4) / 12; W_i = I_i / (B0_I / 2)
    ek.update(tau_ic_MPa=T / (2 * Am_i * T_D), sig_ic_MPa=My / W_i)
    # halka → boru burulma aktarımı: tek uç çevre kaynağı a1,5 (Bredt, A_m halka–boru arası)
    tau_w = T / (2 * (B0_D + 1.5) ** 2 * A_HB)
    o["halka–boru çevre kaynağı burulma (tek uç)"] = (FU_BORU / (np.sqrt(3) * BETA_W) / GAMMA_FU) / tau_w
    # kutu–manşon kaynak grubu (manşon +x yüzü, düzlem x = 73): U dikiş — y = 17 düşey (z 20–80) + z 20 ve z 80 yatay
    # (y 17–73). Dış plaka yükü F/2 pim noktasında (x 115, y 92, z 50). İç plaka yarısı kendi kaynağıyla (SD-BK-03 benzeri).
    Fp = np.array([0.0, Fy / 2, Fz / 2])
    pts = [(17.0, z) for z in np.linspace(20, 80, 61)] + [(y, 20.0) for y in np.linspace(17, 73, 57)] + \
          [(y, 80.0) for y in np.linspace(17, 73, 57)]
    pts = np.array(pts); dl = np.full(len(pts), 1.0)
    L = dl.sum(); yc, zc = (pts * dl[:, None]).sum(0) / L
    yy, zz = pts[:, 0] - yc, pts[:, 1] - zc
    r = np.array([115.0 - 73.0, 92.0 - yc, 50.0 - zc])
    M = np.cross(r, Fp)                         # (Mx: düzlem içi burulma, My, Mz: düzlem dışı)
    Ip = (dl * (yy ** 2 + zz ** 2)).sum(); Iyy = (dl * zz ** 2).sum(); Izz = (dl * yy ** 2).sum(); Iyz = (dl * yy * zz).sum()
    # düzlem dışı: f_x = a·y + b·z ;  M_y = Σ z f_x, M_z = −Σ y f_x
    A = np.array([[Iyz, Iyy], [Izz, Iyz]]); bvec = np.array([M[1], -M[2]])
    ab = np.linalg.solve(A, bvec)
    fx = ab[0] * yy + ab[1] * zz
    fy_ = Fp[1] / L - M[0] * zz / Ip
    fz_ = Fp[2] / L + M[0] * yy / Ip
    fw = np.sqrt(fx ** 2 + fy_ ** 2 + fz_ ** 2).max()
    ek.update(kaynak_U_L_mm=L, M_kaynak_Nmm=M.tolist(), fw_max_N_mm=fw)
    o["kutu–manşon U kaynağı a2"] = F_WRK(A_KUTU) / fw
    # kutu kesiti (x'e dik kesit, 4 mm duvar, merkez hattı 56 × 64)
    b, h, t = 56.0, 64.0, 4.0
    Ib = 2 * b * t * (h / 2) ** 2 + 2 * t * h ** 3 / 12
    s_k = abs(M[1]) / (Ib / (h / 2 + t / 2)); tau_k = abs(M[0]) / (2 * b * h * t)
    o["kutu kesiti (von Mises)"] = FY_SAC / np.hypot(s_k, np.sqrt(3) * tau_k)
    # manşon +x yüzü: düzlem dışı moment çifti → çekme hattı (kanat y = 17 kenarı), halka ucuna 10 mm (a = 10)
    P_cek = abs(M[1]) / 60.0 + abs(M[2]) / 56.0
    o["manşon +x yüzü (moment çifti çekme, a=10)"] = yuz_NRk(B0_M, T_M, H_K, T_K, uc=10.0) / P_cek
    ek["P_cek_N"] = P_cek
    # dış plaka Tablo 3.9 (çıkıntı sırttan: delik y 92, plaka ucu 110 → a 18, c 30) = SD-BK-03 plakasıyla aynı
    q = 2.0 * (F / 2) / (2 * T_K * FY_SAC)
    o["dış plaka Tablo 3.9 a (≥1)"] = (110.0 - 92.0) / (q + 2 * D0 / 3)
    return o, ek


def pim_cerceve():
    out = {}
    for H in (1000, 1750):
        p = os.path.join(SON, f"revB_cerceve_H{H}_e52.json")
        if os.path.exists(p):
            with open(p) as f:
                out[H] = json.load(f)
    return out


def bom_revB():
    """Ünite kütlesi: dikme grupları rev B CAD (Emre), X + kollar BOM boru satırları (değişmedi), kalanlar TAHMİN."""
    with open(os.path.join(KOK, "cad", "cikti", "V2", "revB", "cakisma_ve_tolerans_revB.json")) as f:
        k = json.load(f)["kutle_kg"]
    satir = {}
    with open(os.path.join(SON, "bom_V2_v13_D70.csv")) as f:
        for s in f.read().splitlines()[1:]:
            p = s.split(";")
            satir[p[0]] = float(p[4])
    boru = sum(v for a, v in satir.items() if a.split()[0] in ("x_capraz", "yatay_kol", "diyag_kol"))
    kalem = {
        "X + kollar boru (BOM, kademe boyları Ls = (Lmax+(n−1)·150)/n)": boru,
        "SD-DA-00 A dikmesi grubu (CAD rev B)": k["SD-DA-00"]["toplam"],
        "SD-DB-00 B dikmesi grubu (CAD rev B)": k["SD-DB-00"]["toplam"],
        "SD-DK-02 iç boru ×2 (CAD, L997)": 2 * k["SD-DK-02"],
        "SD-PM-01 dikme pimi Ø16 ×2 (CAD)": 2 * k["SD-PM-01 (gövde+yaka+baş)"],
        "X/kol pimleri Ø10 ×19 (0,05 kg, TAHMİN)": 19 * 0.05,
        "SD-DK-03 köşe başlığı + A tepesi kaçık çatal (TAHMİN ≈ SD-BK-05 0,64)": 0.64 + 0.30,
        "üst uç kulakları (B tepe X, kollar; TAHMİN)": 0.25,
        "SD-AY-02 pençe ×2 (TAHMİN; t10 × 80 ile ≈ 2 × 0,9)": 1.80,
    }
    return kalem, sum(kalem.values())


if __name__ == "__main__":
    with open(os.path.join(SON, "v13_detay_V2_v13_D70.json")) as f:
        d13 = json.load(f)
    X, Bk = d13["SD-BK-02 x_capraz"], d13["SD-BK-02 diyag_kol"]
    out = {"kaynak_kuvvetler": "v13_detay_V2_v13_D70.json (LC-K4, H1750 kuvvet, H1000 açı)"}
    for ad, dd in (("SD-BK-03 X kulağı (A, +y)", X), ("SD-BK-03 bacak kulağı (A/B, +x)", Bk)):
        o, ek = kulak_bk03(dd["F_N"], np.radians(dd["teta_deg"]))
        out[ad] = {"F_N": dd["F_N"], "LC": dd["LC"], "teta_deg": dd["teta_deg"], **o, **ek}
    # kol-2 açıları: H1000 (38,4°, v13_detay) ve H1750 (23,6°, v13_detay.aci)
    th1750 = np.radians(23.61)   # v13_detay.aci(v, "x_capraz", 1750)
    o, ek = kutu_bk05(X["F_N"], [np.radians(X["teta_deg"]), th1750])
    out["SD-BK-05 kaçık kutu çatal"] = {"F_N": X["F_N"], **o, **ek}
    out["cerceve_revB"] = pim_cerceve()
    kal, top = bom_revB()
    out["BOM_revB"] = {"kalemler": kal, "toplam_kg": top}
    with open(os.path.join(SON, "revB_detay.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, default=float)
    for k_, v_ in out.items():
        if isinstance(v_, dict) and k_ not in ("cerceve_revB",):
            print(f"\n== {k_}")
            for a, b in (v_.get("kalemler", v_)).items():
                print(f"  {a}: {b:.3f}" if isinstance(b, float) else f"  {a}: {b}")
    print("\nBOM toplam", round(top, 2), "kg")
