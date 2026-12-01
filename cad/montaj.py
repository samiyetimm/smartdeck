"""SmartDeck montaj (yedek yol) — SD-DA-00 A dikmesi kaynaklı grubu, iç boru, tutsak pim, EUR palet bağlamı.
Koordinat (şartname §2): ünite 1, A köşesi x=0, y=0; z=0 alt palet üst tahta yüzü.
Çalıştır: python3 cad/montaj.py  -> cad/cikti/V2/ render PNG'leri, STL, cakisma.json
"""
import os, sys, json
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
from _ortak import yukle, CIKTI, STL, GALV, AHSAP, AHSAP_KOYU, KAYNAKLI, olc, hex2rgb

DK1 = yukle("SD-DK-01"); DK2 = yukle("SD-DK-02"); DA1 = yukle("SD-DA-01")
AY1 = yukle("SD-AY-01"); BK2 = yukle("SD-BK-02"); PM1 = yukle("SD-PM-01")

Z0 = P.DK1_Z0                               # dış boru alt ucu
Z_PIM = Z0 + P.DK1_DELIK_Z                  # 908
Y_PIM = P.DK1_B / 2                         # 30


def H_kademe(k):
    return Z_PIM + P.DK2_DELIK_UST[k]


# ------------------------------------------------------------------ EUR palet (EN 13698-1, şartname §2)
def palet(z_ust=0.0, renk=AHSAP, renk2=AHSAP_KOYU, h=75.0, kes=None):
    """kes=(xmax, ymax): yakın plan için palet bu düzlemlerde temiz kesilir (kesit yüzü kapalı)."""
    L, W = P.PALET_L, P.PALET_W
    out = []
    # üst tahtalar (x boyunca), 5 adet: 145/100/145/100/145, eşit aralık
    gen = P.EP_UST_GEN; bos = (W - sum(gen)) / (len(gen) - 1); y = 0.0
    for i, g in enumerate(gen):
        out.append(AG.kutu(0, L, y, y + g, z_ust - P.EP_UST_T, z_ust, h, f"üst tahta {i+1}", renk)); y += g + bos
    z1 = z_ust - P.EP_UST_T
    # enine tahtalar (y boyunca), 3 adet 145 genişlik
    for i, x in enumerate((0.0, (L - P.EP_ENINE_GEN) / 2, L - P.EP_ENINE_GEN)):
        out.append(AG.kutu(x, x + P.EP_ENINE_GEN, 0, W, z1 - P.EP_ENINE_T, z1, h, f"enine tahta {i+1}", renk2))
    z2 = z1 - P.EP_ENINE_T
    for x in (0.0, (L - P.EP_TAKOZ_X) / 2, L - P.EP_TAKOZ_X):
        for y in (0.0, (W - P.EP_TAKOZ_Y) / 2, W - P.EP_TAKOZ_Y):
            out.append(AG.kutu(x, x + P.EP_TAKOZ_X, y, y + P.EP_TAKOZ_Y, z2 - P.EP_TAKOZ_H, z2, h, "takoz",
                               (0.76, 0.60, 0.40)))
    z3 = z2 - P.EP_TAKOZ_H
    ys = [0.0, (W - P.EP_ALT_GEN[1]) / 2, W - P.EP_ALT_GEN[2]]
    for i, (y, g) in enumerate(zip(ys, P.EP_ALT_GEN)):
        out.append(AG.kutu(0, L, y, y + g, z3 - P.EP_ALT_T, z3, h, f"alt tahta {i+1}", renk2))
    if kes is not None:
        xm, ym = kes; k = []
        for a in out:
            lo, hi = a.sinir()
            if lo[0] >= xm or lo[1] >= ym:
                continue
            k.append(AG.kutu(lo[0], min(hi[0], xm), lo[1], min(hi[1], ym), lo[2], hi[2], min(h, 25.0), a.ad, a.renk))
        out = k
    return out


