"""Yatay kol takımı (SD-KL-01 + SD-KL-02 + pimler) ve bacak takımı (SD-KL-11/12/13 + pimler) iç çakışma kontrolü,
teleskop boşluğu / tolerans zinciri ve gölgeli renderler (izometrik + yakın plan). Yedek yol, STEP YOK.
Çalıştır: python3 cad/montaj_KL.py [--render] → cad/cikti/V2/revB/cakisma_KL.json (+ PNG)"""
import os, sys, json
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
import render as RN
from _ortak import CIKTI
import _kol as K
import _teleskop as TL


def _g(a, b, n=3000):
    return int(AG.girisim(a, b, n)[0]) if AG.kesisim_kutu(a, b) else 0


def ic_cakisma(p):
    ks = list(p); out = {}
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            v = _g(p[a], p[b])
            if v:
                out[f"{a} × {b}"] = v
    return out


def zincir_kol():
    """Kol teleskop: dış □40×1,5 iç 37 ↔ iç □35 → çap boşluğu 2,0 nominal; EN 10305-5 ±0,25 (TAHMİN) ve Z275 0,019/yüz."""
    di = P.KL_B0 - 2 * P.KL_T; do = P.KL_B0 - P.KL_ADIM
    t_b, z = 0.25, 0.019 * 2
    r = {"dis_ic_nom": di, "ic_dis_nom": do, "cap_boslugu_nom": round(di - do, 3),
         "cap_boslugu_min": round((di - 2 * t_b - 2 * 0.1 * P.KL_T) - (do + t_b) - 2 * z, 3),
         "cap_boslugu_max": round((di + 2 * t_b + 2 * 0.1 * P.KL_T) - (do - t_b), 3),
         "not": "dış ölçü ±0,25, t ±%10, Z275 iki yüz; kilit pimi Ø10 h11 / delik Ø10,5 +0,2/0 → 0,5…0,79",
         "bindirme_acik": P.KL_L[0] - (P.KL_PIM_ARA - P.KL_L[1]),
         "bindirme_katli": P.KL_L[0] - (P.KL_KATLI - P.KL_L[1]),
         "kovan_dis_boru_boslugu_katli": round((P.KL_KATLI - P.KL_B0 / 2 - 30.0) - P.KL_L[0], 1)}
    return r


def zincir_bacak():
    out = {}
    for k, v in K.bacak_delikler().items():
        out[k] = {x: v[x] for x in ("L", "b2", "k1_delik", "k3_delik", "bindirme12", "bindirme23", "k3_alt_ust_pim1")}
    return out


