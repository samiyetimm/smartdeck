"""SmartDeck dikme rev B montajı (yedek yol, STEP YOK) — SD-DA-00 rev B, SD-DB-00 rev B, iç boru, Ø16 pim, EUR palet.
Rev B (2026-12-02): dikme □70×2 / □65×2, manşonlu kulaklar SD-BK-03/04 (L 73×73×3, z 10–190), X alt pim z 50,
bacak pim z 150, B'de kaçık kutu çatal SD-BK-05 (X kol-2), pim Ø16. Kaynak: Kerem KARAR (ofis 2026-12-02), kararlar 2026-12-01.
Koordinat: ünite 1, A köşesi x = 0, y = 0; z = 0 alt palet üst tahta yüzü. B köşesi y = 800 (açık).
Çalıştır: python3 cad/montaj_revB.py [--render]  -> cad/cikti/V2/revB/
"""
import os, sys, json
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
assert P.DIKME_REV == "B", "montaj_revB yalnız SD_DIKME_REV=B ile"
import ag as AG
from _ortak import yukle, CIKTI, STL
import montaj as M

DK1 = yukle("SD-DK-01"); DA1 = yukle("SD-DA-01"); AY1 = yukle("SD-AY-01"); PM1 = yukle("SD-PM-01")
BK3 = yukle("SD-BK-03"); BK4 = yukle("SD-BK-04"); BK5 = yukle("SD-BK-05")
Z0, Z_PIM, Y_PIM = M.Z0, M.Z_PIM, M.Y_PIM
H_kademe = M.H_kademe
ALT = "SD-DA-00 rev B · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-02 · kontrol bekliyor · denetim bekliyor"


def _govde():
    return {("SD-PM-02" + ("" if i == 0 else " kapak")): g.tasi((0, Y_PIM, Z_PIM)) for i, g in enumerate(PM1.ag_govde())}


def sd_da_00():
    """A dikmesi kaynaklı grup rev B, montaj koordinatında."""
    p = {"SD-DK-01": DK1.ag().tasi((0, 0, Z0)),
         "SD-DA-01": DA1.ag().tasi((-P.DA1_T, -P.DA1_T, 0.0)),
         "SD-AY-01": AY1.ag()}
    p.update(BK3.gruplar()); p.update(BK3.x_kulaklari()); p.update(_govde())
    return p


def _ayna(a, yB):
    b = a.kopya(); b.V = b.V.copy(); b.V[:, 1] = yB - b.V[:, 1]; b.T = b.T[:, ::-1].copy()
    return b


def sd_db_00(yB=P.PALET_W):
    """B dikmesi kaynaklı grup rev B: yerel A-benzeri kurulur (L kılıf yerine SD-BK-04, X çatalı yerine SD-BK-05), y aynası."""
    p = {"SD-DK-01": DK1.ag().tasi((0, 0, Z0)), "SD-AY-01": AY1.ag(),
         "SD-BK-04": BK4.ag().tasi((-P.BK3_T, -P.BK3_T, P.BK3_Z0))}
    p.update(BK3.gruplar()); p.update(BK5.gruplar()); p.update(_govde())
    return {k: _ayna(v, yB) for k, v in p.items()}


def ic_boru(H, yB=None, renkli=True):
    a = M.ic_boru(H, renkli)
    return a if yB is None else _ayna(a, yB)


def pim(cekili=0.0, yB=None):
    """[gövde, yaka, baş, halka, yay SD-PM-03]"""
    out = M.pim(cekili) + [PM1.ag_yay(cekili).tasi((0, Y_PIM, Z_PIM))]
    return out if yB is None else [_ayna(a, yB) for a in out]