# ------------------------------------------------------------------ SD-DA-00
def sd_da_00():
    """Kaynaklı grup, montaj koordinatında. Döner: {parça_no/konum: Ag}"""
    p = {}
    p["SD-DK-01"] = DK1.ag().tasi((0, 0, Z0))
    t = P.DA1_T
    p["SD-DA-01"] = DA1.ag().tasi((-t, -t, 0.0))
    p["SD-AY-01"] = AY1.ag()
    k = BK2.ag()   # x: çıkıntı, y: yükseklik, z: kalınlık
    # X kulakları: +y yüzünde (y=60), plaka düzlemi y-z, kalınlık x yönünde; x ∈ [0,4] ve [56,60]
    Rxk = np.array([[0, 0, 1.0], [1, 0, 0], [0, 1, 0]])     # (cx, hy, tz) -> (x=tz, y=cx, z=hy)
    zx = P.Z_KULAK_X - P.BK2_H / 2
    p["SD-BK-02 X-1"] = k.dondur(Rxk).tasi((0, P.DK1_B, zx))
    p["SD-BK-02 X-2"] = k.dondur(Rxk).tasi((P.DK1_B - P.BK2_T, P.DK1_B, zx))
    # bacak kulakları: +x yüzünde (x=60), kalınlık y yönünde
    Rbk = np.array([[1.0, 0, 0], [0, 0, 1], [0, 1, 0]])     # (cx, hy, tz) -> (x=cx, y=tz, z=hy)  (ayna)
    zb = P.Z_KULAK_BACAK - P.BK2_H / 2
    p["SD-BK-02 B-1"] = k.dondur(Rbk).tasi((P.DK1_B, 0, zb))
    p["SD-BK-02 B-2"] = k.dondur(Rbk).tasi((P.DK1_B, P.DK1_B - P.BK2_T, zb))
    for i, g in enumerate(PM1.ag_govde()):
        p["SD-PM-02" + ("" if i == 0 else " kapak")] = g.tasi((0, Y_PIM, Z_PIM))
    return p


def ic_boru(H, renkli=True):
    c = (P.DK1_B - P.DK2_B) / 2
    return DK2.ag(renkli=renkli).tasi((c, c, H - P.DK2_L))


def pim(cekili=0.0):
    return [a.tasi((0, Y_PIM, Z_PIM)) for a in PM1.ag_pim(cekili=cekili)]


def _boru_yon(p1, p2, b, t, renk, ad):
    p1 = np.asarray(p1, float); p2 = np.asarray(p2, float); d = p2 - p1; L = np.linalg.norm(d); d /= L
    pr, S, sab, _ = AG.kare_profil(b, 2 * t, 0, 0)
    a = AG.kalin_sac(pr, S, sab, 0.0, L, [], t, [], True, hs=10, hz=40, ad=ad, renk=renk)
    z = np.array([0, 0, 1.0]); v = np.cross(z, d); s = np.linalg.norm(v); c = z @ d
    if s < 1e-9:
        R = np.eye(3)
    else:
        vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
        R = np.eye(3) + vx + vx @ vx * (1 - c) / s ** 2
    return a.dondur(R).tasi(p1)


BAGLAM = (0.55, 0.60, 0.68)


KESIT = (0.80, 0.22, 0.18)


def kapak(x0, x1, y0, y1, z0, z1, h=5.0):
    """y yönünde ince kutu; x–z yüzü h ızgaralı (kırpmada kaybolmasın)."""
    a = AG.plaka(x1 - x0, z1 - z0, y1 - y0, (), h, h, "kesit", KESIT)
    V = a.V.copy(); a.V = np.column_stack([x0 + V[:, 0], y0 + V[:, 2], z0 + V[:, 1]]); a.T = a.T[:, ::-1]
    if AG.hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


