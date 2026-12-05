"""Ünite kısa uç düzlemi: A + B dikmeleri (rev B) + SD-DK-03A/B başlıkları + X çaprazı (2 × SD-XC-00) — açık H1000, açık
H1750, katlı (H1000, B ekseni y 210). Çakışma kontrolü + render. Kerem KARAR a1.9 (X □50/44/38×2,5, H'ye göre delikler).
Çalıştır: python3 cad/montaj_X.py [--render] → cad/cikti/V2/revB/cakisma_X.json, SD-X_*.png (STEP YOK)."""
import os, sys, json
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
import render as RN
from _ortak import yukle, CIKTI
import montaj as M
import montaj_revB as MB

A3 = yukle("SD-DK-03A"); XC0 = yukle("SD-XC-00")
ALT = "Kısa uç düzlemi (A + B + X) · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-04 · Kerem KARAR a1.9 · denetim bekliyor"
if P.SET_REV == "D":
    ALT = "Rev D (K-26/28/29) · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-06 · Deniz/Kerem kontrolü bekliyor · denetim bekliyor"
POZ = {"H1000": (1000.0, P.PALET_W), "H1750": (1750.0, P.PALET_W), "katlı": (1000.0, P.B_KATLI_Y + P.DK1_B / 2)}


def unite_kisa(poz):
    """dict grup → dict(ad → Ag): A, B, iç borular, pimler, başlıklar, X kol-1/2."""
    H, yB = POZ[poz]
    Hn = M.H_kademe(0) if H == 1000.0 else M.H_kademe(6)
    g = {"A": MB.sd_da_00(), "B": MB.sd_db_00(yB),
         "iç boru A": {"SD-DK-02 A": MB.ic_boru(Hn)}, "iç boru B": {"SD-DK-02 B": MB.ic_boru(Hn, yB)},
         "pim A": {f"SD-PM-01 A {i}": a for i, a in enumerate(MB.pim())},
         "pim B": {f"SD-PM-01 B {i}": a for i, a in enumerate(MB.pim(yB=yB))},
         "başlık A": A3.kur("A", Hn),
         "başlık B": {k: A3._ayna_y(v, yB) for k, v in A3.kur("B", Hn, ayna=False).items()}}
    yb_ = None if poz != "katlı" else P.B_KATLI_Y
    g["X kol-1"] = XC0.kol1(Hn, poz, yb_)[0]
    g["X kol-2"] = XC0.kol2(Hn, poz, yb_)[0]
    return g


def _b(d):
    return AG.birlestir(list(d.values()))


def _g(a, b, n=2500):
    return int(AG.girisim(a, b, n)[0]) if AG.kesisim_kutu(a, b) else 0


