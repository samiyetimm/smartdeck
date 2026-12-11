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
    json.dump(res, open(p, "w"), ensure_ascii=False, indent=1)
