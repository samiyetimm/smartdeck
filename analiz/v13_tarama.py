"""v1.3 kesit taraması (şartname §14 LC'leri, §13 yöntemi). H = 1750, azaltılmış LC kümesi (v13.TARAMA_SEC).
Bloklar (S6 pim seti sabit: dikme Ø14, diğerleri Ø10; X = bacak aynı boru seti, v1.2 kararı):
  (diyag_kol + x_capraz), (yatay_kol), (dikme). Her blokta kütleye göre sıralı aday listesinde ikiye bölme ile
  "grubun kendi kontrollerini sağlayan en hafif aday" (uygunluk kütleyle tekdüze kabul edilir — TAHMİN, tarama yaklaşımı),
  bulunan adayın bir hafif komşusu ayrıca denenir. 3 tur. Seçilen tasarım v13_tam.py ile tüm LC ve tüm H'de doğrulanır.
Kullanım: python3 analiz/v13_tarama.py V2 [etiket]  -> analiz/sonuclar/tarama_<etiket>.{csv,json}
Ortam: SMARTDECK_AF (LC-F1 a_F, g), SMARTDECK_DES (δ_eş mm).
"""
import os, sys, copy, json, time
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
import v13
from tarama import adaylar_v12, grup_kg

AF = float(os.environ.get("SMARTDECK_AF", v13.A_F))
D_PIM = float(os.environ.get("SMARTDECK_PIM", 10.0))   # X, bacak, yatay kol kademe + uç pimi (S6: Ø10); perforasyon D_PIM + 0,5
BLOKLAR = [("diyag_kol", "x_capraz"), ("yatay_kol",), ("dikme",)]
# Kerem KARAR 2026-12-01: dış dikme □60×2,0 sabit -> SMARTDECK_DIKME_SABIT=1 ile dikme taranmaz (yalnız kontrol edilir).
if os.environ.get("SMARTDECK_DIKME_SABIT"):
    BLOKLAR = BLOKLAR[:2]
# X bağlantı yükseklikleri (geometri önerisi, KARAR değil): SMARTDECK_ZX="z_x_alt,dz_x_ust" (v1.2: 100,60)
ZX = [float(x) for x in os.environ["SMARTDECK_ZX"].split(",")] if os.environ.get("SMARTDECK_ZX") else None
ALT = {"yatay_kol": (30, 1.5)}


def degerlendir(v, H=1750.0):
    sat, _ = v13.analiz(v, H, aF=AF, kapsam="tarama", bilgi=False)
    gr = [g for g in GEO.ELEMANLAR]
    o = {g: np.inf for g in gr}; lc = {g: "" for g in gr}; lam = np.inf
    for ad, k in sat:
        cand = dict(k["oran_g"])
        for g, x in k["pimK"].items():
            cand[g] = min(cand.get(g, np.inf), x[0])
        for g, x in k["pimU"].items():
            cand[g] = min(cand.get(g, np.inf), x[0])
        for g in gr:
            if cand.get(g, np.inf) < o[g]:
                o[g], lc[g] = cand[g], ad
        lam = min(lam, k["oran_lam"])
    return {"oran": o, "lc": lc, "lam": lam}


def ata(v, gs, bt):
    for g in gs:
        v[g]["b0"], v[g]["t"] = bt


def uygun(d, gs):
    return min(d["oran"][g] for g in gs) >= 1.0


