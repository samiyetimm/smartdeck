"""Devrilme ve kayma (rijit cisim) + ayak/pençe kuvvetleri tablosu.

A) Tüm istif zeminde (alt palet + SmartDeck 2 ünite + üst palet 750 kg):
   devrilmeme koşulu (EN 12195-1 mantığı, c_z = 1):  c_h · h_G ≤ (b/2 − e)
   oran = (b/2 − e) / (c_h · h_G)  -> ≥ 1 ise kendi başına devrilmez (bağlama yok kabulü).
   b: yanal 800 mm (y), boyuna 1200 mm (x). e: üst yük eksantrikliği nedeniyle toplam AG kayması.
   h_G: toplam ağırlık merkezi yüksekliği (zeminden).
B) SmartDeck + üst palet, alt palet üstünde, ayak ankrajı (AK1) YOK:
   taban = ayak eksenleri (800 − 2c ve 1200 − 2c), h_G alt palet tahtasından.
   Devrilme oranı aynı formül; kayma: c_h ≤ μ ise kaymaz (μ = P.MU_SURTUNME, TAHMİN).
   Rijit cisim ayak kalkma kuvveti, çerçeve modelinin Rz_min değeriyle karşılaştırılır (sağlama).
   Fv_bastirma: istifi üstten bastırmalı (top-over) bağlamayla devrilmeye karşı tutmak için gereken toplam
   düşey kuvvet (AG ekseninde etkidiği kabulüyle): Fv = W·(c·h_G/(b/2 − e) − 1). Bu kuvvet üst paletten
   SmartDeck'e iner ve mevcut LC listesinde yoktur.
C) Ayak/pençe kuvvetleri (V2, V3, V4): çerçeve modeli bu scriptte her H için yeniden çözülür
   (LC2s hariç tasarım LC'leri; paylaşılan <V>_H<H>.csv dosyaları okunmaz).

Kabuller (TAHMİN): alt palet 25 kg (AG 72 mm); alt palet yükü 0 kg (en kötü) ve 500 kg (AG alt palet
tahtası + H/2) senaryoları; SmartDeck AG = alt palet tahtası + H/2; üst yük 750 kg (palet dahil),
AG = üst palet tahtası + 500 mm = 144 + H + 144 + 500 (zeminden); eksantriklik e_x = 200, e_y = 133.
Kullanım: python3 analiz/devrilme.py -> analiz/sonuclar/devrilme.csv, devrilme_ayak_kuvvetleri.csv
"""
import os, sys, csv, json
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from duyarlilik import coz

SONUC = os.path.join(KOK, "analiz", "sonuclar")
VARYANTLAR = ("V2", "V3", "V4")
M_ALT_PALET = 25.0          # kg, EPAL boş (TAHMİN)
ALT_YUKLER = (0.0, 500.0)   # kg, alt palet üstündeki yük senaryoları (TAHMİN)
IVMELER = (0.5, 0.6, 0.8)
EGIM_2 = float(np.tan(np.radians(2.0)))   # 2° eğim eşdeğer yatay katsayı


def unite_kg(vad):
    yol = os.path.join(SONUC, f"ozet_{vad}.json")
    return json.load(open(yol))["bom"]["kg"]


def yonler(c):
    """(ad, istif tabanı b, ayak tabanı b_ayak, eksantriklik e)"""
    return (("yanal (y, b=800)", P.PALET_W, P.PALET_W - 2 * c, P.E_Y),
            ("boyuna (x, b=1200)", P.PALET_L, P.PALET_L - 2 * c, P.E_X))