def kesit_kapaklari(H, y=Y_PIM + 0.05, e=0.05):
    """y = 30 kesit düzleminde kesilen duvarların kapakları (ince kutular), delik boşlukları hariç."""
    out = []
    zp = Z_PIM; r = P.DK1_DELIK_D / 2

    def serit(x0, x1, z0, z1):
        if z1 > z0:
            out.append(kapak(x0, x1, y - e, y, z0, z1))
    for (x0, x1, za, zb) in ((0, P.DK1_T, Z0, Z0 + P.DK1_L), (P.DK1_B - P.DK1_T, P.DK1_B, Z0, Z0 + P.DK1_L)):
        serit(x0, x1, za, zp - r); serit(x0, x1, zp + r, zb)
    c = (P.DK1_B - P.DK2_B) / 2
    zi0 = H - P.DK2_L
    hz = [Z_PIM] + [H - u for u in P.DK2_DELIK_UST if abs(H - u - Z_PIM) > 1]
    for (x0, x1) in ((c, c + P.DK2_T), (c + P.DK2_B - P.DK2_T, c + P.DK2_B)):
        zs = sorted([zi0] + sum([[h - r, h + r] for h in hz], []) + [H])
        for i in range(0, len(zs) - 1, 2):
            serit(x0, x1, zs[i], zs[i + 1])
    # pim (takılı): x 0..160, Ø14
    out.append(kapak(0, P.PM1_L, y - e, y, zp - P.PM1_D / 2, zp + P.PM1_D / 2))
    out.append(kapak(P.PM1_YAKA_X, P.PM1_YAKA_X + P.PM1_YAKA_L, y - e + 0.02, y + 0.02, zp - P.PM1_YAKA_D / 2,
                       zp + P.PM1_YAKA_D / 2))
    # yay gövdesi duvarları
    t2 = (P.PM2_DD - P.PM2_ID) / 2
    for sg in (-1, 1):
        z0_ = zp + sg * P.PM2_ID / 2; z1_ = zp + sg * P.PM2_DD / 2
        out.append(kapak(P.PM2_X0, P.PM2_X0 + P.PM2_L, y - e, y, min(z0_, z1_), max(z0_, z1_)))
        z0_ = zp + sg * P.PM2_KAPAK_ID / 2
        out.append(AG.kutu(P.PM2_X0 + P.PM2_L, P.PM2_X0 + P.PM2_L + P.PM2_KAPAK_T, y - e, y, min(z0_, z1_), max(z0_, z1_),
                           3.0, "kesit", KESIT))
    return out


def bacak_ekseni(H):
    """Bacak (diyagonal kol) ekseni: A bacak kulağı pimi -> kol ortası (x=600), şematik."""
    return np.array([P.DK1_B + P.BK2_E, Y_PIM, P.Z_KULAK_BACAK]), np.array([600.0, Y_PIM, H - 15.0])


def x_ekseni(H):
    return np.array([Y_PIM, P.DK1_B + P.BK2_E, P.Z_KULAK_X]), np.array([Y_PIM, P.PALET_W - Y_PIM, H - P.DZ_X_UST_PARCA])


def baglam_borular(H, uz=320.0):
    """Bacak ve X ucunun kesik (uz mm) şematik gösterimi — ayrı parça çizimi değildir."""
    out = []
    for (a, b), bb, ad in ((bacak_ekseni(H), 50.0, "bacak (şematik)"), (x_ekseni(H), 50.0, "X çapraz (şematik)")):
        d = (b - a) / np.linalg.norm(b - a)
        out.append(_boru_yon(a + d * 12, a + d * uz, bb, 1.5, BAGLAM, ad))
        # uç pimi Ø10 kulaklarda
    return out


# ------------------------------------------------------------------ kontroller
def seg_mesafe(a0, a1, b0, b1, n=400):
    s = np.linspace(0, 1, n)
    A = a0 + (a1 - a0) * s[:, None]; B = b0 + (b1 - b0) * s[:, None]
    return float(np.min(np.linalg.norm(A[:, None] - B[None], axis=2)))


