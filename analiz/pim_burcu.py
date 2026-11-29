"""V4 dikme kademe pimi: pim yatağı burcu (dış boruya kalın bilezik) ile Ø14 -> Ø10/Ø12 denemesi.

Kuvvet: V4 çerçeve modeli (H = 1750 ve 1000, LC2s hariç tasarım LC'leri) -> dikme grubunda en büyük
basınç ve en büyük çekme (ayak kalkması) eksenel kuvveti. Paylaşılan CSV'ler okunmaz.
Kontroller (varyant_analiz.pim_kontrol ile aynı formül, SF ≥ 2):
  kesme  = 2·(π d²/4)·fy_pim/√3
  ezilme = 2·1,5·fy·d·t  -> AYRI AYRI: dış boru (t_dış + burç), iç boru (t_iç)
  EN 1993-1-8 Tablo 3.9 A tipi geometri (düzgün perforasyonda "kenar" komşu deliktir):
     a = p − d0 ≥ SF·(F/2)/(2·t·fy) + 2·d0/3, F/2: iç borunun bir cidarına düşen kuvvet.
     Çekme (ayak kalkması) için zorunlu; basınç için de muhafazakâr sütun olarak verilir.
Önemli: pim dış boruda tek delik setinden geçer (burç oraya kaynaklanır), iç boru ise boydan boya
perforedir; burç iç borunun ezilmesini ARTIRMAZ. İç boru kalınlaşırsa kademe boşluğu 5 − 2t... değil:
dış 45×2,0 iç açıklığı 41 mm, iç boru dış ölçüsü 40 mm değişmez (t içe doğru artar) -> sığar.
Kütle: dikme kademeleri gerçek delik çapıyla (Ø d+0,5, 4 yüz, adım 25), pim ρ·πd²/4·(b+25)+0,015,
burç 2 adet 45×40×t_b plaka / dikme (TAHMİN). Akma SF tahmini: net kesit oranıyla ölçekleme (üst sınır).
Kullanım: python3 analiz/pim_burcu.py -> analiz/sonuclar/pim_burcu_V4.csv
"""
import os, sys, csv
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from cerceve import kare_boru
from yukler import yuk_listesi

SONUC = os.path.join(KOK, "analiz", "sonuclar")
V = P.VARYANTLAR["V4"]
TB = 3.0   # burç (bilezik/takviye plakası) kalınlığı, mm (TAHMİN)


def dikme_kuvvetleri():
    Nc, Nt = 0.0, 0.0
    for H in (1750.0, 1000.0):
        m, lab = GEO.cerceve_modeli(V, H)
        c = GEO.ic_mesafe(V)
        gr = np.array([e["grup"] for e in m.eleman])
        for ad, F in yuk_listesi(lab, c):
            if ad.startswith("LC2s"):
                continue
            r = m.coz(F)
            N = r["N"][gr == "dikme"]
            Nc = max(Nc, -N.min()); Nt = max(Nt, N.max())
    return Nc, Nt


def pim_kg(d, b=45.0):
    return P.RHO * np.pi * d * d / 4 * (b + 25) + 0.015


def kademe_kg(b, t, d0, L):
    s = kare_boru(b, t)
    delik = 4 * (L / P.PERF_ADIM) * np.pi * d0 * d0 / 4 * t
    return (L * s["A"] - delik) * P.RHO


def degerlendir(d, t_dis, t_ic, burc, Nc, Nt, L):
    d0 = d + 0.5
    F = max(Nc, Nt)
    kesme = 2 * np.pi * d * d / 4 * P.FY_PIM / np.sqrt(3)
    t_dis_ef = t_dis + (TB if burc else 0.0)
    ez_dis = 2 * 1.5 * P.FY_BORU * d * t_dis_ef
    ez_ic = 2 * 1.5 * P.FY_BORU * d * t_ic
    a = P.PERF_ADIM - d0
    # çift cidar: her cidara F/2; proje emniyeti için kuvvet SF_STATIK ile çarpılır (γM0 = 1)
    a_cekme = P.SF_STATIK * Nt / 2 / (2 * t_ic * P.FY_BORU) + 2 * d0 / 3
    a_maks = P.SF_STATIK * F / 2 / (2 * t_ic * P.FY_BORU) + 2 * d0 / 3   # basınçta da (muhafazakâr, TAHMİN)
    # kütle (dikme başına): dış + iç kademe, pim, burç
    kg = kademe_kg(45, t_dis, d0, L) + kademe_kg(40, t_ic, d0, L) + pim_kg(d) \
        + (2 * 45 * 40 * TB * P.RHO if burc else 0.0)
    # net kesit oranı (iç kademe belirleyici; SF_akma ∝ 1/σ, σ ~ N/A_net + M/W_net)
    s0 = kare_boru(40, 2.0, 14.5); s1 = kare_boru(40, t_ic, d0)
    o0 = kare_boru(45, 2.0, 14.5); o1 = kare_boru(45, t_dis, d0)
    oran = min(s1["A_net"] / s0["A_net"], s1["W_net"] / s0["W_net"], o1["A_net"] / o0["A_net"], o1["W_net"] / o0["W_net"])
    return {"pim_d": d, "t_dis": t_dis, "t_ic": t_ic, "burc": "evet" if burc else "hayır",
            "SF_kesme": round(float(kesme / F), 2), "SF_ezilme_dis": round(float(ez_dis / F), 2),
            "SF_ezilme_ic": round(float(ez_ic / F), 2), "SF_pim_min": round(float(min(kesme, ez_dis, ez_ic) / F), 2),
            "ligament_a_mm": round(a, 1), "a_gerek_cekme_SF2_mm": round(a_cekme, 1),
            "a_gerek_maks_SF2_mm": round(a_maks, 1), "ligament_cekme_ok": bool(a >= a_cekme),
            "ligament_maks_ok": bool(a >= a_maks),
            "dikme_kg_adet": round(float(kg), 3),
            "SF_akma_dikme_tahmin": round(float(2.137 * oran), 2),
            "uygun": bool(min(kesme, ez_dis, ez_ic) / F >= P.SF_STATIK and a >= a_cekme)}