def kontroller():
    r = {"aciklama": "Girişim örneklemesi (AG.girisim, 2500 nokta, sınır kutusu örtüşürse); 0 = çakışma yok. "
                     "X parçaları (kademeler, uçlar, burçlar, pimler) × dikme grupları, iç borular, başlıklar, palet; kol-1 × kol-2.",
         "cakisma": {}, "olcu": {}}
    c = r["cakisma"]; pal = M.palet(kes=(330, 820))
    for poz in POZ:
        g = unite_kisa(poz)
        for kol in ("X kol-1", "X kol-2"):
            for ka, a in g[kol].items():
                for grp in ("A", "B", "iç boru A", "iç boru B", "pim A", "pim B", "başlık A", "başlık B"):
                    for kb, b in g[grp].items():
                        if ka.startswith("SD-PM-10 uç") and ("SD-BK-03-2 X" in kb or "SD-BK-05" in kb or "SD-DK-03-8" in kb):
                            continue   # uç pimi çatal plakasından geçer (delikli; ağda delik var — yine de sayılır, aşağıda)
                        v = _g(a, b)
                        if v:
                            c[f"{poz} {kol}/{ka} × {grp}/{kb}"] = v
                for t in pal:
                    v = _g(a, t)
                    if v:
                        c[f"{poz} {kol}/{ka} × palet {t.ad}"] = v
        # kol-1 × kol-2
        k1, k2 = _b(g["X kol-1"]), _b(g["X kol-2"])
        c[f"{poz} X kol-1 × X kol-2"] = _g(k1, k2, 6000)
        # uç pimi × çatal plakaları (delikten geçmeli → 0)
        for kol, grp in (("X kol-1", "A"), ("X kol-1", "başlık B"), ("X kol-2", "B"), ("X kol-2", "başlık A")):
            pim = [v for k, v in g[kol].items() if k.startswith("SD-PM-10 uç") and "#" not in k]
            for pp in pim:
                for kb, b in g[grp].items():
                    v = _g(pp, b)
                    if v:
                        c[f"{poz} {kol} uç pimi × {grp}/{kb}"] = v
        lo = np.min([v.sinir()[0] for d in g.values() for v in d.values()], 0)
        hi = np.max([v.sinir()[1] for d in g.values() for v in d.values()], 0)
        xlo = np.min([v.sinir()[0] for k in ("X kol-1", "X kol-2") for v in g[k].values()], 0)
        xhi = np.max([v.sinir()[1] for k in ("X kol-1", "X kol-2") for v in g[k].values()], 0)
        r["olcu"][poz] = {"zarf_min": [round(float(x), 1) for x in lo], "zarf_max": [round(float(x), 1) for x in hi],
                          "X_x_min_max": [round(float(xlo[0]), 1), round(float(xhi[0]), 1)],
                          "X_z_min": round(float(xlo[2]), 1),
                          "kol-1 × kol-2 x aralığı (mm)": round(float(min(v.sinir()[0][0] for v in g["X kol-2"].values()
                                                                           if "SD-PM-10" not in v.ad)
                                                                       - max(v.sinir()[1][0] for v in g["X kol-1"].values()
                                                                             if "SD-PM-10" not in v.ad)), 2)}
    r["toplam_girisim"] = int(sum(c.values())); r["kontrol_ozet"] = f"{len(c)} kayıt (yalnız sıfır olmayanlar + kol-1×kol-2)"
    with open(os.path.join(CIKTI, "cakisma_X.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print("toplam girişim", r["toplam_girisim"])
    for k, v in c.items():
        if v:
            print("  ", k, v)
    for k, v in r["olcu"].items():
        print(k, v)
    return r


def renderler():
    pal = M.palet(kes=(330, 820))
    k2 = f"x {P.X_KOL2_X - 25:.0f}–{P.X_KOL2_X + 25:.0f}"
    for poz, el, az in (("H1000", 18, -35), ("H1750", 16, -35), ("katlı", 20, -40)):
        g = unite_kisa(poz)
        ag_ = [v for d in g.values() for v in d.values()]
        H = POZ[poz][0]
        RN.sahne(pal + ag_, os.path.join(CIKTI, f"SD-X_{poz}.png"), elev=el, azim=az,
                 sinir=((-60, -40, -150), (330, 840, H + 80)),
                 baslik=f"Ünite kısa uç düzlemi — A + B dikmeleri, SD-DK-03A/B, X çaprazı (2 × SD-XC-00), {poz}",
                 alt_yazi=ALT, etiketler=[
                     ("X kol-1 (x 10–60): A alt → B üst", tuple(np.mean([v.V.mean(0) for v in g["X kol-1"].values()], 0)), (-80, 40)),
                     (f"X kol-2 ({k2}): B alt → A üst", tuple(np.mean([v.V.mean(0) for v in g["X kol-2"].values()], 0) + [0, 80, 0]), (60, -30)),
                     ("SD-DK-03A", (35, 35, H + 40), (-50, 25)),
                     ("SD-DK-03B", (35, POZ[poz][1] - 35, H + 40), (40, 25))],
                 olcek=((300, 0, -100), 200.0, "y", "200 mm"))
    # yakın plan: A altı (kol-1 alt ucu, kaçık burç, SD-BK-03-2 çatalı)
    g = unite_kisa("H1000")
    ag_ = [v for d in g.values() for v in d.values()]
    if P.SET_REV == "D":
        ya = P.X_PIM_Y_ALT
        for poz, ad in (("H1000", "SD-X_revD_detay_alt_uc.png"), ("katlı", "SD-X_revD_detay_alt_uc_katli.png")):
            g = unite_kisa(poz); ag_ = [v for d in g.values() for v in d.values()]
            RN.sahne(pal + ag_, os.path.join(CIKTI, ad), elev=22, azim=35, sinir=((-20, 40, -10), (150, 210, 170)),
                     baslik=f"Rev D köşe ({poz}): X alt burcu ORTALI (K-29), uç R25, pim y {ya:.0f} (+8), SD-BK-03-3 kulak 45×60×4",
                     alt_yazi=ALT, etiketler=[("SD-BK-01-1 burç Ø16×2,75 (eksende) + SD-PM-10 uç pimi", (65, ya, 50), (60, 40)),
                                              ("SD-BK-03-3 X kulağı 45×60×4 (rev D, delik manşondan 27)", (65, ya + 8, 75), (40, 60)),
                                              ("R25 uç ↔ manşon y 73: 2 mm", (35, 76, 40), (-80, -30)),
                                              ("kademe 1 □50×2,5 L728 (Ø12,5 H delikleri)", (35, 150, 130), (40, 30))],
                     olcek=((100, 40, 0), 50.0, "y", "50 mm"))
        g = unite_kisa("H1000"); ag_ = [v for d in g.values() for v in d.values()]
        RN.sahne(ag_, os.path.join(CIKTI, "SD-X_detay_kademe_pim.png"), elev=10, azim=-75,
                 sinir=((-10, 160, 260), (130, 420, 560)),
                 baslik="Rev D X kademe pimleri (H1000): SD-PM-13 Ø12 (K-28), delik Ø12,5; RAL renk bantları",
                 alt_yazi=ALT, olcek=((0, 200, 270), 50.0, "z", "50 mm"))
        return
    RN.sahne(pal + ag_, os.path.join(CIKTI, "SD-X_detay_alt_uc.png"), elev=22, azim=35,
             sinir=((-20, 40, -10), (140, 200, 160)),
             baslik="SD-XC-01 alt ucu — A dikmesi X çatalı (SD-BK-03-2 × 2, iç 52): burç Ø16 boru ekseninden 8 mm kaçık, R17 uç",
             alt_yazi=ALT, etiketler=[("SD-BK-01-1 burç Ø16×2,75 + SD-PM-10 uç pimi", (65, 92, 50), (60, 40)),
                                      ("SD-BK-03-2 X çatalı (iç 52)", (65, 100, 75), (40, 60)),
                                      ("R17 uç (dikme tarafı), uç plakası t2,5", (35, 78, 40), (-80, -30)),
                                      ("kademe 1 □50×2,5 (renk bantlı H delikleri)", (35, 140, 120), (40, 30))],
             olcek=((100, 40, 0), 50.0, "y", "50 mm"))
    RN.sahne(ag_, os.path.join(CIKTI, "SD-X_detay_kademe_pim.png"), elev=10, azim=-75,
             sinir=((-10, 160, 260), (130, 420, 560)),
             baslik="X kademe pimleri (H1000): pim 1 kademe 2 alt deliği ↔ kademe 1 beyaz (RAL 9016) deliği; renk bantları",
             alt_yazi=ALT, olcek=((0, 200, 270), 50.0, "z", "50 mm"))


if __name__ == "__main__":
    kontroller()
    if "--render" in sys.argv:
        renderler()
