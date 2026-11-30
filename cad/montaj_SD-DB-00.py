"""SD-DB-00 B dikmesi — montaj kontrolleri ve gölgeli renderler (yedek yol, STEP YOK).
Konum: ünite 1, köşe (x = 0, y = 800); açık konum yB = 800, kapalı (katlı) konumda B y boyunca A'ya kayar.
Çalıştır: python3 cad/montaj_SD-DB-00.py [--render]
 -> cad/cikti/V2/SD-DB-00_cakisma.json, SD-DB-00_*.png, stl/SD-DB-00.stl"""
import os, sys, json
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
import montaj as M
from _ortak import yukle, CIKTI, STL, AHSAP, AHSAP_KOYU

DB = yukle("SD-DB-00")
YB = P.PALET_W
ALT = "SD-DB-00 rev A · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-01 · denetim bekliyor"


def ayna(a, yB=YB):
    return DB._ayna(a, yB)


def ic_boru_B(H, yB=YB, renkli=True):
    return ayna(M.ic_boru(H, renkli), yB)


def pim_B(yB=YB, cekili=0.0):
    return [ayna(a, yB) for a in M.pim(cekili)]


def palet_kes(x1=None, y0=None, h=25.0, **kw):
    """palet; x ≤ x1 ve y ≥ y0 bölgesi (B köşesi yakın planı), kesit yüzleri kapalı kutular."""
    out = []
    for a in M.palet(**kw):
        lo, hi = a.sinir()
        if (x1 is not None and lo[0] >= x1) or (y0 is not None and hi[1] <= y0):
            continue
        xa, xb = lo[0], hi[0] if x1 is None else min(hi[0], x1)
        ya, yb = (lo[1] if y0 is None else max(lo[1], y0)), hi[1]
        out.append(AG.kutu(xa, xb, ya, yb, lo[2], hi[2], h, a.ad, a.renk))
    return out