def kontroller():
    r = {"aciklama": "Takım içi parça çiftleri: sınır kutusu süzgeci + AG.girisim (3000 nokta). Pim–delik geçmeleri dahil.",
         "kol": {}, "bacak": {}}
    r["kol"]["açık L1016"] = ic_cakisma(K.yatay_kol(P.KL_PIM_ARA))
    r["kol"]["katlı L645"] = ic_cakisma(K.yatay_kol(P.KL_KATLI))
    for d in K.bacak_delikler():
        r["bacak"][d] = ic_cakisma(K.bacak(d, "A")[0])
    r["toplam_girisim"] = int(sum(sum(x.values()) for g in (r["kol"], r["bacak"]) for x in g.values()))
    r["zincir_kol"] = zincir_kol(); r["zincir_bacak"] = zincir_bacak()
    kg = lambda p: round(sum(AG.hacim(v) for v in p.values()) * P.RHO, 3)
    r["kutle_kg"] = {"SD-KL-01": kg(K.kl01()), "SD-KL-02": kg(K.kl02()), "SD-KL-11": kg(K.kl11()), "SD-KL-12": kg(K.kl12()),
                     "SD-KL-13": kg(K.kl13()), "kol takımı (4 pimle)": kg(K.yatay_kol(P.KL_PIM_ARA)),
                     "bacak takımı H1000 (2 pimle)": kg(K.bacak("H1000")[0])}
    with open(os.path.join(CIKTI, "cakisma_KL.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print("toplam girişim", r["toplam_girisim"]); print(json.dumps(r["kol"], ensure_ascii=False))
    print({k: v for k, v in r["bacak"].items() if v}); print(r["zincir_kol"]); print(r["kutle_kg"])
    return r


ALT = "Yedek yol · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-05 · Kerem KARAR a1.9-6/7 · kontrol: Kerem bekliyor · denetim bekliyor"


def renderler(sadece=None):
    import montaj as M
    import montaj_urun as MU
    pal = M.palet()
    # 1) kol takımı izometrik (yerel, yatay yatırılmış: s → x)
    R = np.array([[0, 0, 1.0], [1.0, 0, 0], [0, 1.0, 0]])   # (a, n, s) → (x = s, y = a, z = n)
    yat = lambda d: [AG.Ag(v.V @ R.T, v.T, v.ad, v.renk) if v.yuz_renk is None else _yr(v, R) for v in d.values()]
    pk = K.yatay_kol(P.KL_PIM_ARA)
    RN.sahne(yat(pk), os.path.join(CIKTI, "SD-KL-00_kol_izometrik.png"), elev=24, azim=-62,
             baslik="Yatay kol takımı SD-KL-01 + SD-KL-02 (açık, pim–pim 1016) — gölgeli katı model", alt_yazi=ALT, dpi=170,
             etiketler=[("SD-KL-01 dış □40×1,5", (300, 0, 20), (-30, 40)), ("SD-KL-02 iç □35×1,5", (800, 0, 18), (10, 40)),
                        ("SD-PM-10 kilit pimi (s 550)", (550, 26, 0), (20, 30)),
                        ("SD-KL-01-3 düğüm plakaları (iç 18)", (508, 13, -50), (-40, -40)),
                        ("SD-KL-02-2 uç kovanı □40×2,5", (980, 20, 0), (10, -40)),
                        ("pim A (başlık kol kulağı)", (0, 30, 0), (-40, 30)), ("pim B", (1016, 30, 0), (10, 30))],
             olcek=((0, -60, -60), 200.0, "x", "200 mm"))
    # 2) yakın plan: düğüm (H1000 ürün montajında, kol + iki bacak dili + pim), yarım kesit y < 35
    g = MU.urun("H1000"); H = 1000.0
    ag_ = [v for k, d in g.items() for v in d.values()]
    lo, hi = (520, 27.0, H - 140), (680, 90.0, H + 20)
    RN.sahne(ag_, os.path.join(CIKTI, "SD-KL_detay_dugum.png"), elev=12, azim=-70, kirp=(lo, hi), sinir=((520, -10, H - 140), (680, 90, H + 20)),
             baslik="Detay: kol düğümü x 600 — 2× SD-KL-01-3 (iç 18), iki bacak dili t8 (±5 kaçık), SD-PM-10 Ø10 (ön plaka kaldırıldı, y > 27)",
             alt_yazi=ALT, dpi=170,
             etiketler=[("SD-KL-01-3 arka plaka (t4, R20)", (585, 46, H - 75), (-60, 30)), ("dil SD-KL-13-3 t8 (ü1, −5)", (590, 28, H - 70), (-80, -30)),
                        ("SD-PM-10 düğüm pimi Ø10 L32", (600, 35, H - 57), (40, 20)),
                        ("SD-KL-01 □40×1,5", (640, 30, H - 17), (30, 30))],
             olcek=((530, 0, H - 135), 50.0, "x", "50 mm"))
    # 3) bacak takımı H1750 (yerel, s → z dikey yatırılmış değil) + detay dil/kademe pimi
    pb, d = K.bacak("H1750")
    R2 = np.array([[1.0, 0, 0], [0, 1.0, 0], [0, 0, 1.0]])
    RN.sahne(yat(pb), os.path.join(CIKTI, "SD-KL-10_bacak_izometrik.png"), elev=24, azim=-62,
             baslik=f"Bacak takımı SD-KL-11/12/13 — H1750 (L_B {d['L']:.1f}), RAL 9005 bantlı pimler", alt_yazi=ALT, dpi=170,
             etiketler=[("SD-KL-11 □50×2,5 + kaçık burç", (200, 0, 25), (60, 70)), ("SD-KL-12 □44×2,5", (800, 0, 22), (0, 40)),
                        ("SD-KL-13 □38×2,5", (1300, 0, 19), (0, 40)), ("SD-KL-13-3 dil t8 (−5)", (d["L"], -5, 0), (20, 30)),
                        ("SD-PM-10 kademe pimleri (baş +n)", (d["b2"] + 40, 0, 30), (-20, 50))],
             olcek=((0, -60, -60), 200.0, "x", "200 mm"))
    sL = d["L"]
    pu = {k: v for k, v in pb.items()}
    yy = yat(pu)
    lo, hi = (sL - 130, -30, -30), (sL + 20, 0.0, 30)
    RN.sahne(yy, os.path.join(CIKTI, "SD-KL-13_detay_dil.png"), elev=18, azim=-50, kirp=(lo, hi), sinir=(lo, (sL + 20, 30, 30)),
             baslik="Detay: SD-KL-13 üst ucu — uç plakası t3, dil t8 × b28 R14 Ø10,5 e1 16, a'da −5 kaçık (yarım kesit a 0)",
             alt_yazi=ALT, dpi=170,
             etiketler=[("SD-KL-13-3 dil t8", (sL, -1, 12), (20, 30)), ("SD-KL-13-2 uç plakası t3", (sL - 70, -10, 19), (-40, 40)),
                        ("□38×2,5", (sL - 110, -19, 0), (-40, -30))],
             olcek=((sL - 125, -28, -28), 20.0, "x", "20 mm"))
    sp = d["b2"] + P.XC_E_SABIT
    lo, hi = (sp - 60, -30, -30), (sp + 60, 0.0, 40)
    RN.sahne(yy, os.path.join(CIKTI, "SD-KL_detay_kademe_pim.png"), elev=16, azim=-55, kirp=(lo, hi), sinir=(lo, (sp + 60, 30, 40)),
             baslik="Detay: bacak pim 1 (H1750) — □50 / □44 boşluk 0,5/taraf, SD-PM-10 Ø10, RAL 9005 bandı (yarım kesit a 0)",
             alt_yazi=ALT, dpi=170, etiketler=[("SD-PM-10 Ø10 (baş +n)", (sp, 0, 30), (30, 20)),
                                               ("SD-KL-11 □50×2,5", (sp - 40, -25, 0), (-40, -30)),
                                               ("SD-KL-12 □44×2,5", (sp + 40, -22, 0), (20, -30))],
             olcek=((sp - 55, -28, -28), 20.0, "x", "20 mm"))


def _yr(v, R):
    a = AG.Ag(v.V @ R.T, v.T, v.ad, v.renk); a.yuz_renk = v.yuz_renk; return a


if __name__ == "__main__":
    kontroller()
    if "--render" in sys.argv:
        renderler()
