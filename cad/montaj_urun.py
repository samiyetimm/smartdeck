"""SmartDeck ürün montajı (TASLAK) — iki ünite + 2 yatay kol + 4 bacak + 4 X kolu + 4 dikme + 4 başlık + pençeler,
alt ve üst EUR palet. Pozlar: açık H1750, açık H1000, kurulum anı (H1000, üst palet 300 mm yukarıda iniyor), katlı (tek ünite).
Çakışma kontrolü (cakisma_urun.json), katlı zarf (L, en uzun boy) ve ünite kütlesi (CAD kalemleri + BOM kalanları).
Kaynak: Kerem KARAR a1.9 (2026-12-04), genel-yapi.md §4. STEP YOK (numpy katı ağ).
Çalıştır: python3 cad/montaj_urun.py [--render]"""
import os, sys, json
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
import render as RN
from _ortak import yukle, CIKTI
import montaj as M
import montaj_X as MX
import _kol as K

AY2 = yukle("SD-AY-02")
ALT = "Ürün montajı TASLAK · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-04 · Kerem KARAR a1.9 · denetim bekliyor"
if P.PAKET == "B":
    ALT = ("Ürün montajı · paket B (K-34…K-42) · TASLAK — v0 dondurma adayı · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-07 · "
           "Deniz/Kerem kontrolü bekliyor · denetim bekliyor")
elif P.SET_REV == "D":
    ALT = "Ürün montajı TASLAK · rev D (K-26/28/29) · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-06 · denetim bekliyor"
KUL_X = P.DK1_B + 22.0     # 92: bacak/kol pim x (A köşesi yerel)


def _ayna_y(a, yB):
    b = a.kopya(); b.V = b.V.copy(); b.V[:, 1] = yB - b.V[:, 1]; b.T = b.T[:, ::-1].copy(); return b


def _rot180(a):
    """Ünite 2: z ekseni etrafında (600, 400) çevresinde 180°."""
    b = a.kopya(); b.V = b.V.copy(); b.V[:, 0] = P.PALET_L - b.V[:, 0]; b.V[:, 1] = P.PALET_W - b.V[:, 1]; return b


def penceler(yB):
    pg = AY2.gruplar()
    out = {f"A {k}": v for k, v in pg.items()}
    out.update({f"B {k}": _ayna_y(v, yB) for k, v in pg.items()})
    return out


def kol_acik(Hn, y):
    p = K.yatay_kol(P.KL_PIM_ARA)
    z = Hn + P.DK3_KOL_PIM_Z
    return K.yerlestir(p, (KUL_X, y, z), (P.PALET_L - KUL_X, y, z), 0.0, np.array([0, 0, 1.0]))[0]


def bacak_acik(Hn, y, durum, uc="A"):
    p, d = K.bacak(durum, "A")
    P0 = np.array([KUL_X, y, P.Z_KULAK_BACAK]); P1 = np.array([P.KL_DUGUM_X, y, Hn - 57.0])
    g, cf = K.yerlestir(p, P0, P1, P.BK1_KACIK, np.array([1.0, 0, 0]))
    return g


def unite(poz):
    """Ünite 1 grupları (global). poz: 'H1000' | 'H1750' | 'katlı'."""
    g = MX.unite_kisa(poz)
    H, yB = MX.POZ[poz]
    Hn = M.H_kademe(0) if H == 1000.0 else M.H_kademe(6)
    g["pençe"] = penceler(yB)
    if poz != "katlı":
        g["yatay kol"] = kol_acik(Hn, P.DK1_B / 2)                          # A1 → B2, y 35
        g["bacak A"] = bacak_acik(Hn, P.DK1_B / 2, poz)                     # A1 altı → kol 1 düğümü
        g["bacak B"] = bacak_acik(Hn, P.PALET_W - P.DK1_B / 2, poz)         # B1 altı → kol 2 düğümü (y 765)
    else:
        pA, _ = K.bacak("katlı", "A"); pB, _ = K.bacak("katlı", "A")
        g["bacak A"] = K.yerlestir(pA, (KUL_X, P.DK1_B / 2, P.Z_KULAK_BACAK),
                                   (KUL_X + P.BK1_KACIK, P.DK1_B / 2, P.Z_KULAK_BACAK + P.BC_KATLI), P.BK1_KACIK, np.array([1.0, 0, 0]))[0]
        yb = yB - P.DK1_B / 2
        g["bacak B"] = K.yerlestir(pB, (KUL_X, yb, P.Z_KULAK_BACAK), (KUL_X + P.BK1_KACIK, yb, P.Z_KULAK_BACAK + P.BC_KATLI),
                                   P.BK1_KACIK, np.array([1.0, 0, 0]))[0]
        # kol kısaltılmış (620), park: x 146 (X uç pimi x_max 122 + 4 + 20), y 120, dikey
        pk = K.yatay_kol(P.KL_KATLI)
        g["yatay kol"] = K.yerlestir(pk, (146.0, 120.0, 170.0), (146.0, 120.0, 170.0 + P.KL_KATLI), 0.0,
                                     np.array([-1.0, 0, 0]))[0]   # düğüm plakaları +x'e (X kol-2'den uzağa)
    return g