def kontroller():
    r = {"tolerans_zinciri": {}, "cakisma": {}, "bosluk": {}}
    # teleskop boşluğu (şartname §13.8; EN 10305-5 ±0,25 TAHMİN; t ±%10 TAHMİN)
    db = 0.25
    ID_nom = P.DK1_B - 2 * P.DK1_T; ID_min = (P.DK1_B - db) - 2 * 1.1 * P.DK1_T; ID_max = (P.DK1_B + db) - 2 * 0.9 * P.DK1_T
    OD_nom = P.DK2_B; OD_min, OD_max = P.DK2_B - db, P.DK2_B + db
    r["tolerans_zinciri"]["teleskop"] = {
        "dis_boru_ic_olcu_nom/min/max": [ID_nom, round(ID_min, 2), round(ID_max, 2)],
        "ic_boru_dis_olcu_nom/min/max": [OD_nom, OD_min, OD_max],
        "cap_boslugu_nom": round(ID_nom - OD_nom, 2), "cap_boslugu_min": round(ID_min - OD_max, 2),
        "cap_boslugu_max": round(ID_max - OD_min, 2), "not": "min > 0 → geçer (sıkışma yok); max = δ_max (§13.8)"}
    # pim–delik
    d_pim_max, d_pim_min = 14.0, 14.0 - 0.11
    d_del_min, d_del_max = 14.5, 14.7
    poz = 0.2
    r["tolerans_zinciri"]["pim"] = {
        "pim_d": [d_pim_min, d_pim_max], "delik_d": [d_del_min, d_del_max],
        "cap_boslugu_min/max": [round(d_del_min - d_pim_max, 2), round(d_del_max - d_pim_min, 2)],
        "z_eksen_kacikligi_en_kotu": 2 * poz,
        "z_gecer": bool(2 * poz <= (d_del_min - d_pim_max)),
        "y_kacikligi_teleskoptan_en_kotu": round((ID_max - OD_min) / 2 + 2 * poz, 2),
        "y_not": "iç boru yanal serbest; pim ucu pahı (2×30°, ≥ 1,5 mm) iç boruyu merkezler — pah şartı resimde"}
    # çakışma (örnekleme, ışın atma): kaynaklı/temas yüzleri ölçü sıfır hacim, örneklemde 0 çıkmalı
    da = sd_da_00()
    for k in (0, 6):
        H = H_kademe(k); ib = ic_boru(H, renkli=False); pp = AG.birlestir(pim()[:3])
        for ad, g in (("SD-DK-01", da["SD-DK-01"]), ("SD-AY-01", da["SD-AY-01"]), ("SD-PM-02", da["SD-PM-02"])):
            n, v = AG.girisim(ib, g, 3000)
            r["cakisma"][f"H{H:.0f} iç boru × {ad}"] = n
        for ad, g in (("iç boru", ib), ("SD-DK-01", da["SD-DK-01"]), ("SD-PM-02", da["SD-PM-02"])):
            n, v = AG.girisim(pp, g, 3000)
            r["cakisma"][f"H{H:.0f} pim × {ad}"] = n
    r["cakisma"]["L kılıf × dış boru"] = AG.girisim(da["SD-DA-01"], da["SD-DK-01"], 3000)[0]
    r["cakisma"]["kulak X-1 × dış boru"] = AG.girisim(da["SD-BK-02 X-1"], da["SD-DK-01"], 2000)[0]
    r["cakisma"]["kulak B-1 × dış boru"] = AG.girisim(da["SD-BK-02 B-1"], da["SD-DK-01"], 2000)[0]
    r["cakisma"]["taban plakası × dış boru"] = AG.girisim(da["SD-AY-01"], da["SD-DK-01"], 2000)[0]
    # boşluklar (eksen mesafesi − yarıçaplar), H1000…H1750
    gov0 = np.array([P.PM2_X0, Y_PIM, Z_PIM]); gov1 = np.array([P.PM2_X0 + P.PM2_L + P.PM2_KAPAK_T + 50, Y_PIM, Z_PIM])
    r_gov = P.PM2_DD / 2; r_bor = 50 / np.sqrt(2)  # □50 köşegen yarısı (muhafazakâr)
    for k in range(7):
        H = H_kademe(k)
        b0, b1 = bacak_ekseni(H); x0, x1 = x_ekseni(H)
        r["bosluk"][f"H{H:.0f}"] = {
            "bacak–yay gövdesi/halka (mm)": round(seg_mesafe(b0, b1, gov0, gov1) - r_gov - r_bor, 1),
            "X–yay gövdesi (mm)": round(seg_mesafe(x0, x1, gov0, gov1) - r_gov - r_bor, 1),
            "dış boru ağzı–iç boru tepesi (mm)": round(H - (Z0 + P.DK1_L), 1),
            "bindirme (mm)": round(Z0 + P.DK1_L - (H - P.DK2_L), 1),
            "iç boru alt ucu z": round(H - P.DK2_L, 1)}
    # kütle
    m = {k: round(AG.hacim(v) * P.RHO, 4) for k, v in da.items()}
    r["kutle_SD-DA-00_kg"] = round(sum(m.values()), 3); r["kutle_kalemleri"] = m
    return r


