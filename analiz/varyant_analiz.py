"""Bir varyantın tüm yük durumlarında analizi.
Kullanım: python3 analiz/varyant_analiz.py V1 [H ...]
Çıktı: analiz/sonuclar/<V>_H<H>.csv, <V>_yuk_tablosu.csv, ekrana özet.

Kontroller (her LC):
 - Akma: σ = |N|/A_net + |My|/W_net + |Mz|/W_net (perfore net kesit, muhafazakâr toplam)
   + teleskop boşluğu başlangıç kusuru 2. mertebe ek gerilmesi (kusurlu_gerilme)
   SF_y = fy / σ_max          (hedef ≥ 2,0)
 - Burkulma: doğrusal özdeğer λ (tüm sistem, Kg)   SF_b = λ   (hedef ≥ 3,0)
 - Kademe pimleri (Ø pim_kademe_d) çift kesme + ezilme (EN 1993-1-8 tip 1,5·fy·d·t)
 - Kol/çapraz uç pimleri (Ø pim_kol_d) çift kesme + ezilme
 - Ayak tepkileri: kalkma (Rz<0) ve yatay kuvvet
"""
import os, sys, csv
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from yukler import yuk_listesi

SONUC = os.path.join(KOK, "analiz", "sonuclar")


def pim_kontrol(F, d, t):
    """Çift kesmeli pim. F: pimden geçen kuvvet (N). t: en ince cidar."""
    Ap = np.pi * d * d / 4
    kesme = 2 * Ap * P.FY_PIM / np.sqrt(3)
    ezilme = 2 * 1.5 * P.FY_BORU * d * t
    F = max(F, 1e-9)
    return kesme / F, ezilme / F


def kusurlu_gerilme(v, m, r, sig, H):
    """Teleskop boşluğu + üretim eğriliği başlangıç kusurunun 2. mertebe eğilme
    gerilmesini basınçtaki teleskopik elemanların tüm alt elemanlarına ekler
    (muhafazakâr). e0 = (δ/bindirme)·L/4 + L/1000, δ = 5 − 2t (kademe çap boşluğu),
    σ_ek = N·e0 / (1 − N/Ncr) / W_net(en ince kademe), Ncr = π²EI/L² (mafsallı)."""
    tb = GEO.teleskop_bilgi(v)
    Lg = GEO.uye_boylari(v, H)
    adl = np.array([e["ad"] for e in m.eleman])
    gr = np.array([e["grup"] for e in m.eleman])
    out = sig.copy()
    for g in GEO.ELEMANLAR:
        if g == "x_capraz" and GEO.gergili(v):
            continue
        tel = v[g]; smin = tb[g]["kesitler"][-1]
        theta = (5.0 - 2 * tel["t"]) / tel["bindirme"] if tel["n"] > 1 else 0.0
        L = Lg[g]
        e0 = theta * L / 4 + L / 1000.0
        Ncr = np.pi ** 2 * P.E_MOD * smin["Iy"] / L ** 2
        for uye in set(adl[gr == g]):
            mm = adl == uye
            Nc = max(-r["N"][mm].min(), 0.0)
            ek = 1e9 if Nc >= Ncr else Nc * e0 / (1 - Nc / Ncr) / smin["W_net"]
            out[mm] = out[mm] + ek
    return out