def tara(v0, etiket, turlar=3, log=sys.stdout):
    v = copy.deepcopy(v0)
    for g in GEO.ELEMANLAR:
        v[g]["pim_d"] = 14 if g == "dikme" else D_PIM
    v["pim_kademe_d"] = D_PIM; v["pim_kol_d"] = D_PIM
    if ZX:
        v["z_x_alt"], v["dz_x_ust"] = ZX
    if os.environ.get("SMARTDECK_DIKME_SABIT"):
        v["dikme"]["b0"], v["dikme"]["t"] = 60, 2.0
    v["x_capraz"]["b0"], v["x_capraz"]["t"] = v["diyag_kol"]["b0"], v["diyag_kol"]["t"]
    kayit, cache = [], {}

    def dene(gs, bt):
        vv = copy.deepcopy(v); ata(vv, gs, bt)
        key = tuple((g, vv[g]["b0"], vv[g]["t"]) for g in GEO.ELEMANLAR)
        if key not in cache:
            t0 = time.time()
            cache[key] = degerlendir(vv)
            d = cache[key]
            kayit.append({"grup": "+".join(gs), "b0": bt[0], "t": bt[1], "kg_cerceve": round(GEO.kutle(vv)[0], 3),
                          **{f"oran_{g}": round(d["oran"][g], 3) for g in GEO.ELEMANLAR},
                          **{f"lc_{g}": d["lc"][g] for g in GEO.ELEMANLAR}, "oran_lam": round(d["lam"], 3),
                          "uygun_grup": uygun(d, gs)})
            print(f"  [{etiket}] {'+'.join(gs):20s} {bt} -> oran {min(d['oran'][g] for g in gs):.3f} "
                  f"({d['lc'][gs[0]]}) {time.time() - t0:.0f}s", file=log, flush=True)
        return cache[key]

    def kg_blok(gs, bt):
        vv = copy.deepcopy(v); ata(vv, gs, bt)
        return sum(grup_kg(vv, g) for g in gs)
    for tur in range(turlar):
        degisti = False
        for gs in BLOKLAR:
            ad = sorted(adaylar_v12(v[gs[0]]["n"], ALT.get(gs[0])), key=lambda bt: kg_blok(gs, bt))
            lo, hi = -1, len(ad) - 1          # ad[hi] uygun varsayılır (en ağır); lo uygun değil
            if not uygun(dene(gs, ad[hi]), gs):
                print(f"  [{etiket}] {gs}: en ağır aday {ad[hi]} bile uygun değil", file=log, flush=True)
                secilen = ad[hi]
            else:
                while hi - lo > 1:
                    mid = (lo + hi) // 2
                    if uygun(dene(gs, ad[mid]), gs):
                        hi = mid
                    else:
                        lo = mid
                # tekdüzelik kontrolü: bir hafif komşu
                if hi - 1 >= 0 and hi - 1 != lo and uygun(dene(gs, ad[hi - 1]), gs):
                    hi -= 1
                secilen = ad[hi]
            if (v[gs[0]]["b0"], v[gs[0]]["t"]) != secilen:
                degisti = True
            ata(v, gs, secilen)
            print(f"  [{etiket}] tur {tur} {'+'.join(gs)} -> {secilen}", file=log, flush=True)
        if not degisti and tur > 0:
            break
    d = dene(BLOKLAR[0], (v[BLOKLAR[0][0]]["b0"], v[BLOKLAR[0][0]]["t"]))
    sonuc = {"etiket": etiket, "a_F": AF, "d_pim": D_PIM, "delta_es": v13.DELTA_ES, "kg_cerceve": round(GEO.kutle(v)[0], 2),
             "uygun": all(x >= 1.0 for x in d["oran"].values()) and d["lam"] >= 1.0,
             "oran": {g: round(x, 3) for g, x in d["oran"].items()}, "lc": d["lc"], "oran_lam": round(d["lam"], 3),
             "kesitler": {g: f"{v[g]['b0']}x{v[g]['t']} n={v[g]['n']} pim Ø{v[g].get('pim_d', '-')}" for g in GEO.ELEMANLAR},
             "v": v}
    yol = os.path.join(KOK, "analiz", "sonuclar", f"tarama_{etiket}")
    with open(yol + ".csv", "w") as f:
        f.write(";".join(kayit[0].keys()) + "\n")
        for k in kayit:
            f.write(";".join(str(x) for x in k.values()) + "\n")
    with open(yol + ".json", "w") as f:
        json.dump(sonuc, f, ensure_ascii=False, indent=1, default=float)
    return sonuc


if __name__ == "__main__":
    vad = sys.argv[1]
    et = sys.argv[2] if len(sys.argv) > 2 else f"{vad}_v13"
    t0 = time.time()
    s = tara(P.VARYANTLAR[vad], et)
    s.pop("v")
    print(json.dumps(s, ensure_ascii=False, default=float))
    print(f"süre {time.time() - t0:.0f} s", flush=True)