def istif(vad, H, m_alt):
    v = P.VARYANTLAR[vad]; c = GEO.ic_mesafe(v)
    m_sd = 2 * unite_kg(vad)
    parca = [(M_ALT_PALET, P.PALET_H / 2), (m_alt, P.PALET_H + H / 2),
             (m_sd, P.PALET_H + H / 2), (P.M_UST, 2 * P.PALET_H + H + P.H_G_MIN)]
    M = sum(m for m, _ in parca)
    hG = sum(m * z for m, z in parca) / M
    out = []
    for yad, b, _, e in yonler(c):
        eG = P.M_UST * e / M                     # üst yük eksantrikliğinin toplam AG'ye etkisi
        kol = b / 2 - eG
        r = {"durum": "istif zeminde", "varyant": vad, "H_mm": H, "alt_yuk_kg": m_alt, "yon": yad,
             "M_kg": round(M, 1), "hG_mm": round(hG), "b_mm": b, "e_mm": round(eG, 1),
             "b2h": round(kol / hG, 3), "egim2_oran": round(kol / (hG * EGIM_2), 1)}
        for a in IVMELER:
            r[f"oran_{a}g"] = round(kol / (a * hG), 2)
        for a in IVMELER:   # üstten bastırmalı bağlamayla devrilmeyi önlemek için gereken toplam düşey kuvvet
            r[f"Fv_bastirma_{a}g_kN"] = round(max(M * P.G * (a * hG / kol - 1), 0) / 1000, 1)
        r["kayma_mu"] = ""
        out.append(r)
    return out


def smartdeck_ust(vad, H):
    """SmartDeck + üst palet, alt palet tahtası üstünde serbest (ankrajsız)."""
    v = P.VARYANTLAR[vad]; c = GEO.ic_mesafe(v)
    m_sd = 2 * unite_kg(vad)
    parca = [(m_sd, H / 2), (P.M_UST, H + P.PALET_H + P.H_G_MIN)]
    M = sum(m for m, _ in parca)
    hG = sum(m * z for m, z in parca) / M
    out = []
    for yad, _, bA, e in yonler(c):
        eG = P.M_UST * e / M
        kol = bA / 2 - eG
        r = {"durum": "SmartDeck+üst, ankrajsız", "varyant": vad, "H_mm": H, "alt_yuk_kg": "", "yon": yad,
             "M_kg": round(M, 1), "hG_mm": round(hG), "b_mm": round(bA, 1), "e_mm": round(eG, 1),
             "b2h": round(kol / hG, 3), "egim2_oran": round(kol / (hG * EGIM_2), 1)}
        for a in IVMELER:
            r[f"oran_{a}g"] = round(kol / (a * hG), 2)
        for a in IVMELER:
            r[f"Fv_bastirma_{a}g_kN"] = ""
        r["kayma_mu"] = P.MU_SURTUNME
        out.append(r)
    return out


def rijit_kalkma(vad, H, a, yon_y=True):
    """Ankrajsız devrilme eğilimini ankrajlı ayakların çekme kuvvetine çevirir (rijit cisim, 1 g düşey).
    Kalkan taraftaki 2 ayağın her birine düşen çekme (N, negatif = çekme). Yük çerçeve LC6H ile aynı:
    yatay kuvvet üst palet AG'sinden (144 + h_G) etkir + kendi ağırlığı, eksantriklik kalkan tarafa ters."""
    v = P.VARYANTLAR[vad]; c = GEO.ic_mesafe(v)
    b = (P.PALET_W if yon_y else P.PALET_L) - 2 * c
    e = P.E_Y if yon_y else P.E_X
    W = P.M_UST * P.G
    Mo = a * W * (H + P.PALET_H + P.H_G_MIN)
    Mr = W * (b / 2 - e)                     # SmartDeck öz ağırlığı ihmal (muhafazakâr)
    return -(Mo - Mr) / b / 2