# ------------------------------------------------------------------ kontroller
def teleskop(std):
    """Çap boşluğu (iç ölçü dış boru − dış ölçü iç boru), en kötü durum. std: EN 10219-2 ya da EN 10305-5."""
    if std == "EN 10219-2":
        tol = lambda b: max(0.01 * b, 0.5)        # dış ölçü b < 100: ±%1, en az ±0,5 (EN 10219-2 Tablo 3)
        kaynak = "EN 10219-2 Tablo 3: b ±%1 (≥ ±0,5), t ±%10 (t ≤ 5)"
    else:
        tol = lambda b: 0.25                      # TAHMİN (rev A ile aynı; tedarikçi teyidi)
        kaynak = "EN 10305-5 (TAHMİN ±0,25; t ±%10) — tedarikçi teyidi gerekli"
    B1, t1, B2 = P.DK1_B, P.DK1_T, P.DK2_B
    ID = (B1 - 2 * t1, (B1 - tol(B1)) - 2 * 1.1 * t1, (B1 + tol(B1)) - 2 * 0.9 * t1)
    OD = (B2, B2 - tol(B2), B2 + tol(B2))
    r = {"kaynak": kaynak, "dis_boru_ic_olcu_nom/min/max": [round(x, 2) for x in ID],
         "ic_boru_dis_olcu_nom/min/max": [round(x, 2) for x in OD],
         "cap_boslugu_nom": round(ID[0] - OD[0], 2), "cap_boslugu_min": round(ID[1] - OD[2], 2),
         "cap_boslugu_max": round(ID[2] - OD[1], 2)}
    # Z275 kaplama: 275 g/m² iki yüz toplamı / 7,14 g/cm³ ≈ 38,5 µm → ≈ 0,019 mm/yüz (EN 10346 nominal; TAHMİN dağılım)
    zn = 0.275 / 7.14 / 2
    r["Z275_kaplama_mm_yuz"] = round(zn, 3)
    r["cap_boslugu_min_kaplamali"] = round(r["cap_boslugu_min"] - 4 * zn, 2)   # dış borunun iç + iç borunun dış yüzü, iki taraf
    # doğrusallık: EN 10219-2 toplam 0,15 % L; EN 10305-5 özel sipariş ≤ 0,5 mm / 1000 (Kerem KARAR 2026-12-02, TAHMİN)
    fd = 0.0015 if std == "EN 10219-2" else 0.0005
    e1, e2 = fd * P.DK1_L, fd * P.DK2_L
    bind = {f"H{M.H_kademe(k):.0f}": round(Z0 + P.DK1_L - (M.H_kademe(k) - P.DK2_L), 0) for k in (0, 6)}
    r["dogrusallik_mm (dış / iç)"] = [round(e1, 2), round(e2, 2)]
    r["bindirme_mm"] = bind
    r["bindirmede_ok_mm (e·(Lb/L)², iki boru toplam)"] = {k: round(e1 * (v / P.DK1_L) ** 2 + e2 * (v / P.DK2_L) ** 2, 2)
                                                           for k, v in bind.items()}
    r["gecer"] = bool(r["cap_boslugu_min_kaplamali"] > 0 and r["cap_boslugu_max"] <= 1.9 + 1e-9)
    r["not"] = ("min > 0 (sıkışma yok) ve max ≤ δ_max 1,9 (şartname §13.8) gerekir" +
                ("" if r["gecer"] else " → GEÇMEZ"))
    return r


def _ciftler(d, n=1500):
    out = {}
    ks = list(d)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            a, b = d[ks[i]], d[ks[j]]
            a0, a1 = a.sinir(); b0, b1 = b.sinir()
            if np.any(np.maximum(a0, b0) >= np.minimum(a1, b1)):
                continue
            out[f"{ks[i]} × {ks[j]}"] = AG.girisim(a, b, n)[0]
    return out