if __name__ == "__main__":
    Nc, Nt = dikme_kuvvetleri()
    L = GEO.teleskop_bilgi(V)["dikme"]["Ls"]
    print(f"V4 dikme: en büyük basınç {Nc/1000:.2f} kN, en büyük çekme {Nt/1000:.2f} kN; kademe boyu {L:.0f} mm")
    sat = []
    for d in (14, 12, 10):
        for burc in (False, True):
            for t_ic in (2.0, 2.5):
                sat.append(degerlendir(d, 2.0, t_ic, burc, Nc, Nt, L))
    taban = sat[0]["dikme_kg_adet"]   # mevcut V4: Ø14, t 2,0/2,0, burçsuz
    for s in sat:
        s["unite_kg_farki"] = round(2 * (s["dikme_kg_adet"] - taban), 2)   # 2 dikme / ünite
    with open(os.path.join(SONUC, "pim_burcu_V4.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sat[0].keys()), delimiter=";")
        w.writeheader(); w.writerows(sat)
    for s in sat:
        print({k: s[k] for k in ("pim_d", "t_ic", "burc", "SF_pim_min", "ligament_a_mm", "a_gerek_cekme_SF2_mm",
                                 "a_gerek_maks_SF2_mm", "SF_akma_dikme_tahmin", "unite_kg_farki", "uygun")})
    # mevcut varyantlar (V2, V3, V4 hepsi dikme Ø14, t = 2,0, adım 25) için çekme ligament kontrolü
    s0 = sat[0]
    print(f"Mevcut Ø14 / t 2,0 / adım 25: a = {s0['ligament_a_mm']} mm < gereken {s0['a_gerek_cekme_SF2_mm']} mm "
          f"(çekme, SF 2) -> {'SAĞLIYOR' if s0['ligament_cekme_ok'] else 'SAĞLAMIYOR'}")
    for p in (25, 50, 125):
        a = p - 14.5
        print(f"  Ø14 delik adımı {p} mm: a = {a:.1f} mm -> {'OK' if a >= s0['a_gerek_cekme_SF2_mm'] else 'yetersiz'} "
              f"(maks/basınç dahil gereken {s0['a_gerek_maks_SF2_mm']} mm: {'OK' if a >= s0['a_gerek_maks_SF2_mm'] else 'yetersiz'})")
    # model kütlesindeki delik farkı (geometri.perf_orani nominal Ø10,5 kullanır)
    gercek = kademe_kg(45, 2.0, 14.5, L) + kademe_kg(40, 2.0, 14.5, L)
    nominal = kademe_kg(45, 2.0, 10.5, L) + kademe_kg(40, 2.0, 10.5, L)
    print(f"Not: Ø14 pimde gerçek delik Ø14,5; kütle modeli Ø10,5 alıyor -> dikme başına {nominal - gercek:.3f} kg, "
          f"ünite başına {2*(nominal - gercek):.2f} kg fazla sayılıyor (muhafazakâr).")
    # Delik adımı / yüz sayısı alternatifi (Ø14 korunur): dikme başına kütle, model nominaline göre fark
    def kademe_kg2(b, t, d0, L, p, yuz):
        s = kare_boru(b, t)
        return (L * s["A"] - yuz * (L / p) * np.pi * d0 * d0 / 4 * t) * P.RHO
    print("Ø14 korunup dikme delik düzeni değişirse (dikme başına kg; ünite farkı modeldeki nominale göre):")
    for p, yuz in ((25, 4), (50, 4), (50, 2), (125, 2)):
        kg = kademe_kg2(45, 2.0, 14.5, L, p, yuz) + kademe_kg2(40, 2.0, 14.5, L, p, yuz)
        print(f"  adım {p} mm, {yuz} yüz: {kg:.3f} kg/dikme, ünite farkı (modele göre) {2*(kg - nominal):+.2f} kg, "
              f"ligament a = {p - 14.5:.1f} mm")