def ayak_kuvvetleri():
    out = []
    for vad in VARYANTLAR:
        for H in P.H_KADEMELER:
            r = [x for x in coz(vad, H, P.PHI_DIN, burkulma=False) if not x["LC"].startswith("LC2s")]
            def ek(k, f):
                vals = [float(x[k]) for x in r]; v_ = f(vals)
                return v_, r[vals.index(v_)]["LC"]
            rzmin, lc1 = ek("Rz_min_N", min); rzmax, lc2 = ek("Rz_max_N", max); rh, lc3 = ek("R_yatay_max_N", max)
            out.append({"varyant": vad, "H_mm": H,
                        "kalkma_Rz_min_kN": round(rzmin / 1000, 2), "LC_kalkma": lc1,
                        "basinc_Rz_max_kN": round(rzmax / 1000, 2), "LC_basinc": lc2,
                        "yatay_max_kN": round(rh / 1000, 2), "LC_yatay": lc3,
                        "AK1_tasarim_cekme_SF2_kN": round(max(-rzmin, 0) * P.SF_STATIK / 1000, 1),
                        "rijit_kalkma_y_0.8g_kN": round(rijit_kalkma(vad, H, P.C_Y_TASARIM) / 1000, 2)})
    return out


def yaz(yol, satir):
    with open(yol, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(satir[0].keys()), delimiter=";")
        w.writeheader(); w.writerows(satir)


if __name__ == "__main__":
    tablo = []
    for vad in VARYANTLAR:
        for H in P.H_KADEMELER:
            for m_alt in ALT_YUKLER:
                tablo += istif(vad, H, m_alt)
            tablo += smartdeck_ust(vad, H)
    yaz(os.path.join(SONUC, "devrilme.csv"), tablo)
    print("A/B) Devrilme oranı = (b/2 − e)/(c·h_G); ≥ 1 devrilmez. Kayma: c ≤ μ.")
    print(f"{'durum':26s} {'V':3s} {'H':>5s} {'altyük':>6s} {'yön':20s} {'hG':>5s} {'b/2h':>6s} "
          + " ".join(f"{a}g".rjust(6) for a in IVMELER) + "  2°")
    for r in tablo:
        if r["varyant"] != "V4":
            continue
        print(f"{r['durum']:26s} {r['varyant']:3s} {r['H_mm']:5d} {str(r['alt_yuk_kg']):>6s} {r['yon']:20s} "
              f"{r['hG_mm']:5d} {r['b2h']:6.3f} " + " ".join(f"{r[f'oran_{a}g']:6.2f}" for a in IVMELER)
              + f"  {r['egim2_oran']:.1f}")
    # sınır yükseklik: istif yanal, alt yük 0, oran = 1 olan H (V4)
    for a in IVMELER:
        ok = [r["H_mm"] for r in tablo if r["varyant"] == "V4" and r["durum"] == "istif zeminde"
              and r["alt_yuk_kg"] == 0.0 and r["yon"].startswith("yanal") and r[f"oran_{a}g"] >= 1.0]
        print(f"V4 istif yanal, alt yük 0, {a} g: devrilmeyen H kademeleri: {ok if ok else 'YOK'}")
    for a in IVMELER:
        fv = [r[f"Fv_bastirma_{a}g_kN"] for r in tablo if r["varyant"] == "V4" and r["durum"] == "istif zeminde"
              and r["alt_yuk_kg"] == 0.0 and r["yon"].startswith("yanal")]
        print(f"V4 istif yanal, alt yük 0, {a} g: üstten bastırma ile tutmak için Fv = {min(fv)}–{max(fv)} kN "
              f"(H 1000–1750); karşılaştırma: LC2 φ=2 düşey = {2*P.M_UST*P.G/1000:.1f} kN")
    print(f"Kayma (SmartDeck ankrajsız): μ = {P.MU_SURTUNME} (TAHMİN) < {min(IVMELER)} g -> tüm ivmelerde KAYAR")
    ak = ayak_kuvvetleri()
    yaz(os.path.join(SONUC, "devrilme_ayak_kuvvetleri.csv"), ak)
    print("\nC) Ayak/pençe kuvvetleri (çerçeve modeli, LC2s hariç):")
    for r in ak:
        print(" ", r)