# ------------------------------------------------------------------ render
def renderler_h1000_detay():
    import render as R
    da = sd_da_00(); grp = list(da.values())
    alt = "SD-DA-00 rev A · STEP YOK (numpy katı ağ) · E. Kaya 2026-11-30 · denetim bekliyor"
    H = H_kademe(0)
    ib = ic_boru(H); pp = pim()
    pal = palet(kes=(320, 260))
    R.sahne(pal + grp + pp + [ib], os.path.join(CIKTI, "SD-DA-00_izometrik.png"), elev=20, azim=-55,
            sinir=((-40, -40, -150), (320, 260, 1050)), zoom=1.15,
            baslik="SD-DA-00 A dikmesi kaynaklı grubu — izometrik, palet köşesinde (H1000)",
            alt_yazi=alt, boyut=(8.3, 11.0),
            etiketler=[("1  SD-DK-01 dış boru □60×60×2,0 L950", (0, 30, 620), (-25, 0)),
                       ("2  SD-DA-01 L kılıf L65×65×3 L300", (-3, 62, 220), (-25, 10)),
                       ("3  SD-AY-01 taban plakası 100×80×3", (95, 70, 3), (60, 20)),
                       ("4  SD-BK-02 çatal kulak (X), z = 100", (60, 100, 115), (35, 15)),
                       ("4  SD-BK-02 çatal kulak (bacak), z = 150", (100, 0, 160), (35, -5)),
                       ("5  SD-PM-02 yay gövdesi Ø28", (110, 30, 922), (35, 15)),
                       ("SD-PM-01 pim Ø14, halka Ø30", (185, 30, 900), (30, -20)),
                       ("SD-DK-02 iç boru (H1000 beyaz)", (0, 30, 990), (-25, 10)),
                       ("alt palet üst tahta (z = 0)", (250, 120, 0), (20, -30)),
                       ("takoz 145×100×78", (145, 50, -80), (25, -15))],
            olcek=((-40, -40, 400), 100, "z", "100 mm (düşey)"))
    # yakın plan: pim bölgesi, y = 30 düzleminde yarım kesit (y > 30 yarısı atılır), kesit yüzleri taralı renk
    R.sahne(grp + pp[:3] + [ib] + kesit_kapaklari(H), os.path.join(CIKTI, "SD-DA-00_detay_pim.png"), elev=16, azim=-105,
            kirp=((-40, 29.99, 862), (240, 100, 955)), sinir=((-25, 15, 865), (235, 61, 952)), zoom=1.2,
            kirpma_disi=pp[3:],
            baslik="Detay A — kademe pimi bölgesi, y = 30 düzleminde yarım kesit (H1000; kesit yüzleri kırmızı)",
            alt_yazi=alt + " · teleskop boşluğu 0,5 mm/taraf nominal (0,05…0,95 tolerans dahil)", boyut=(11.7, 7.0),
            etiketler=[("SD-DK-01 dış boru, et 2,0 (kesit)", (1, 30, 940), (40, 70)),
                       ("SD-DK-02 iç boru, et 2,0 (kesit)", (56.5, 30, 944), (30, 40)),
                       ("teleskop boşluğu 0,5 / taraf (bkz. Detay A1)", (2.25, 30, 925), (70, 30)),
                       ("SD-PM-01 pim Ø14 h11 — uç x = 0 yüzünde gömme, çıkıntı 0", (5, 30, 902), (30, -95)),
                       ("delik Ø14,5 +0,2/0 (4 duvar)", (58.5, 30, 916), (-10, 70)),
                       ("yaka Ø22 (yay dayama), yay SD-PM-03 (gösterilmedi)", (67, 30, 919), (40, 55)),
                       ("SD-PM-02 yay gövdesi Ø28×2,5 L87, kaynaklı", (110, 30, 894), (10, -45)),
                       ("kapak Ø14,6", (148.5, 30, 897), (40, -25)),
                       ("halka iç Ø30, çekme +x, strok 62", (200, 30, 925), (-60, 60))])
    # büyütülmüş detay: dört duvar ve 0,5 mm boşluk (x = −1…9, z = 885…932), ≈ 8:1
    R.sahne(grp + pp[:3] + [ib] + kesit_kapaklari(H), os.path.join(CIKTI, "SD-DA-00_detay_bosluk.png"),
            elev=0.5, azim=-90.5, kirp=((-40, 29.99, 862), (240, 100, 955)),
            sinir=((-2.0, 30, 893), (10.0, 31, 923)), zoom=1.0, boyut=(11.7, 7.0), kenar_aci=50,
            baslik="Detay A1 (≈ 8:1) — −x duvarları y = 30 kesitinde: dış boru | 0,5 boşluk | iç boru | pim Ø14",
            alt_yazi=alt + " · kesit yüzleri kırmızı; delik Ø14,5 içinde pim Ø14 (çap boşluğu 0,5…0,81)",
            etiketler=[("SD-DK-01 dış boru duvarı, t = 2,0 (x = 0…2)", (1.0, 30, 921), (-20, 20)),
                       ("SD-DK-02 iç boru duvarı, t = 2,0 (x = 2,5…4,5)", (3.5, 30, 921), (30, 30)),
                       ("SD-PM-01 pim Ø14 (uç x = 0'da gömme)", (6.5, 30, 905), (40, -40)),
                       ("delik Ø14,5: pim üstünde 0,25 boşluk", (1.0, 30, 915.1), (-40, 40))],
            olcu3d=[((2.0, 30, 896), (2.5, 30, 896), "0,5 (nominal, teleskop boşluğu / taraf)", (0, 0, 0)),
                    ((0.0, 30, 918.5), (2.0, 30, 918.5), "2,0", (0, 0, 0))])
    # yakın plan: ayak — L kılıf, taban plakası, kulaklar, palet köşesi
    R.sahne(palet(kes=(210, 210)) + grp, os.path.join(CIKTI, "SD-DA-00_detay_ayak.png"), elev=28, azim=-40,
            kirp=((-60, -60, -150), (230, 230, 300)), sinir=((-30, -30, -150), (170, 170, 300)), zoom=1.1,
            baslik="Detay B — ayak: taban plakası köşe takozunun üstünde, L kılıf palet dış yüzlerinde, çatal kulaklar",
            alt_yazi=alt, boyut=(11.7, 8.3),
            etiketler=[("SD-DA-01 L kılıf: dikme dış yüzlerinde, palet ayak izinin 3 mm dışında, z = 0…300", (-3, 40, 260), (-30, 10)),
                       ("SD-AY-01 taban plakası, Ø8 drenaj", (90, 75, 3), (30, -20)),
                       ("SD-BK-02 X kulağı, Ø10,5, iç açıklık 52", (58, 100, 118), (60, 45)),
                       ("SD-BK-02 bacak kulağı (çatal, 2 plaka y = 0–4 / 56–60)", (100, 2, 150), (50, -30)),
                       ("2. plaka", (100, 58, 165), (60, 10)),
                       ("üst tahta 145×22", (170, 60, -11), (30, -25)),
                       ("enine tahta 145×22", (60, 170, -33), (30, -10)),
                       ("köşe takozu 145×100×78", (100, 0, -90), (-30, -20))],
            olcek=((-3, -30, -144), 100, "x", "100 mm"))