def urun(poz):
    g1 = unite(poz)
    g2 = {k + " (ü2)": {kk: _rot180(v) for kk, v in d.items()} for k, d in g1.items()}
    return {**{k + " (ü1)": d for k, d in g1.items()}, **g2}


def _b(d):
    return AG.birlestir(list(d.values()))


def _g(a, b, n=1500):
    return int(AG.girisim(a, b, n)[0]) if AG.kesisim_kutu(a, b) else 0


ESLESEN = [  # bilinçli temas/geçme: pim deliğinden geçen pim, çatal içindeki uç (delikli ağ) — yine sayılır, ayrı raporlanır
    ("SD-PM-10", "SD-BK-03-2"), ("SD-PM-10", "SD-DK-03-8"), ("SD-PM-10", "SD-BK-05")]


def kontroller():
    r = {"aciklama": "Grup çiftleri arasında sınır kutusu süzgeci + AG.girisim (1500 nokta). Kol/bacak/X/başlık/dikme/pençe. "
                     "Katlı: tek ünite, tüm grup çiftleri. TASLAK: kol uç pimleri ve düğüm pimi modellenmedi.",
         "cakisma": {}, "zarf": {}}
    c = r["cakisma"]
    for poz in ("H1000", "H1750"):
        g = urun(poz)
        hedef = [k for k in g if k.startswith(("yatay kol", "bacak"))]
        for ka in hedef:
            for kb in g:
                if kb == ka or (kb in hedef and kb < ka):
                    continue
                for na, a in g[ka].items():
                    for nb, b in g[kb].items():
                        v = _g(a, b)
                        if v:
                            c[f"{poz} {ka}/{na} × {kb}/{nb}"] = v
    # kurulum anı (paket B 2026-12-07): üst palet iniyor (300) ve oturuyor (0,5 mm yukarıda) — hiçbir parça kapak üstünü geçmemeli
    for poz in ("H1000", "H1750"):
        g = urun(poz); H = MX.POZ[poz][0]
        for ek in (300.0, 0.5):
            up = M.palet(z_ust=H + P.DK3_KAPAK_T + P.PALET_H + ek)
            for t in up:
                for ka, d in g.items():
                    for na, a in d.items():
                        v = _g(a, t)
                        if v:
                            c[f"kurulum {poz} üst palet +{ek:g} {t.ad} × {ka}/{na}"] = v
            r.setdefault("kurulum_kontrol", []).append(f"{poz} üst palet alt yüzü kapak +{ek:g} mm")
    g = unite("katlı")
    ks = list(g)
    for i, ka in enumerate(ks):
        for kb in ks[i + 1:]:
            if "pençe" in (ka, kb):
                continue   # pençe katlı konumu SD-AY-03 ile tanımlanacak (açık madde) — çakışmadan hariç
            A_, B_ = _b(g[ka]), _b(g[kb])
            if not AG.kesisim_kutu(A_, B_):
                continue
            for na, a in g[ka].items():
                for nb, b in g[kb].items():
                    v = _g(a, b)
                    if v:
                        c[f"katlı {ka}/{na} × {kb}/{nb}"] = v
    V = np.vstack([v.V for d in g.values() for v in d.values()])
    lo, hi = V.min(0), V.max(0); dd = hi - lo
    r["zarf"]["katlı tek ünite (pençe dahil)"] = {"min": [round(float(x), 1) for x in lo], "max": [round(float(x), 1) for x in hi],
                                                  "boyut_mm": [round(float(x), 1) for x in dd],
                                                  "hacim_L": round(float(np.prod(dd)) / 1e6, 1), "en_uzun_mm": round(float(dd.max()), 1)}
    V2 = np.vstack([v.V for k, d in g.items() if k != "pençe" for v in d.values()])
    lo2, hi2 = V2.min(0), V2.max(0); d2 = hi2 - lo2
    r["zarf"]["katlı tek ünite (pençe hariç)"] = {"boyut_mm": [round(float(x), 1) for x in d2],
                                                  "hacim_L": round(float(np.prod(d2)) / 1e6, 1), "en_uzun_mm": round(float(d2.max()), 1)}
    # kütle
    kg = {k: round(sum(AG.hacim(v) for v in d.values()) * P.RHO, 3) for k, d in unite("H1000").items()}
    r["kutle_unite_kg"] = kg
    r["toplam_girisim"] = int(sum(c.values()))
    with open(os.path.join(CIKTI, "cakisma_urun.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print("toplam girişim", r["toplam_girisim"], "kayıt", len(c))
    for k, v in list(c.items())[:40]:
        print("  ", k, v)
    print(json.dumps(r["zarf"], ensure_ascii=False))
    print(kg, round(sum(kg.values()), 2))
    return r


def renderler():
    pal = M.palet()
    for poz, ek, el, az in (("H1750", 0.0, 20, -52), ("H1000", 0.0, 20, -52), ("kurulum", 300.0, 18, -52)):
        pz = "H1000" if poz == "kurulum" else poz
        g = urun(pz); H = MX.POZ[pz][0]
        ag_ = [v for d in g.values() for v in d.values()]
        up = M.palet(z_ust=H + P.DK3_KAPAK_T + P.PALET_H + ek)
        RN.sahne(pal + up + ag_, os.path.join(CIKTI, f"SD-URUN_{poz}_TASLAK.png"), elev=el, azim=az,
                 baslik=("SmartDeck ürün montajı — " + ({"H1750": "açık en yüksek H1750", "H1000": "açık en alçak H1000",
                                                          "kurulum": "kurulum anı: H1000, ikinci palet iniyor (300 mm)"}[poz])
                         + " — TASLAK"),
                 alt_yazi=ALT, dpi=160,
                 etiketler=[("ünite 1 (A1 köşesi)", (35, 35, 300), (-60, 20)),
                            ("ünite 2 (180° döndürülmüş)", (1165, 765, 300), (40, 30)),
                            ("yatay kol □40/35×1,5 (pimli, sökülebilir)", (900, 35, H - 17), (20, -40)),
                            ("bacak □50/44/38×2,5 → kol düğümü x 600", (400, 35, H * 0.55), (-80, -40)),
                            ("X çaprazı (kısa uç)", (60, 400, H * 0.5), (-70, 10))],
                 olcek=((0, -100, 0), 500.0, "x", "500 mm"))
    g = unite("katlı"); ag_ = [v for d in g.values() for v in d.values()]
    RN.sahne(pal + ag_, os.path.join(CIKTI, "SD-URUN_katli_TASLAK.png"), elev=22, azim=-40,
             sinir=((-60, -60, -80), (400, 400, 1100)),
             baslik="Ünite katlı (H1000, B y 210'da, X pimli, bacaklar yukarı, kol kısaltılmış park) — TASLAK", alt_yazi=ALT,
             etiketler=[("bacak A (katlı, tepe z 862)", (100, 35, 700), (60, 20)),
                        ("yatay kol (620, park x 146)", (146, 120, 600), (60, -10)),
                        ("başlık duvarı z 1063 (en uzun)", (-8, 30, 1063), (-60, 20)),
                        ("pençe z −54", (-4, 120, -40), (-60, -20))],
             olcek=((250, -40, -60), 200.0, "y", "200 mm"))


if __name__ == "__main__":
    kontroller()
    if "--render" in sys.argv:
        renderler()