# ------------------------------------------------------------------ kontroller
def kontroller():
    r = {"cakisma_acik": {}, "katli_A_B": {}, "kutle": {}, "tolerans_zinciri": {}}
    B = DB.gruplar()
    for k in range(7):
        H = M.H_kademe(k); ib = ic_boru_B(H, renkli=False); pp = AG.birlestir(pim_B()[:3])
        for ad in ("SD-DK-01", "SD-AY-01", "SD-PM-02", "SD-BK-02 X-1", "SD-BK-02 B-1"):
            r["cakisma_acik"][f"H{H:.0f} iç boru × {ad}"] = AG.girisim(ib, B[ad], 3000)[0]
        for ad, g in (("iç boru", ib), ("SD-DK-01", B["SD-DK-01"]), ("SD-PM-02", B["SD-PM-02"])):
            r["cakisma_acik"][f"H{H:.0f} pim × {ad}"] = AG.girisim(pp, g, 3000)[0]
    for ad in ("SD-BK-02 X-1", "SD-BK-02 X-2", "SD-BK-02 B-1", "SD-BK-02 B-2", "SD-AY-01", "SD-PM-02"):
        r["cakisma_acik"][f"{ad} × dış boru"] = AG.girisim(B[ad], B["SD-DK-01"], 2000)[0]
    # açık konum: B dış yüzleri palet dış yüzleriyle aynı düzlemde mi, palet içine giriyor mu
    lo, hi = DB.ag().sinir()
    r["acik_konum"] = {"B grubu sınır kutusu min": [round(float(v), 1) for v in lo],
                       "max": [round(float(v), 1) for v in hi],
                       "x = 0 ve y = 800 dış yüz çıkıntısı (mm)": [round(float(-lo[0]), 2), round(float(hi[1] - YB), 2)],
                       "taban plakası palet köşe takozu üstünde": bool(hi[1] <= YB and lo[0] >= 0)}
    # katlı: B, A'ya kayar. Kulak uçları karşılıklı (A: y 60–100, B: yB−100…yB−60). İç borular H1000.
    A = M.sd_da_00()
    H0 = M.H_kademe(0)
    tumA = list(A.values()) + [M.ic_boru(H0, False)] + M.pim()[:3]
    for yB in (130.0, 160.0, 200.0, 210.0, 225.0):
        Bk = DB.gruplar(yB); tumB = list(Bk.values()) + [ic_boru_B(H0, yB, False)] + pim_B(yB)[:3]
        n = 0; detay = {}
        for ga in tumA:
            for gb in tumB:
                k_, _ = AG.girisim(ga, gb, 800)
                if k_:
                    detay[f"{ga.ad} × {gb.ad}"] = k_; n += k_
        g = AG.birlestir(tumA + tumB + M.pim()[3:] + pim_B(yB)[3:]); lo, hi = g.sinir(); d = hi - lo   # halka dahil zarf
        r["katli_A_B"][f"yB {yB:.0f}"] = {"A–B dış boru yüz arası (mm)": yB - 120, "çakışma örnek": n,
                                          "çakışan çiftler": detay,
                                          "kulak uçları arası (mm)": yB - 200,
                                          "zarf x×y×z (mm)": [round(float(v), 1) for v in d],
                                          "hacim (L)": round(float(np.prod(d)) / 1e6, 1)}
    # kütle
    m = DB.kutleler()
    r["kutle"] = {"kalemler_kg": {k: round(v, 4) for k, v in m.items()}, "SD-DB-00_kg": round(sum(m.values()), 3),
                  "SD-DA-00_kg (karşılaştırma)": round(sum(AG.hacim(v) for v in A.values()) * P.RHO, 3),
                  "fark_A−B_kg (L kılıf)": round((sum(AG.hacim(v) for v in A.values()) * P.RHO) - sum(m.values()), 3),
                  "BOM_B_kg": 3.845, "BOM_not": "BOM (analiz/sonuclar/bom_V2.csv): dış boru 3,455 + plaka 0,19 + kulak payı 0,20 (TAHMİN; BOM 'braket/kulak' 0,50 kg ünite toplamı ayrıntısız); yay gövdesi BOM'da yok"}
    r["kutle"]["fark_yuzde"] = round((r["kutle"]["SD-DB-00_kg"] - 3.845) / 3.845 * 100, 1)
    # tolerans zinciri (A ile aynı parçalar; I-01, I-02)
    r["tolerans_zinciri"] = {"teleskop_cap_boslugu_nom/min/max": [1.0, 0.1, 1.9],
                             "pim_delik_cap_boslugu_min/max": [0.5, 0.81],
                             "not": "SD-DK-01/02, SD-PM-01 A ile ortak → A zinciri (cakisma_ve_tolerans.json) aynen geçerli",
                             "B'ye özgü": "kulak konumu ±0,5 (z) — X çapraz boyu ayarlanabilir teleskop, I-09 ile toplanır; A–B eksen arası 740 ±2 palet toleransı (TAHMİN)"}
    return r