def _ana():
    da = sd_da_00()
    g = AG.kaynak_vertex(AG.birlestir(list(da.values()), "SD-DA-00"))
    AG.stl_yaz(g, os.path.join(STL, "SD-DA-00.stl"), "SD-DA-00")
    r = kontroller()
    with open(os.path.join(CIKTI, "cakisma_ve_tolerans.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if "--render" in sys.argv:
        renderler_h1000_detay()
        import render as R
        H = H_kademe(6); pal = palet()
        R.sahne(pal + list(da.values()) + [ic_boru(H)] + pim() + baglam_borular(H, 420),
                os.path.join(CIKTI, "SD-DA-00_baglam_H1750.png"), elev=24, azim=-62,
                sinir=((-60, -60, -160), (1220, 820, 1780)), zoom=1.0,
                baslik="SD-DA-00 A dikmesi — EUR palet (EN 13698-1) köşesinde, açık en yüksek H = 1750",
                alt_yazi="SD-DA-00 rev A · STEP YOK (numpy katı ağ) · bacak/X uçları şematik · E. Kaya 2026-11-30 · denetim bekliyor",
                boyut=(11.7, 8.3),
                etiketler=[("SD-DK-02 iç boru, renk kodlu 7 kademe (RAL 9016…9005)", (0, 30, 1450), (30, 15)),
                           ("SD-DK-01 dış boru", (0, 30, 600), (-30, 20)),
                           ("SD-PM-01 pim, z = 908", (150, 30, 908), (35, 10)),
                           ("bacak ucu (x–z düzlemi, +x'e; şematik)", tuple(bacak_ekseni(H)[0] + (bacak_ekseni(H)[1] - bacak_ekseni(H)[0]) / np.linalg.norm(bacak_ekseni(H)[1] - bacak_ekseni(H)[0]) * 300), (40, 25)),
                           ("X ucu (y–z düzlemi, B'ye; şematik)", tuple(x_ekseni(H)[0] + (x_ekseni(H)[1] - x_ekseni(H)[0]) / np.linalg.norm(x_ekseni(H)[1] - x_ekseni(H)[0]) * 300), (-40, 40)),
                           ("EUR palet 1200×800×144", (800, 0, -70), (20, -30))],
                olcek=((0, -120, -144), 500, "x", "500 mm"))


# ------------------------------------------------------------------ B dikmesi, sistem pozları (TASLAK: kollar/X modellenmedi)
AYNA_Y = np.diag([1.0, -1.0, 1.0])


def sd_db_00():
    """B dikmesi kaynaklı grup (SD-DB-00 = SD-DK-01 + SD-AY-01 + 4×SD-BK-02 + SD-PM-02, L kılıf yok):
    A'nın y aynası (X kulağı −y'ye, A'ya bakar). Yerel: köşe (0, 0), malzeme y ≤ 0 tarafında → montajda y = 800'e taşınır."""
    p = {k: v.dondur(AYNA_Y) for k, v in sd_da_00().items() if k != "SD-DA-01"}
    return p


def unite(H, y_B=P.PALET_W, katli=False):
    """ünite 1: A (0,0) köşesinde, B (0, y_B) köşesinde; iç borular H'de, pimler takılı."""
    out = list(sd_da_00().values()) + [ic_boru(H)] + pim()
    for v in list(sd_db_00().values()) + [ic_boru(H).dondur(AYNA_Y)] + [a.dondur(AYNA_Y) for a in pim()]:
        out.append(v.tasi((0, y_B, 0)))
    return out


def unite2(aglar):
    R = AG.Rz(np.pi)
    return [a.dondur(R, merkez=(P.PALET_L / 2, P.PALET_W / 2, 0)) for a in aglar]


def katli_kontrol():
    """Katlanmış poz (TASLAK): B, A'ya y yönünde yaklaşır. X kulakları karşılıklı (A: y 60–100, B: y_B−100…y_B−60).
    geometri.py tel kafes varsayımı: eksenler arası 70 (yüzler arası 10) → kulak çakışması kontrolü."""
    r = {}
    A = sd_da_00(); B = sd_db_00()
    for ad, yB in (("geometri.py varsayımı (eksen arası 70, yüzler arası 10)", 30.0 + 70 + 30), ("öneri: kulak uçları arası 25", 60 + 40 + 25 + 40 + 60)):
        n = 0
        for ka in ("SD-BK-02 X-1", "SD-BK-02 X-2"):
            for kb in ("SD-BK-02 X-1", "SD-BK-02 X-2"):
                n += AG.girisim(A[ka], B[kb].tasi((0, yB, 0)), 1500)[0]
        tum = AG.birlestir(list(A.values()) + [b.tasi((0, yB, 0)) for b in B.values()] + [ic_boru(H_kademe(0)), ic_boru(H_kademe(0)).dondur(AYNA_Y).tasi((0, yB, 0))]
                           + pim() + [a.dondur(AYNA_Y).tasi((0, yB, 0)) for a in pim()])
        lo, hi = tum.sinir(); d = hi - lo
        r[ad] = {"B köşesi y": yB, "A–B dış yüz arası (mm)": yB - 2 * P.DK1_B, "X kulağı çakışma örnek sayısı": n,
                 "zarf x×y×z (mm)": [round(float(v), 1) for v in d], "hacim (L)": round(float(np.prod(d)) / 1e6, 1),
                 "en uzun (mm)": round(float(d.max()), 1)}
    return r


def renderler_sistem():
    import render as R
    alt = "TASLAK — yalnız dikmeler (SD-DA-00, SD-DB-00, iç boru, pim) modellendi; yatay kol, bacak, X, köşe başlığı yok · STEP YOK · E. Kaya 2026-11-30"
    H = H_kademe(6)
    u1 = unite(H); u2 = unite2(u1)
    pal = palet()
    ust = [a.tasi((0, 0, H + P.PALET_H + 160)) for a in palet(renk=(0.86, 0.74, 0.55))]
    R.sahne(pal + u1 + u2 + ust, os.path.join(CIKTI, "SD-sistem_kurulum_H1750_TASLAK.png"), elev=18, azim=-50,
            sinir=((-60, -60, -160), (1260, 860, 2100)), zoom=1.05, boyut=(11.7, 8.3),
            baslik="TASLAK — kurulum anı: ikinci EUR palet iniyor (H1750, 160 mm yukarıda) · 4 dikme palet köşelerinde",
            alt_yazi=alt,
            etiketler=[("üst palet iniyor (z alt = H + 160)", (900, 0, H + 160 + 144), (20, 25)),
                       ("A dikmesi (ünite 1)", (0, 30, 1300), (-30, 0)),
                       ("B dikmesi (ünite 1)", (0, 770, 1300), (-30, 20)),
                       ("A ve B (ünite 2, 180° döndürülmüş)", (1200, 770, 1300), (30, 0)),
                       ("alt EUR palet", (600, 0, -70), (30, -30))],
            olcek=((0, -120, -144), 500, "x", "500 mm"))
    yB = 60 + 40 + 25 + 40 + 60
    A = list(sd_da_00().values()); B = [b.tasi((0, yB, 0)) for b in sd_db_00().values()]
    ib = [ic_boru(H_kademe(0)), ic_boru(H_kademe(0)).dondur(AYNA_Y).tasi((0, yB, 0))]
    pp = pim() + [a.dondur(AYNA_Y).tasi((0, yB, 0)) for a in pim()]
    g = AG.birlestir(A + B + ib + pp); lo, hi = g.sinir(); zab = hi - lo
    g = AG.birlestir(A + ib[:1] + pim()); lo, hi = g.sinir(); za = hi - lo
    R.sahne(A + B + ib + pp, os.path.join(CIKTI, "SD-dikmeler_katli_TASLAK.png"), elev=20, azim=-35,
            zoom=0.92, boyut=(8.3, 11.0),
            baslik="Katlanmış (TASLAK): A + B dikmesi, iç borular H1000\nX kulak uçları arası 25 mm",
            alt_yazi=(f"Zarf A+B: {zab[0]:.0f}×{zab[1]:.0f}×{zab[2]:.0f} mm; SD-DA-00+iç boru+pim: {za[0]:.0f}×{za[1]:.0f}×{za[2]:.0f} mm "
                      f"(x'te yay gövdesi+halka 202 dahil) · TASLAK: kollar/X/bacak yok · STEP YOK · E. Kaya 2026-11-30"),
            etiketler=[("A (SD-DA-00)", (0, 30, 700), (-30, 0)), ("B (SD-DB-00)", (0, yB - 30, 700), (-30, 0)),
                       ("X kulakları karşılıklı: uçlar arası 25", (30, 112, 100), (40, -20))],
            olcu3d=[((0, 100, 125), (0, yB - 100, 125), "25", (0, 0, 0))],
            olcek=((0, -40, 0), 100, "z", "100 mm (düşey)"))


if __name__ == "__main__":
    _ana()
    rk = katli_kontrol()
    with open(os.path.join(CIKTI, "katli_kontrol_TASLAK.json"), "w") as f:
        json.dump(rk, f, ensure_ascii=False, indent=1)
    print(json.dumps(rk, ensure_ascii=False, indent=1))
    if "--render" in sys.argv:
        renderler_sistem()