def kontroller():
    r = {"tolerans_zinciri": {}, "cakisma": {}, "kutle_kg": {}, "zarf": {}}
    r["tolerans_zinciri"]["teleskop EN 10219-2"] = teleskop("EN 10219-2")
    r["tolerans_zinciri"]["teleskop EN 10305-5"] = teleskop("EN 10305-5")
    d_pim = (P.PM1_D - 0.11, P.PM1_D); d_del = (P.DK1_DELIK_D, P.DK1_DELIK_D + 0.2)
    r["tolerans_zinciri"]["pim Ø16 h11 / delik Ø16,5 +0,2/0"] = {
        "cap_boslugu_min/max": [round(d_del[0] - d_pim[1], 2), round(d_del[1] - d_pim[0], 2)],
        "z_eksen_kacikligi_en_kotu (2 × ±0,2)": 0.4, "z_gecer": bool(0.4 <= d_del[0] - d_pim[1]),
        "kenar_mesafesi_e1": [45.0, ">= 1,2·d0 =", round(1.2 * d_del[0], 1)]}
    r["tolerans_zinciri"]["kulak"] = {"pim ekseni z": "50 ±0,5 (X) / 150 ±0,5 (bacak)",
                                       "çatal iç açıklık": "52 +0,5/0 (kol □50: 1/taraf)",
                                       "delik boru yüzünden": "22 ±0,3 (manşon 3 + 19)"}
    da = sd_da_00(); db = sd_db_00()
    r["cakisma"]["SD-DA-00 kaynaklı parçalar (çift)"] = _ciftler(da)
    r["cakisma"]["SD-DB-00 kaynaklı parçalar (çift)"] = _ciftler(db)
    for k in (0, 6):
        H = H_kademe(k)
        for tag, grp, yB in (("A", da, None), ("B", db, P.PALET_W)):
            ib = ic_boru(H, yB, renkli=False); pp = AG.birlestir(pim(yB=yB)[:3])
            for ad in ("SD-DK-01", "SD-AY-01", "SD-PM-02", "SD-BK-03-1"):
                r["cakisma"][f"H{H:.0f} {tag} iç boru × {ad}"] = AG.girisim(ib, grp[ad], 2500)[0]
            for ad, g in (("iç boru", ib), ("SD-DK-01", grp["SD-DK-01"]), ("SD-PM-02", grp["SD-PM-02"]),
                          ("SD-PM-02 kapak", grp["SD-PM-02 kapak"])):
                r["cakisma"][f"H{H:.0f} {tag} pim × {ad}"] = AG.girisim(pp, g, 2500)[0]
            yy = pim(yB=yB)[4]
            for ad, g in (("pim", pp), ("SD-PM-02", grp["SD-PM-02"]), ("SD-PM-02 kapak", grp["SD-PM-02 kapak"])):
                r["cakisma"][f"H{H:.0f} {tag} yay SD-PM-03 × {ad}"] = AG.girisim(yy, g, 2500)[0]
    # pim çekili (strok 70): uç x = 70 → iç boru +x duvarı (x 67,5) serbest mi
    ib = ic_boru(H_kademe(3), renkli=False)
    r["cakisma"]["pim çekili 70 × iç boru (serbest olmalı → 0)"] = AG.girisim(AG.birlestir(pim(P.PM1_STROK)[:3]), ib, 3000)[0]
    r["cakisma"]["pim çekili 70: yay blok payı (mm)"] = round(P.PM2_L - (P.PM1_YAKA_X + P.PM1_YAKA_L - P.PM2_X0) - P.PM1_STROK
                                                             - P.PM3_SARIM * P.PM3_TEL_D, 1)
    # katlı: B, A'ya y boyunca yaklaşır; uçlar arası açıklık taraması
    ya = max(v.sinir()[1][1] for v in da.values())           # A'nın +y uç noktası (X kulağı)
    katli = {}
    for acik in (25.0, 10.0, 0.0, -10.0):
        yB = ya + acik + (P.BK3_A + P.BK3_KULAK_C)            # B'nin −y uç noktası (SD-BK-05) yB − 110
        dbk = sd_db_00(yB); n = 0
        for ka, va in da.items():
            for kb, vb in dbk.items():
                n += AG.girisim(va, vb, 600)[0]
        katli[f"uç açıklığı {acik:+.0f} mm (yB = {yB:.0f}, yüz arası {yB - 2 * P.DK1_B:.0f})"] = n
    r["katli_cakisma_ornek"] = katli
    yB = ya + 25 + P.BK3_A + P.BK3_KULAK_C
    tum = AG.birlestir(list(da.values()) + list(sd_db_00(yB).values()) + [ic_boru(H_kademe(0)), ic_boru(H_kademe(0), yB)]
                       + pim() + pim(yB=yB))
    lo, hi = tum.sinir(); dd = hi - lo
    r["zarf"]["katlı A+B (iç borular H1000, pim+halka dahil)"] = {
        "yB": round(yB, 1), "A–B boru yüz arası": round(yB - 2 * P.DK1_B, 1), "min": [round(float(x), 1) for x in lo],
        "x×y×z": [round(float(x), 1) for x in dd], "hacim_L": round(float(np.prod(dd)) / 1e6, 1), "en_uzun": round(float(dd.max()), 1)}
    xs = {k: round(float(v.sinir()[1][0]), 1) for k, v in sd_db_00().items()}
    r["zarf"]["x_max (R-8: alt yük kısa uçta geri çekilme)"] = {"SD-BK-05": xs["SD-BK-05-2 dış plaka"],
                                                                 "bacak çatalı": xs["SD-BK-03-2 B#1"],
                                                                 "yay gövdesi kapağı": xs["SD-PM-02 kapak"]}
    pal = M.palet()
    zmin5 = min(v.sinir()[0][2] for k, v in db.items() if k.startswith("SD-BK-05"))
    r["zarf"]["B kayarken SD-BK-05 alt kapak – üst tahta (z) açıklığı mm"] = round(zmin5, 1)
    r["cakisma"]["SD-DB-00 × palet (tüm tahtalar, açık konum)"] = sum(AG.girisim(v, t, 800)[0] for v in db.values() for t in pal)
    r["cakisma"]["SD-DA-00 × palet"] = sum(AG.girisim(v, t, 800)[0] for v in da.values() for t in pal)
    r["not_pence"] = "SD-AY-02 pençe modellenmedi → pençe × SD-BK-05 kontrolü pençe modelinde (açık soru)"
    for tag, grp in (("SD-DA-00", da), ("SD-DB-00", db)):
        m = {k: round(AG.hacim(v) * P.RHO, 4) for k, v in grp.items()}
        r["kutle_kg"][tag] = {"toplam": round(sum(m.values()), 3), "kalemler": m,
                              "hacim_mm3": round(sum(AG.hacim(v) for v in grp.values()), 0)}
    r["kutle_kg"]["SD-DK-02"] = round(AG.hacim(yukle("SD-DK-02").ag(renkli=False)) * P.RHO, 4)
    r["kutle_kg"]["SD-PM-01 (gövde+yaka+baş)"] = round(sum(AG.hacim(a) for a in PM1.ag_pim()[:3]) * P.RHO, 4)
    return r


