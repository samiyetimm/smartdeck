"""v1.3 tam doğrulama: tarama sonucunu (tarama_<etiket>.json) tüm v13 LC'leri ve tüm H kademelerinde çözer,
izinli yükü (25 kg ızgarası, ikiye bölme, gerçek kütleyle yeniden çözüm) bulur, BOM kütlesi ve LC-K5 devrilmesini ekler.
Kullanım: python3 analiz/v13_tam.py <etiket> [H ...]   -> analiz/sonuclar/<etiket>_H<H>.csv, ozet_<etiket>.json
"""
import os, sys, json, csv, copy
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
import v13
from bom import bom

SON = os.path.join(KOK, "analiz", "sonuclar")
AF = float(os.environ.get("SMARTDECK_AF", v13.A_F))


def satir(ad, k):
    return {"LC": ad, "sinif": k["sinif"], "oran": k["oran"], "oran_guv": k["oran_guv"], "alfa_min": k["alfa_min"], "kritik": k["kritik"],
            "S_b": k["S_b"], "kritik_b": k["kritik_b"], "lam": k["lam"],
            **{f"oran_{g}": x for g, x in k["oran_g"].items()},
            **{f"kritik_{g}": x for g, x in k["kritik_g"].items()},
            "pimK": ";".join(f"{g}:{x[0]:.2f}{x[1]}" for g, x in k["pimK"].items()),
            "pimU": ";".join(f"{g}:{x[0]:.2f}{x[1]}" for g, x in k["pimU"].items()),
            "Rz_min_N": k["Rz_min"], "R_yatay_max_N": k["Rh_max"], "kanca_N": k["kanca"],
            "u_tepe_mm": k["u_tepe"], "kol_sehim_mm": k["kol_sehim"]}


def yaz_csv(yol, rows):
    with open(yol, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=";")
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{x:.4g}" if isinstance(x, (float, np.floating)) else x) for k, x in r.items()})


def ozetle(sat):
    o = {}
    kap = [(a, k) for a, k in sat if k["sinif"] != "bilgi"]
    a, k = min(kap, key=lambda x: x[1]["oran"])
    o["min_oran"] = (k["oran"], a)
    a, k = min(kap, key=lambda x: x[1]["oran_guv"]); o["min_oran_guv"] = (k["oran_guv"], a)
    ol = [(a, k) for a, k in sat if k["sinif"] == "olasi"]
    a, k = min(ol, key=lambda x: x[1]["alfa_min"]); o["min_alfa_olasi"] = (k["alfa_min"], a, k["kritik"])
    a, k = min(ol, key=lambda x: x[1]["S_b"]); o["min_Sb_olasi"] = (k["S_b"], a, k["kritik_b"])
    a, k = min(ol, key=lambda x: x[1]["lam"]); o["min_lam_olasi"] = (k["lam"], a)
    kz = [(a, k) for a, k in sat if k["sinif"] == "kaza"]
    a, k = min(kz, key=lambda x: x[1]["alfa_min"]); o["min_alfa_kaza"] = (k["alfa_min"], a, k["kritik"])
    for g in GEO.ELEMANLAR:
        a, k = min(kap, key=lambda x: x[1]["oran_g"][g])
        o[f"belirleyici_{g}"] = (k["oran_g"][g], a, k["kritik_g"][g])
    k0 = kap[0][1]
    o["pim_kademe"] = {g: (x[0], x[1]) for g, x in k0["pimK"].items()}   # servis zarfı + en kötü LC (P1–P7 LC bazında)
    pk = {}
    for a, k in kap:
        for g, x in list(k["pimK"].items()) + [("uc_" + g, x) for g, x in k["pimU"].items()]:
            if g not in pk or x[0] < pk[g][0]:
                pk[g] = (x[0], x[1], a)
    o["pim_min"] = pk
    o["Rz_min_N"] = min((k["Rz_min"], a) for a, k in kap)
    o["kanca_max_N"] = max((k["kanca"], a) for a, k in kap)
    o["uplift"] = o["Rz_min_N"][0] < 0
    o["bilgi"] = {a: k["oran"] for a, k in sat if k["sinif"] == "bilgi" and (a.startswith("LC2s") or "ex+ey+ x+" in a)}
    return o


def izinli(v, H, ilk=None):
    deneme = {}

    def dene(mk):
        if mk not in deneme:
            sat = ilk if (ilk is not None and mk == P.M_UST) else v13.analiz(v, H, m_ust=float(mk), aF=AF, bilgi=False)[0]
            deneme[mk] = v13.gecer(sat, "oran_guv")
        return deneme[mk]
    if dene(P.M_UST):
        return P.M_UST, len(deneme)
    lo, hi = 0, int(P.M_UST // 25)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if dene(25 * mid):
            lo = mid
        else:
            hi = mid
    return 25 * lo, len(deneme)


if __name__ == "__main__":
    et = sys.argv[1]
    Hler = [float(h) for h in sys.argv[2:]] or [float(h) for h in P.H_KADEMELER]
    with open(os.path.join(SON, f"tarama_{et}.json")) as f:
        tj = json.load(f)
    v = tj["v"]
    yol_oz = os.path.join(SON, f"ozet_{et}.json")
    oz = json.load(open(yol_oz)) if os.path.exists(yol_oz) else {}
    oz.update({"etiket": et, "kesitler": tj["kesitler"], "a_F": AF, "delta_es": v13.DELTA_ES,
               "phi_K": v13.phi_K(v13.DELTA_ES), "phi_K3b": v13.phi_K(v13.DELTA_ES, v13.H_K3B)})
    for H in Hler:
        sat, bilg = v13.analiz(v, H, aF=AF)
        yaz_csv(os.path.join(SON, f"{et}_H{int(H)}.csv"), [satir(a, k) for a, k in sat])
        me, nd = izinli(v, H, ilk=[x for x in sat if x[1]["sinif"] != "bilgi"])
        oz[f"H{int(H)}"] = {**ozetle(sat), "bilg": bilg, "izinli_kg": me, "izinli_cozum": nd}
        print(f"H{int(H)}: min oran {oz[f'H{int(H)}']['min_oran']}, izinli {me} kg", flush=True)
        with open(yol_oz, "w") as f:
            json.dump(oz, f, ensure_ascii=False, indent=1, default=float)
    P.VARYANTLAR[et] = v
    b = bom(et)
    oz["bom"] = {k: (round(x, 2) if isinstance(x, float) else x) for k, x in b.items()}
    oz["kg_cerceve"] = round(GEO.kutle(v)[0], 2)
    oz["katlanmis"] = {k: (x if not isinstance(x, np.ndarray) else x.tolist()) for k, x in GEO.katlanmis_olcu(v).items()}
    oz["LC_K5"] = v13.lc_k5(v, 1750.0, b["kg"])
    with open(yol_oz, "w") as f:
        json.dump(oz, f, ensure_ascii=False, indent=1, default=lambda x: x.tolist() if hasattr(x, "tolist") else (bool(x) if isinstance(x, np.bool_) else float(x)))
    print(json.dumps({k: oz[k] for k in ("bom", "kg_cerceve", "LC_K5")}, ensure_ascii=False, default=float))