# ------------------------------------------------------------------ renderler
def renderler():
    import render as R
    B = DB.gruplar(); grp = list(B.values())
    H = M.H_kademe(0)
    ib = ic_boru_B(H); pp = pim_B()
    # 1) izometrik — palet köşesinde (x = 0, y = 800), −y yüzü (A'ya bakan, X kulağı) ve +x yüzü (bacak kulağı, yay gövdesi) görünür
    pal = palet_kes(x1=320, y0=540)
    R.sahne(pal + grp + pp + [ib], os.path.join(CIKTI, "SD-DB-00_izometrik.png"), elev=20, azim=-35,
            sinir=((-40, 540, -150), (320, 840, 1075)), zoom=1.12,
            baslik="SD-DB-00 B dikmesi kaynaklı grubu — izometrik, köşe (0, 800), H1000",
            alt_yazi=ALT, boyut=(8.3, 11.0),
            etiketler=[("1  SD-DK-01 dış boru □60×60×2,0 L950 (A ile ortak)", (60, 770, 620), (25, 0)),
                       ("2  SD-AY-01 taban plakası 100×80×3 (ortak)", (95, 725, 3), (40, -20)),
                       ("3  SD-BK-02 X kulağı −y yüzünde (A'ya bakar), z = 100", (30, 700, 100), (-30, 25)),
                       ("3  SD-BK-02 bacak kulağı +x yüzünde, z = 150", (100, 742, 150), (40, 10)),
                       ("4  SD-PM-02 yay gövdesi Ø28", (110, 770, 922), (35, 15)),
                       ("SD-PM-01 pim Ø14, halka Ø30", (190, 770, 900), (30, -20)),
                       ("SD-DK-02 iç boru (H1000, beyaz bant)", (30, 742, 995), (-25, 10)),
                       ("L kılıf YOK (B katlanırken −y'ye kayar)", (0, 800, 300), (-25, -10)),
                       ("alt palet üst tahta (z = 0)", (250, 700, 0), (20, -30))],
            olcek=((250, 800, 450), 100, "z", "100 mm (düşey)"))
    # 2) Detay F — ayak ve kulaklar (B'ye özgü bölge), A'ya bakan yüz
    R.sahne(palet_kes(x1=210, y0=590) + grp, os.path.join(CIKTI, "SD-DB-00_detay_ayak.png"), elev=24, azim=-30,
            kirp=((-60, 570, -150), (230, 860, 260)), sinir=((-20, 610, -150), (170, 810, 260)), zoom=1.1,
            baslik="Detay F — B ayağı: taban plakası köşe takozunda, L kılıf yok, X kulağı A'ya (−y) bakar",
            alt_yazi=ALT, boyut=(11.7, 8.3),
            etiketler=[("SD-BK-02 X kulağı ×2: plaka x = 0–4 / 56–60, iç açıklık 52, Ø10,5", (2, 712, 96), (-40, 40)),
                       ("alt kenarlar 1,5×45° pah (y = 720 / 800, kayma yönü)", (50, 720, 0.5), (-60, -40)),
                       ("SD-BK-02 bacak kulağı ×2: y = 740–744 / 796–800", (100, 742, 150), (60, 30)),
                       ("SD-AY-01 taban plakası y 720–800, Ø8 drenaj", (95, 725, 3), (50, -30)),
                       ("dış yüzler palet yüzleriyle aynı düzlemde (x = 0, y = 800)", (0, 800, 200), (-30, 0)),
                       ("köşe takozu 145×100×78", (100, 800, -90), (40, -10)),
                       ("üst tahta 145×22", (180, 650, -11), (30, -25))],
            olcek=((150, 600, 0), 100, "x", "100 mm"))
    # 3) Detay G — pim bölgesi y = 770 yarım kesiti (kademe kilidi, A ile aynı arayüz; B konumunda)
    kap = [ayna(a) for a in M.kesit_kapaklari(H)]
    R.sahne(grp + pp[:3] + [ib] + kap, os.path.join(CIKTI, "SD-DB-00_detay_pim.png"), elev=16, azim=105,
            kirp=((-40, 700, 862), (240, 770.01, 955)), sinir=((-25, 739, 865), (235, 785, 952)), zoom=1.2,
            kirpma_disi=pp[3:],
            baslik="Detay G — B kademe kilidi: y = 770 düzleminde yarım kesit (H1000; kesit yüzleri kırmızı)",
            alt_yazi=ALT + " · teleskop boşluğu 0,5/taraf nominal; pim Ø14 h11 / delik Ø14,5 +0,2/0", boyut=(11.7, 7.0),
            etiketler=[("SD-DK-01 dış boru, et 2,0 (x = 0…2)", (1, 770, 940), (-60, 70)),
                       ("SD-DK-02 iç boru, et 2,0", (56.5, 770, 944), (-30, 60)),
                       ("SD-PM-01 pim Ø14 h11 — uç x = 0'da gömme (çıkıntı 0)", (5, 770, 902), (-40, -110)),
                       ("delik Ø14,5 +0,2/0, z = 908 (4 duvar)", (58.5, 770, 916), (-10, 70)),
                       ("SD-PM-02 yay gövdesi Ø28×2,5 L87, kaynaklı", (110, 770, 894), (10, -45)),
                       ("halka Ø30, çekme +x, strok 62", (180, 770, 925), (60, 90))])
    # 4) Kapalı (katlı) A–B — üstten yakın plan ve izometrik: kayma yönü, kulak uçları arası
    yK = 225.0
    A = M.sd_da_00(); Bk = DB.gruplar(yK)
    sahne = list(A.values()) + [M.ic_boru(H)] + M.pim() + list(Bk.values()) + [ic_boru_B(H, yK)] + pim_B(yK)
    R.sahne(sahne, os.path.join(CIKTI, "SD-DB-00_katli_A-B.png"), elev=22, azim=-40,
            kirp=((-60, -60, -10), (260, 300, 260)), sinir=((-20, -20, 0), (210, 250, 240)), zoom=1.05,
            baslik="Kapalı konum (dikmeler): B, A'ya y boyunca kaydı — X kulak uçları arası 25 mm (a1.2 yerleşimi)",
            alt_yazi="TASLAK düzeyi bağlam: kollar/X/bacak yok · yB = 225 (A–B yüz arası 105) · " + ALT, boyut=(11.7, 8.3),
            etiketler=[("SD-DA-00 (A, L kılıflı)", (0, 30, 230), (-40, 10)),
                       ("SD-DB-00 (B), −y'ye kaydı", (0, yK - 30, 230), (-40, 20)),
                       ("A X kulağı (+y)", (30, 100, 100), (-50, -30)),
                       ("B X kulağı (−y)", (30, yK - 100, 100), (40, 40))],
            olcu3d=[((60, 100, 122), (60, yK - 100, 122), "25", (0, 0, 0)),
                    ((60, 60, 20), (60, yK - 60, 20), "105 (yüz arası)", (0, 0, 0))],
            olcek=((210, 0, 40), 100, "y", "100 mm"))
    # 5) Bağlam: tam palet H1750, A ve B (ünite 1), B vurgulu
    H7 = M.H_kademe(6)
    sahne = M.palet() + list(M.sd_da_00().values()) + [M.ic_boru(H7)] + M.pim() + grp + [ic_boru_B(H7)] + pim_B()
    R.sahne(sahne, os.path.join(CIKTI, "SD-DB-00_baglam_H1750.png"), elev=24, azim=-62,
            sinir=((-60, -60, -160), (1220, 860, 1780)), zoom=1.0, boyut=(11.7, 8.3),
            baslik="SD-DB-00 B dikmesi — EUR palet (EN 13698-1) köşesinde (x = 0, y = 800), açık en yüksek H = 1750",
            alt_yazi="Ünite 1: A (0, 0) ve B (0, 800); kollar/X modellenmedi · " + ALT,
            etiketler=[("SD-DB-00 B dikmesi (x = 0, y = 800)", (0, 770, 700), (-30, 30)),
                       ("SD-DA-00 A dikmesi (x = 0, y = 0)", (0, 30, 700), (-30, -10)),
                       ("iç boru H1750: pim 7. kademede (siyah bant dış boru içinde)", (0, 770, 1600), (30, 20)),
                       ("EUR palet 1200×800×144", (800, 0, -70), (20, -30))],
            olcek=((0, -120, -144), 500, "x", "500 mm"))


def _ana():
    AG.stl_yaz(DB.ag(), os.path.join(STL, "SD-DB-00.stl"), "SD-DB-00")
    r = kontroller()
    with open(os.path.join(CIKTI, "SD-DB-00_cakisma.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in r.items() if k != "cakisma_acik"}, ensure_ascii=False, indent=1))
    print("açık konum çakışma toplamı:", sum(r["cakisma_acik"].values()), "/", len(r["cakisma_acik"]), "çift")
    if "--render" in sys.argv:
        renderler()


if __name__ == "__main__":
    _ana()