# ------------------------------------------------------------------ render
def renderler():
    import render as R
    da = sd_da_00(); grp = list(da.values()); db = sd_db_00()
    H = H_kademe(0); ib = ic_boru(H); pp = pim()
    # 1. izometrik A, palet köşesinde
    R.sahne(M.palet(kes=(330, 270)) + grp + pp + [ib], os.path.join(CIKTI, "SD-DA-00_revB_izometrik.png"),
            elev=20, azim=-55, sinir=((-40, -40, -150), (330, 270, 1050)), zoom=1.15,
            baslik="SD-DA-00 rev B A dikmesi kaynaklı grubu — izometrik, palet köşesinde (H1000)",
            alt_yazi=ALT, boyut=(8.3, 11.0),
            etiketler=[("1  SD-DK-01 dış boru □70×70×2,0 L950", (70, 0, 620), (40, 0)),
                       ("2  SD-DA-01 L kılıf L73×73×3 L300", (-3, 70, 250), (-25, 10)),
                       ("3  SD-AY-01 taban plakası 100×80×3", (95, 78, 3), (60, 20)),
                       ("4  SD-BK-03 manşon L73×73×3 L180 + bacak çatalı (z 150)", (110, 7, 170), (35, 0)),
                       ("5  X çatalı 2× SD-BK-03-2 (z 50)", (63, 110, 75), (40, 20)),
                       ("6  SD-PM-02 yay gövdesi Ø32×2,5 L100", (130, 35, 924), (35, 15)),
                       ("SD-PM-01 pim Ø16, halka Ø30", (210, 35, 900), (30, -20)),
                       ("SD-DK-02 iç boru □65 (H1000 beyaz)", (0, 35, 995), (-25, 10)),
                       ("alt palet üst tahta (z = 0)", (260, 130, 0), (20, -30))],
            olcek=((-40, -40, 400), 100, "z", "100 mm (düşey)"))
    # 2. pim detayı: y = 35 yarım kesit
    kk = M.kesit_kapaklari(H)
    R.sahne(grp + pp[:3] + [pp[4], ib] + kk, os.path.join(CIKTI, "SD-DA-00_revB_detay_pim.png"), elev=16, azim=-105,
            kirp=((-40, Y_PIM - 0.01, 860), (260, 110, 955)), sinir=((-25, 18, 868), (250, 72, 952)), zoom=1.2,
            kirpma_disi=[pp[3]], olcek=((0, 35, 870), 50, "x", "50 mm"),
            baslik="Detay E — kademe pimi Ø16, y = 35 düzleminde yarım kesit (H1000; kesit yüzleri kırmızı)",
            alt_yazi=ALT + " · teleskop boşluğu 0,5/taraf nominal", boyut=(11.7, 7.0),
            etiketler=[("SD-DK-01 dış boru □70, et 2,0 (kesit)", (1, 35, 940), (40, 70)),
                       ("SD-DK-02 iç boru □65, et 2,0 (kesit)", (66.5, 35, 944), (30, 40)),
                       ("teleskop boşluğu 0,5 / taraf", (2.25, 35, 925), (70, 30)),
                       ("SD-PM-01 pim Ø16 h11 — uç x = 0'da gömme, çıkıntı 0", (5, 35, 901), (30, -95)),
                       ("delik Ø16,5 +0,2/0 (4 duvar)", (68.5, 35, 917), (-10, 70)),
                       ("yaka Ø24 (yay dayama)", (77, 35, 920), (40, 55)),
                       ("SD-PM-03 yay tel Ø2, Ø21 ort., 9 sarım (yarım kesit)", (125, 35, 919), (40, 75)),
                       ("SD-PM-02 yay gövdesi Ø32×2,5 L100, kaynaklı", (130, 35, 892), (10, -45)),
                       ("kapak (delik Ø16,6)", (171.5, 35, 900), (40, -25)),
                       ("halka iç Ø30, çekme +x, strok 70", (207, 35, 925), (-60, 60))])
    # 3. manşon / ayak detayı A
    R.sahne(M.palet(kes=(220, 220)) + grp, os.path.join(CIKTI, "SD-DA-00_revB_detay_manson.png"), elev=26, azim=-38,
            kirp=((-60, -60, -150), (240, 240, 330)), sinir=((-30, -30, -150), (175, 175, 320)), zoom=1.1,
            baslik="Detay D — A ayağı: L kılıf + SD-BK-03 yarım manşon = kapalı halka; X çatalı z 50, bacak çatalı z 150",
            alt_yazi=ALT, boyut=(11.7, 8.3),
            etiketler=[("SD-DA-01 L kılıf L73×73×3 (dış yüzler), z 0–300", (-3, 40, 280), (-30, 10)),
                       ("SD-BK-03-1 yarım manşon L73×73×3 (iç yüzler), z 10–190", (73, 73, 185), (40, 30)),
                       ("SD-BK-03 bacak çatalı (2× SD-BK-03-2 plaka 37×60×4), pim z 150", (110, 65, 170), (50, 10)),
                       ("X çatalı: 2× SD-BK-03-2 ayrı (+y yüzü), iç 52, pim z 50", (63, 108, 30), (90, -30)),
                       ("halka alın dikişleri a2 (2 düşey)", (73, 0, 100), (40, -40)),
                       ("SD-AY-01 taban plakası", (95, 75, 3), (30, -25)),
                       ("köşe takozu 145×100×78", (100, 0, -90), (-30, -20))],
            olcek=((-3, -30, -144), 100, "x", "100 mm"))
    # 4. B ayağı: SD-BK-04 + SD-BK-05
    gb = list(db.values())
    R.sahne(M.palet(kes=(220, 820)) + gb, os.path.join(CIKTI, "SD-DB-00_revB_detay_BK05.png"), elev=24, azim=-140,
            kirp=((-60, 560, -150), (240, 860, 330)), sinir=((-30, 600, -150), (175, 830, 320)), zoom=1.1,
            baslik="Detay F — B ayağı: SD-BK-03 + SD-BK-04 halka; X kol-2 için kaçık kutu çatal SD-BK-05 (x 57–117)",
            alt_yazi=ALT.replace("SD-DA-00", "SD-DB-00"), boyut=(11.7, 8.3),
            etiketler=[("SD-BK-05 kaçık kutu çatal, kol-2 düzlemi x 62–112, pim z 50", (117, 690, 80), (40, 40)),
                       ("SD-BK-05-1 iç plaka x 57–61", (59, 690, 80), (-40, 50)),
                       ("SD-BK-04 düz yarım manşon (dış yüzler)", (-3, 760, 160), (-40, 10)),
                       ("SD-BK-03 manşon + bacak çatalı (+x, z 150)", (110, 760, 170), (40, 20)),
                       ("B'de L kılıf YOK (kayar)", (0, 800, 3), (-30, -30))],
            olcek=((-3, 600, -144), 100, "x", "100 mm"))
    # 4b. B ayağı arka-alttan: SD-BK-05 kanat ve alt kapak (kutunun kapalı olduğu)
    R.sahne(gb, os.path.join(CIKTI, "SD-DB-00_revB_detay_BK05_alt.png"), elev=-28, azim=60,
            kirp=((-60, 560, -10), (240, 860, 330)), sinir=((-10, 640, 0), (130, 810, 200)), zoom=1.05,
            baslik="Detay F2 — SD-BK-05 arka-alttan: +x kanadı (x 73–77), alt kapak z 16–20, sırt, iki plaka (kapalı kutu)",
            alt_yazi=ALT.replace("SD-DA-00", "SD-DB-00"), boyut=(11.7, 8.3),
            etiketler=[("SD-BK-05-5 alt kapak 36×56×4 (z 16–20)", (95, 755, 16), (70, -50)),
                       ("SD-BK-05-4 kanat x 73–77", (75, 750, 60), (-110, 60)),
                       ("SD-BK-05-2 dış plaka x 113–117", (117, 700, 60), (70, 60)),
                       ("SD-BK-05-1 iç plaka x 57–61", (59, 705, 50), (-120, -10)),
                       ("SD-BK-05-6 uç plakası (y = 779–783)", (95, 781, 60), (90, 10)),
                       ("SD-AY-01 taban plakası", (60, 770, 0), (-90, -60))],
            olcek=((0, 640, 0), 50, "y", "50 mm"))
    # 5. katlı A–B
    ya = max(v.sinir()[1][1] for v in da.values()); yB = ya + 25 + P.BK3_A + P.BK3_KULAK_C
    dbk = list(sd_db_00(yB).values())
    ibs = [ic_boru(H_kademe(0)), ic_boru(H_kademe(0), yB)]
    R.sahne(grp + dbk + ibs + pim() + pim(yB=yB), os.path.join(CIKTI, "SD-dikmeler_revB_katli.png"), elev=20, azim=-35,
            zoom=0.92, boyut=(8.3, 11.0),
            baslik=f"Katlanmış (dikmeler): A + B rev B, iç borular H1000\nkulak uçları arası 25 mm, boru yüz arası {yB - 140:.0f} mm",
            alt_yazi="Dikme zarfı, kollar/X/başlık yok (ürün katlı zarfı TASLAK) · STEP YOK · E. Kaya 2026-12-02",
            etiketler=[("A (SD-DA-00 rev B)", (0, 35, 700), (-30, 0)), ("B (SD-DB-00 rev B)", (0, yB - 35, 700), (-30, 0)),
                       ("X çatalı A ↔ SD-BK-05 B: 25 mm", (60, ya + 12, 50), (40, -20))],
            olcu3d=[((40, ya, 95), (40, ya + 25, 95), "25", (0, 0, 0))],
            olcek=((0, -40, 0), 100, "z", "100 mm (düşey)"))
    # 6. bağlam H1750
    H7 = H_kademe(6)
    R.sahne(M.palet() + grp + [ic_boru(H7)] + pim() + list(db.values()) + [ic_boru(H7, P.PALET_W)] + pim(yB=P.PALET_W)
            + M.baglam_borular(H7, 420),
            os.path.join(CIKTI, "SD-DA-00_revB_baglam_H1750.png"), elev=24, azim=-62,
            sinir=((-60, -60, -160), (1220, 820, 1780)), zoom=1.0, boyut=(11.7, 8.3),
            baslik="Dikme rev B — A ve B EUR palet (EN 13698-1) köşelerinde, açık en yüksek H = 1750",
            alt_yazi="rev B · bacak/X uçları şematik · STEP YOK · E. Kaya 2026-12-02 · denetim bekliyor",
            etiketler=[("SD-DK-02 iç boru, 7 renk kodlu kademe", (0, 35, 1450), (30, 15)),
                       ("A: SD-DA-00 rev B", (0, 35, 600), (-30, 20)), ("B: SD-DB-00 rev B", (0, 765, 600), (-30, 20)),
                       ("EUR palet 1200×800×144", (800, 0, -70), (20, -30))],
            olcek=((0, -120, -144), 500, "x", "500 mm"))


