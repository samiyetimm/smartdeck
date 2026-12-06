"""Parça scriptleri için ortak yardımcılar: yol, yükleme, ölçüm raporu."""
import os, sys, importlib.util, json
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAD = os.path.join(KOK, "cad")
if CAD not in sys.path:
    sys.path.insert(0, CAD)
import parametreler as P  # noqa: E402
import ag as AG           # noqa: E402

VARYANT = "V2"
CIKTI = os.path.join(CAD, "cikti", VARYANT) if P.DIKME_REV == "A" else os.path.join(CAD, "cikti", VARYANT, "rev" + P.DIKME_REV)
if P.DIKME_REV == "B" and P.SET_REV == "D":     # rev D seti (2026-12-06): ayrı klasör, rev B/C çıktıları korunur
    CIKTI = os.path.join(CAD, "cikti", VARYANT, "revD")
if P.PAKET == "B":                              # paket B (2026-12-07, K-34…K-42): v0 dondurma adayı
    CIKTI = os.path.join(CAD, "cikti", VARYANT, "paketB")
RESIM = os.path.join(CIKTI, "resim")
STL = os.path.join(CIKTI, "stl")
for d in (CIKTI, RESIM, STL):
    os.makedirs(d, exist_ok=True)

GALV = (0.74, 0.77, 0.80)      # Sendzimir galvaniz
GALV_KOYU = (0.62, 0.66, 0.70)
KAYNAKLI = (0.70, 0.72, 0.74)
PIM = (0.45, 0.47, 0.50)
AHSAP = (0.83, 0.68, 0.47)
AHSAP_KOYU = (0.72, 0.56, 0.37)
PLASTIK = (0.15, 0.15, 0.16)


def hex2rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def yukle(parca_no):
    yol = os.path.join(CAD, "parcalar", parca_no + ".py")
    spec = importlib.util.spec_from_file_location(parca_no.replace("-", "_"), yol)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def olc(a, parca_no, bom_kg=None, yaz=True):
    k = AG.kontrol(a)
    V = AG.hacim(a); m = V * P.RHO
    lo, hi = a.sinir()
    r = {"parca": parca_no, "hacim_mm3": round(V, 0), "kutle_kg": round(m, 4),
         "sinir_kutusu_mm": [round(float(x), 2) for x in (hi - lo)], "min": [round(float(x), 2) for x in lo],
         "ucgen": k["ucgen"], "su_gecirmez": k["manifold"]}
    if bom_kg is not None:
        r["bom_kg"] = bom_kg; r["fark_yuzde"] = round((m - bom_kg) / bom_kg * 100, 1)
    if yaz:
        AG.stl_yaz(a, os.path.join(STL, parca_no + ".stl"), parca_no)
        with open(os.path.join(STL, parca_no + "_olcum.json"), "w") as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False))
    return r