def analiz(vad, H, burkulma=True, yazdir=True):
    v = P.VARYANTLAR[vad]
    m, lab = GEO.cerceve_modeli(v, H)
    c = GEO.ic_mesafe(v)
    gruplar = np.array([e["grup"] for e in m.eleman])
    adlar = np.array([e["ad"] for e in m.eleman])
    ayaklar = [lab[k] for k in ("A1_0", "B1_0", "A2_0", "B2_0")]
    satirlar = []
    for ad, F in yuk_listesi(lab, c):
        r = m.coz(F)
        sig = kusurlu_gerilme(v, m, r, m.gerilme(r), H)
        k = int(np.argmax(sig))
        sf_y = P.FY_BORU / sig[k]
        lam = m.burkulma(r["N"], 1)[0][0] if burkulma else np.nan
        # grup bazında akma
        sf_grup = {g: P.FY_BORU / sig[gruplar == g].max() for g in GEO.ELEMANLAR}
        # kademe pimleri: her grubun max |N|'i, en ince iç kademe cidarı
        pim_k = []
        for g in GEO.ELEMANLAR:
            Nmax = np.abs(r["N"][gruplar == g]).max()
            pim_k.append(min(pim_kontrol(Nmax, v[g].get("pim_d", v["pim_kademe_d"]), v[g]["t"])) if v[g].get("n", 1) > 1 else 9e9)
        # uç pimleri: mafsallı elemanların uç bileşke kuvveti
        Fuc = 0.0; t_uc = 9e9
        for n, e in enumerate(m.eleman):
            if e["grup"] in ("x_capraz", "yatay_kol", "diyag_kol"):
                f = r["uc"][n]
                Fuc = max(Fuc, np.linalg.norm(f[0:3]), np.linalg.norm(f[6:9]))
                if not e["cekme"]:
                    t_uc = min(t_uc, v[e["grup"]]["t"])
        sf_pim_uc = min(pim_kontrol(Fuc, v["pim_kol_d"], t_uc))
        Rz = [r["R"][m.dof[a][2]] for a in ayaklar]
        Rh = [np.hypot(r["R"][m.dof[a][0]], r["R"][m.dof[a][1]]) for a in ayaklar]
        utop = max(np.linalg.norm(m.oteleme(r["u"], lab[t])) for t in ("A1_H", "B1_H", "A2_H", "B2_H"))
        umid = max(np.linalg.norm(m.oteleme(r["u"], lab[t])) for t in ("kol1_orta", "kol2_orta"))
        satirlar.append({
            "LC": ad, "SF_akma": sf_y, "kritik_eleman": adlar[k], "SF_burkulma": lam,
            **{f"SF_{g}": sf_grup[g] for g in GEO.ELEMANLAR},
            "SF_pim_kademe": min(pim_k), "SF_pim_uc": sf_pim_uc,
            "Rz_min_N": min(Rz), "Rz_max_N": max(Rz), "R_yatay_max_N": max(Rh),
            "tepe_oteleme_mm": utop, "kol_orta_sehim_mm": umid,
        })
    os.makedirs(SONUC, exist_ok=True)
    yol = os.path.join(SONUC, f"{vad}_H{int(H)}.csv")
    with open(yol, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(satirlar[0].keys()), delimiter=";")
        w.writeheader()
        for s in satirlar:
            w.writerow({k: (f"{x:.3g}" if isinstance(x, float) else x) for k, x in s.items()})
    if yazdir:
        print(f"\n=== {vad}  H={H:.0f} mm  ({len(m.eleman)} eleman, {m.ndof} dof) -> {yol}")
        print(f"{'LC':42s} {'SF_y':>6s} {'SF_b':>6s} {'pimK':>6s} {'pimU':>6s} {'Rzmin':>7s} {'Rh':>6s} {'u_tepe':>6s}  kritik")
        for s in satirlar:
            print(f"{s['LC']:42s} {s['SF_akma']:6.2f} {s['SF_burkulma']:6.2f} {s['SF_pim_kademe']:6.2f} "
                  f"{s['SF_pim_uc']:6.2f} {s['Rz_min_N']:7.0f} {s['R_yatay_max_N']:6.0f} {s['tepe_oteleme_mm']:6.1f}  {s['kritik_eleman']}")
    return satirlar


def ozet(satirlar, haric=("LC2s",)):
    """Tasarım LC'leri (duyarlılık hariç) üzerinden en küçük emniyetler."""
    s = [x for x in satirlar if not x["LC"].startswith(haric)]
    out = {}
    for k in ("SF_akma", "SF_burkulma", "SF_pim_kademe", "SF_pim_uc"):
        i = int(np.argmin([x[k] for x in s]))
        out[k] = (s[i][k], s[i]["LC"], s[i].get("kritik_eleman", ""))
    out["uplift"] = min(x["Rz_min_N"] for x in s) < 0
    out["R_yatay_max_N"] = max(x["R_yatay_max_N"] for x in s)
    return out


def izinli_yuk(vad, Hler=P.H_KADEMELER):
    """Doğrusal model: yük m ile ölçeklenir (ayak tepkileri dahil). İzin verilen
    m = 750 · min(SF_y/2, SF_b/3, SF_pim/2). Forklift LC'si yükle ölçeklenmediği için hariç."""
    tablo = []
    for H in Hler:
        s = analiz(vad, H, yazdir=False)
        s = [x for x in s if not x["LC"].startswith(("LC2s", "LC7a"))]
        oran = min(min(x["SF_akma"] / P.SF_STATIK, x["SF_burkulma"] / P.SF_BURKULMA,
                       x["SF_pim_kademe"] / P.SF_STATIK, x["SF_pim_uc"] / P.SF_STATIK) for x in s)
        tablo.append((H, P.M_UST * oran, oran))
    yol = os.path.join(SONUC, f"{vad}_yuk_tablosu.csv")
    with open(yol, "w") as f:
        f.write("H_mm;renk;izinli_ust_yuk_kg;kullanim_orani_750kg\n")
        for (H, mk, o), renk in zip(tablo, P.RENKLER):
            f.write(f"{H};{renk};{mk:.0f};{1/o:.2f}\n")
    return tablo


if __name__ == "__main__":
    vad = sys.argv[1] if len(sys.argv) > 1 else "V1"
    Hler = [float(h) for h in sys.argv[2:]] or [1750.0, 1000.0]
    for H in Hler:
        o = ozet(analiz(vad, H))
        print("ÖZET:", {k: (tuple(round(x, 2) if isinstance(x, float) else x for x in v) if isinstance(v, tuple) else v) for k, v in o.items()})