def render_db():
    """SD-DB-00 rev B izometrik (B köşesinde, A tarafından bakış), 2026-12-03."""
    import render as R
    db = sd_db_00(); yB = P.PALET_W
    ib = ic_boru(H_kademe(0), yB); pp = pim(yB=yB)
    R.sahne(M.palet(kes=(330, 820)) + list(db.values()) + pp + [ib],
            os.path.join(CIKTI, "SD-DB-00_revB_izometrik.png"), elev=20, azim=-125,
            kirp=((-60, 520, -150), (340, 860, 1100)), sinir=((-40, 540, -150), (330, 840, 1050)), zoom=1.15,
            baslik="SD-DB-00 rev B — B dikmesi kaynaklı grubu\nizometrik, palet köşesinde (H1000), A tarafından",
            alt_yazi=ALT.replace("SD-DA-00", "SD-DB-00").replace("2026-12-02", "2026-12-03"), boyut=(8.3, 11.0),
            etiketler=[("1  SD-DK-01 dış boru □70×70×2,0 L950", (70, 765, 620), (40, 0)),
                       ("2  SD-BK-03-1 yarım manşon (kulaksız, dış)", (-3, 780, 120), (20, 40)),
                       ("3  SD-AY-01 taban plakası 100×80×3", (98, 760, 3), (60, -10)),
                       ("4  SD-BK-03 manşon + bacak çatalı (z 150)", (110, 740, 170), (40, 10)),
                       ("5  SD-BK-05 kaçık kutu çatal (X kol-2, z 50)", (117, 700, 60), (40, -10)),
                       ("6  SD-PM-02 yay gövdesi Ø32×2,5 L100", (130, 765, 924), (35, 15)),
                       ("SD-PM-01 pim Ø16, halka", (210, 765, 900), (30, -20)),
                       ("SD-DK-02 iç boru □65 (H1000)", (0, 765, 995), (-25, 10)),
                       ("B'de L kılıf YOK (B palet üstünde kayar)", (0, 800, 3), (-5, -45))],
            olcek=((-40, 840, 400), 100, "z", "100 mm (düşey)"))


def _ana():
    if "--render-db" in sys.argv:
        render_db(); return
    da = sd_da_00(); db = sd_db_00()
    for tag, grp in (("SD-DA-00", da), ("SD-DB-00", db)):
        for k, v in grp.items():
            assert AG.kontrol(v)["manifold"], k
        AG.stl_yaz(AG.birlestir(list(grp.values()), tag), os.path.join(STL, tag + ".stl"), tag)
    r = kontroller()
    with open(os.path.join(CIKTI, "cakisma_ve_tolerans_revB.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if "--render" in sys.argv:
        renderler()


if __name__ == "__main__":
    _ana()
