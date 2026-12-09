#!/usr/bin/env python3
"""DD-L8 v0.2 (Emre 12-10) — CAD-K60 çerçeve yeniden koşusu + UB yatay pimli kulak + lama ucu + ankraj/devrilme
(Deniz Arslan, 2026-12-10).

v0.2 geometrisi (Emre BİLGİ 12-10, köşe A montaj koordinatı, topuk (−11, −10), L ağırlık merkezi topuktan 22,95):
  X alt düğüm: kısa (−8,5; 84; −25), uzun (82; −7,5; −25)  → e_kısa 71,05, e_uzun 70,05 mm
  X üst düğüm: kısa (−8,5; 84; H−45) bilezik dili, uzun (82; −4; H−45) ped kulağı
  UB-01 kulak pimi (−7; 130; H−29,5) eksen x; UB-02 (128; −6; H−29,5) eksen y — tek kesme, Ø10, plaka t4
  Ped merkezi (37,25; 38,25) + yakalama 7,5 (TAHMİN). Kavrama SD-DD-06 yok (K-65): mesnet modeli GEOM_CAD ile aynı
  (zemin z −144 düşey, z −27 yanal + burulma) → kalkma = gereken ankraj (ayrı tablo).
K-64: 4 kademe H1000 / 1250 / 1500 / 1750. t8, 750 kg, 36 LC/kademe. Ölçüt: S_b ≥ 3,0 (dikme, α §13.1.4), statik ≥ 2,0.
Çalıştırma: python3 analiz/ddl8_v02.py → analiz/sonuclar/ddl8_v02.json (+ ekrana tablo)
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ddl8_cerceve as d

FY, FU, FUB = 350.0, 420.0, 600.0     # S355 (çerçeveyle aynı muhafazakâr f_u 420); pim C45 f_ub 600 (TAHMİN, SD-PM-11)
G2 = 1.25
GEOM_V02 = dict(d.GEOM_CAD, t=8.0, x_sabit=False, dz_lama_ust=-45.0, z_lama_alt=-25.0,
                oturak=(37.25 + 7.5, 38.25 + 7.5),
                lama_kisa=(-8.5, 84.0), lama_uzun=(82.0, -7.5),
                lama_kisa_ust=(-8.5, 84.0), lama_uzun_ust=(82.0, -4.0),
                ub_ust=dict(k=(-7.0, 130.0), u=(128.0, -6.0)), ub_dz=-29.5,
                kiris_L=True)          # v0.2: UB-01 de L60×40×4 (eski model yassı boru 15×80×2 idi)
M_SET = 2 * 52.88      # kg, iki ünite (Emre v0.2 modeli)


def kulak(N, ad):
    """UB yatay pimli kulak (tek kesme), N (N) mutlak eksenel kuvvet. Emre v0.2: plaka t4 S355, yükseklik 38,
    e1 = 14 (pim → bindirme ucu), e2 = 18,5 / 19,5, karşı parça t4 (pim → uç 14), delik Ø10,5, kaynak a3 × 114 (3 kenar).
    Kaçıklık: UB ağırlık merkezi ↔ pim kesme düzlemi 9,5 mm (+ plaka ortası 2) = 11,5 mm (Emre)."""
    d0, dp, t, h = 10.5, 10.0, 4.0 - d.TCOR, 38.0
    e1, e2 = 14.0, 18.5
    r = {}
    Fv = 0.6 * FUB * math.pi * dp ** 2 / 4 / G2                     # tek kesme (EN 1993-1-8 T3.4)
    ab = min(e1 / (3 * d0), FUB / FU, 1.0); k1 = min(2.8 * e2 / d0 - 1.7, 2.5)
    Fb = k1 * ab * FU * dp * t / G2                                   # ezilme, plaka t4 (ve karşı parça t4 aynı)
    a = e1 - d0 / 2
    Fpin = (a - 2 * d0 / 3) * 2 * t * FY                              # T3.9 pimli bağlantı geometrisi (a ≥ F/(2tf_y) + 2d0/3), çekme
    Fnet = (h - d0) * t * FU / G2                                     # net kesit (çekme)
    # kaçıklık momenti: (i) eklem rijit sayılırsa plaka (38 × t) zayıf eksen eğilmesi, M = N·11,5
    W_pl = h * t ** 2 / 6; A_pl = h * t
    sig_rijit = N / A_pl + N * 11.5 / W_pl
    # (ii) eklem mafsal sayılırsa moment UB profiline geçer: L60×40×4, M = N·9,5, W (40 kanat yönü)
    s = d.L_ayri(60, 40, 4)
    sig_mafsal = N / s["A"] + N * 9.5 / s["W"]
    # pim eğilmesi (tek kesme, kol = (t1 + t2)/2 + boşluk 0,5): M = N·4,5; W_pim = π d³/32
    sig_pim = N * (t + 0.5) / (math.pi * dp ** 3 / 32)
    Fw = FU / (math.sqrt(3) * 0.9 * G2) * 3.0 * 114.0                # kaynak a3 × 114 (T4.1 basit yöntem, β_w 0,9)
    r.update(N_kN=round(N / 1e3, 2), S_kesme=round(Fv / N, 2), S_ezilme=round(Fb / N, 2), S_T39_uc=round(Fpin / N, 2),
             S_net=round(Fnet / N, 2), S_plaka_egilme_rijit=round(FY / sig_rijit, 2),
             S_profil_egilme_mafsal=round(FY / sig_mafsal, 2), S_pim_egilme=round(1.5 * FUB / 1.25 / sig_pim, 2),
             S_kaynak=round(Fw / N, 2))
    # öneri: plaka t8 (rijit sınır)
    t8 = 8.0 - d.TCOR
    sig8 = N / (h * t8) + N * 13.5 / (h * t8 ** 2 / 6)
    Fpin8 = (e1 + 6 - d0 / 2 - 2 * d0 / 3) * 2 * t * FY               # bindirme +6 mm (e1 20)
    r.update(S_plaka_t8_rijit=round(FY / sig8, 2), S_T39_e1_20=round(Fpin8 / N, 2))
    return r


def lama_ucu(T, b, ad, t=3.0, e1=20.0, e2=13.8):
    """Lama ucu pim deliği (Ø10 tek kesme, delik Ø10,5), lama t3, yan kenar e2 = 13,8 (Emre, H1750), uç e1 ≥ 20.
    Seçenekler: t (uçta kaynaklı takviye pulu ile yerel kalınlık), e1, e2."""
    d0, dp, t = 10.5, 10.0, t - d.TCOR
    ab = min(e1 / (3 * d0), FUB / FU, 1.0); k1 = min(2.8 * e2 / d0 - 1.7, 2.5)
    Fb = k1 * ab * FU * dp * t / G2
    Fv = 0.6 * FUB * math.pi * dp ** 2 / 4 / G2
    Fpin = (e1 - d0 / 2 - 2 * d0 / 3) * 2 * t * FY
    Fnet = (b - d0) * t * FU / G2
    # T3.9 yan: c ≥ F/(2tf_y) + d0/3 → yan kenar c = e2 − d0/2
    c = e2 - d0 / 2
    Fside = (c - d0 / 3) * 2 * t * FY
    return dict(T_kN=round(T / 1e3, 2), S_ezilme=round(Fb / T, 2), S_kesme=round(Fv / T, 2), S_T39_uc=round(Fpin / T, 2),
                S_T39_yan=round(Fside / T, 2), S_net=round(Fnet / T, 2), k1=round(k1, 2), ab=round(ab, 2))


def devrilme():
    """Ankrajsız rijit cisim devrilmesi (global), LC-K4 ve LC-K1b. Yük: tek köşe başlığı z = H + 60 (zeminden H + 204).
    Karşı koyan: üst palet W (merkezde) + set ağırlığı (+ alt palet + alt yük, yalnız set alt palete bağlıysa)."""
    g = 9.81
    out = []
    for H in (1000, 1250, 1500, 1750):
        h = (H + 60 + 144) / 1e3
        for m_ust in (750.0, 0.0):
            W = m_ust * g / 1e3; Ws = M_SET * g / 1e3
            for ad, F in (("K4 (μW)", 0.5 * W), ("K1b (1,0 kN tepe)", 1.0)):
                if F <= 0:
                    continue
                hh = h if ad.startswith("K4") else (1810 + 144) / 1e3
                for yon, b in (("y (kısa uç 800)", 0.8), ("x (uzun 1200)", 1.2)):
                    Mo = F * hh
                    for m_alt in (0.0, 325.0):     # alt palet 25 kg + alt yük 300 kg (kapasite analizi ort., TAHMİN)
                        Mr = (W + Ws + m_alt * g / 1e3) * b / 2
                        T_kenar = max(Mo - Mr, 0.0) / b            # S = 1 için kenardaki iki köşenin toplam ankrajı
                        out.append(dict(H=H, m_ust=m_ust, lc=ad, yon=yon, m_alt=m_alt, M_dev=round(Mo, 2), M_stab=round(Mr, 2),
                                        S_dev=round(Mr / Mo, 2), ankraj_S1_kenar_kN=round(T_kenar, 2),
                                        ankraj_kapasite_kose_kN=round(2 * T_kenar / 2, 2)))
    return out


def main():
    sonuc = dict(tarih="2026-12-10", geom={k: v for k, v in GEOM_V02.items()}, kademe={})
    kul = {}
    lama_T = {"lk": 0.0, "lu": 0.0}
    for H in (1000, 1250, 1500, 1750):
        rap, dk = d.kos(H, 750, GEOM_V02)
        oz = d.ozet(rap)
        r = min(rap, key=lambda x: x["dikme_min"])
        # UB eksenel kuvvetleri ve lama çekmeleri (tüm LC)
        N, M, sec, _ = d.model_tanim(H, GEOM_V02)
        L = d.yukler(H, 750, GEOM_V02)
        NKK = NBU = 0.0; kalk = {}
        for lc, yuk in L.items():
            res, R = d.pynite_coz(N, M, sec, yuk)
            for ad, v in res.items():
                if ad.startswith("KK"):
                    NKK = max(NKK, abs(v["N"]))
                if ad.startswith("BU"):
                    NBU = max(NBU, abs(v["N"]))
                if ad.startswith("LK"):
                    lama_T["lk"] = max(lama_T["lk"], v["N"])
                if ad.startswith("LU"):
                    lama_T["lu"] = max(lama_T["lu"], v["N"])
            for k, rr in R.items():
                kalk[k] = max(kalk.get(k, 0.0), rr[2] / 1e3)
        kul[H] = (NKK, NBU)
        sonuc["kademe"][H] = dict(S_b=oz["dikme_min"], belirleyici=dict(eleman=r["dikme_eleman"], N_kN=r["dikme_N"], M_kNm=r["dikme_M"]),
                                  S_vM=oz["S_vM_min"], lama=oz["lama_min"], basma=oz["basma_min"], kiris=oz["kiris_min"],
                                  lam_sis=oz["lam_sis"], pim_bilezik=oz["pim_S"], kalkma_max_kN=oz["kalkma_max"],
                                  kalkma_kose_kN={k: round(v, 2) for k, v in kalk.items()},
                                  N_KK_kN=round(NKK / 1e3, 2), N_BU_kN=round(NBU / 1e3, 2), dN=oz["capraz_kontrol_max_dN"],
                                  tau_max=max(x["tau_max"] for x in rap))
        print(f"H{H}: S_b {oz['dikme_min'][0]:.2f} ({oz['dikme_min'][1]}, {r['dikme_eleman']}, N {r['dikme_N']} M {r['dikme_M']}) | "
              f"S_vM {oz['S_vM_min'][0]} ({oz['S_vM_min'][1]}) | lama {oz['lama_min'][0]:.2f} | basma {oz['basma_min'][0]} kiriş {oz['kiris_min'][0]} | "
              f"λ {oz['lam_sis'][0]:.1f} | pim {oz['pim_S'][0]} | kalkma {oz['kalkma_max']:.2f} | N_KK {NKK/1e3:.2f} N_BU {NBU/1e3:.2f} | ΔN {oz['capraz_kontrol_max_dN']:.1e}",
              flush=True)
    NKK = max(v[0] for v in kul.values()); NBU = max(v[1] for v in kul.values())
    sonuc["kulak"] = {"UB-01": kulak(NKK, "UB-01"), "UB-02": kulak(NBU, "UB-02")}
    sonuc["lama_ucu"] = {"kısa 40×3": lama_ucu(lama_T["lk"], 40.0, "lk"), "uzun 30×3": lama_ucu(lama_T["lu"], 30.0, "lu")}
    for ad_, (t_, e1_, e2_) in {"t4 e1 20 e2 13,8": (4, 20, 13.8), "t3 e1 32 e2 18": (3, 32, 18),
                                 "uç pulu t6 (3+3) e1 20 e2 13,8": (6, 20, 13.8), "uç pulu t6 e1 25 e2 16": (6, 25, 16)}.items():
        sonuc["lama_ucu"]["kısa 40 — " + ad_] = lama_ucu(lama_T["lk"], 40.0, "lk", t_, e1_, e2_)
    sonuc["devrilme"] = devrilme()
    for k, v in sonuc["kulak"].items():
        print(k, v)
    for k, v in sonuc["lama_ucu"].items():
        print(k, v)
    for r in sonuc["devrilme"]:
        if r["H"] in (1000, 1750):
            print(r)
    json.dump(sonuc, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar", "ddl8_v02.json"), "w"),
              ensure_ascii=False, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))


if __name__ == "__main__":
    main()
