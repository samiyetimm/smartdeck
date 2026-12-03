"""SD-DK-03A/B köşe başlığı — bağlam render'ı, yarım kesit yakın plan ve çakışma kontrolü (Kerem inceleme A-1, A-2).
Bağlam: SD-DA-00 rev B (A dikmesi) + SD-DK-02 rev C iç boru H1000/H1750 + SD-DK-03A + yatay kol ucu (□40×1,5, SD-BK-01 burç)
+ X kol-2 üst ucu (□38×2,5, SD-BK-01 burç) + alt palet ve ÜST palet (EN 13698-1, alt yüzü H + 3).
Çalıştır: python3 cad/montaj_DK03.py → cad/cikti/V2/revB/SD-DK-03A_*.png, cakisma_DK03.json (STEP YOK)."""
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
import _teleskop as TL

A3 = yukle("SD-DK-03A")
KOL_RENK = (0.36, 0.52, 0.70)
X_RENK = (0.78, 0.60, 0.30)
KESIT = (0.80, 0.22, 0.18)
ALT = "SD-DK-03A · STEP YOK (numpy katı ağ) · E. Kaya 2026-12-04 · Kerem KARAR a1.9 · denetim bekliyor"


def H_of(k):
    return M.H_kademe(k)


def kol_ucu(H, aci=0.0, boy=420.0, tip="A"):
    """Yatay kol ucu (stub): pim (x 92, y 35, z H − 17), kol +x'e gider; aci: pim (y) ekseni etrafında dönüş (°, + yukarı)."""
    pin = np.array([P.DK1_B + 22.0, P.DK1_B / 2, H + P.DK3_KOL_PIM_Z])
    a = np.deg2rad(aci); d = np.array([np.cos(a), 0, np.sin(a)])
    cf = TL.cerceve(pin + d * boy, pin, 0.0, np.array([0, 0, 1.0]) if True else None)
    b, t = P.KL_B0, P.KL_T
    p = {"kol borusu": TL.boru(b, t, 0.0, cf["L"] - b / 2, ad="SD-KL-01", renk=KOL_RENK)}
    for k, v in TL.ust_uc(b, t, "SD-KL-01 uç", KOL_RENK).items():
        p[k] = v.tasi((0, 0, cf["L"]))
    out = {k: TL.yerlestir(v, cf) for k, v in p.items()}
    if tip == "B":
        out = {k: A3._ayna_y(v) for k, v in out.items()}
    return out


def x_ust_ucu(H, yB=None, boy=380.0):
    """X kol-2 üst ucu (A tepesi, pim y 92, z H − 30, eksen x 87), B alt pimine (y 708, z 50) doğru, □38 son kademe."""
    yb = P.PALET_W - P.DK3_X_PIM_Y if yB is None else yB - P.DK3_X_PIM_Y
    P1 = np.array([87.0, P.DK3_X_PIM_Y, H + P.DK3_X_PIM_Z]); P0 = np.array([87.0, yb, 50.0])
    cf = TL.cerceve(P0, P1, 0.0, np.array([0, -1.0, 0]))
    b = P.XC_B0 - (P.XC_N - 1) * P.XC_ADIM; t = P.XC_T
    p = {"X kademe 3": TL.boru(b, t, cf["L"] - boy, cf["L"] - b / 2, ad="SD-XC-03", renk=X_RENK)}
    for k, v in TL.ust_uc(b, t, "SD-XC-03 üst uç", X_RENK).items():
        p[k] = v.tasi((0, 0, cf["L"]))
    return {k: TL.yerlestir(v, cf) for k, v in p.items()}


def ust_palet(H, kes=(330, 300)):
    return M.palet(z_ust=H + P.DK3_KAPAK_T + P.PALET_H, kes=kes)


def sahne_parcalari(H, kes=(330, 300)):
    da = MB.sd_da_00(); ib = MB.ic_boru(H); pp = MB.pim()
    bas = A3.kur("A", H)
    return da, ib, pp, bas, kol_ucu(H), x_ust_ucu(H), M.palet(kes=kes), ust_palet(H, kes)


# ------------------------------------------------------------------ çakışma
def _g(a, b, n=2500):
    return int(AG.girisim(a, b, n)[0])


def kontroller():
    r = {"aciklama": "Girişim: ortak hacimde rastgele nokta (AG.girisim, 2500 örnek) — 0 = çakışma yok. "
                     "Mesafe değerleri sınır kutusu/geometri hesabı.", "cakisma": {}, "mesafe_mm": {}}
    c, d = r["cakisma"], r["mesafe_mm"]
    for k in (0, 6):
        H = H_of(k); tag = f"H{H:.0f}"
        da, ib, pp, bas, kol, xu, pal, up = sahne_parcalari(H, kes=None)
        kay = A3.kaynakli(bas); pim = AG.birlestir([bas[k_] for k_ in bas if k_.startswith("SD-PM-12 buton")])
        dis = da["SD-DK-01"]
        d[f"{tag} kovan alt ucu z − dış boru tepesi z (≥ 5, C-5)"] = round(
            float(bas["SD-DK-03-1 kovan"].sinir()[0][2] - dis.sinir()[1][2]), 2)
        for ad, g in kay.items():
            c[f"{tag} {ad} × SD-DK-01 dış boru"] = _g(g, dis)
            c[f"{tag} {ad} × SD-PM-02 yay gövdesi"] = _g(g, da["SD-PM-02"])
            c[f"{tag} {ad} × iç boru"] = _g(g, ib)
            for i, t in enumerate(up):
                if AG.kesisim_kutu(g, t):
                    c[f"{tag} {ad} × üst palet {t.ad}"] = _g(g, t)
        c[f"{tag} SD-PM-12 buton × iç boru (rev C delik)"] = _g(pim, ib)
        for ad in ("SD-DK-03-1 kovan", "SD-DK-03-2 iç tapa", "SD-DK-03-6 ara lam -y"):
            c[f"{tag} SD-PM-12 buton × {ad}"] = _g(pim, bas[ad])
        # kol: takılı (0°) ve sökülürken dönen (−60…+20°)
        for aci in (-60, -40, -20, 0, 10, 20):
            kk = AG.birlestir(list(kol_ucu(H, aci).values()))
            for ad in ("SD-DK-03-3 kapak", "SD-DK-03-9 kol kulağı #1", "SD-DK-03-9 kol kulağı #2", "SD-DK-03-1 kovan",
                       "SD-DK-03-8 X çatalı #1", "SD-DK-03-7 sırt"):
                c[f"{tag} kol ucu {aci:+d}° × {ad}"] = _g(kk, bas[ad])
        xx = AG.birlestir(list(xu.values()))
        for ad, g in kay.items():
            c[f"{tag} X kol-2 üst ucu × {ad}"] = _g(xx, g)
        c[f"{tag} X kol-2 üst ucu × dış boru"] = _g(xx, dis)
        c[f"{tag} X kol-2 üst ucu × iç boru"] = _g(xx, ib)
        c[f"{tag} kol ucu × X kol-2 üst ucu"] = _g(AG.birlestir(list(kol_ucu(H).values())), xx)
        # duvar iç yüzü ↔ üst palet
        upx = min(t.sinir()[0][0] for t in up); upy = min(t.sinir()[0][1] for t in up)
        d[f"{tag} duvar −x iç yüzü ↔ üst palet x = 0 yüzü"] = round(float(upx - bas["SD-DK-03-4 duvar -x"].sinir()[1][0]), 2)
        d[f"{tag} duvar −y iç yüzü ↔ üst palet y = 0 yüzü"] = round(float(upy - bas["SD-DK-03-5 duvar -y"].sinir()[1][1]), 2)
        d[f"{tag} üst palet alt yüzü − kapak üstü"] = round(float(min(t.sinir()[0][2] for t in up)
                                                                  - bas["SD-DK-03-3 kapak"].sinir()[1][2]), 2)
        kol0 = kol_ucu(H)
        d[f"{tag} kol üst yüzü − kapak üstü (0 hedef)"] = round(float(max(v.sinir()[1][2] for v in kol0.values())
                                                                       - bas["SD-DK-03-3 kapak"].sinir()[1][2]), 2)
        d[f"{tag} kol ucu x_min − kapak kesiği x 70 (≥ 2)"] = round(float(min(v.sinir()[0][0] for v in kol0.values()) - 70.0), 2)
        d[f"{tag} X üst ucu y_min (sırt y 70–74 ile y'de 1 mm örtüşür → z'de ayrık)"] = round(
            float(min(v.sinir()[0][1] for v in xu.values())), 2)
        d[f"{tag} sırt alt yüzü z' −8 − X üst ucu z'_max (≥ 2)"] = round(
            float(-P.DK3_SIRT_H - (max(v.sinir()[1][2] for v in xu.values()) - H)), 2)
    r["toplam_girisim"] = int(sum(v for v in c.values()))
    r["kontrol_sayisi"] = len(c)
    with open(os.path.join(CIKTI, "cakisma_DK03.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print("çakışma:", r["kontrol_sayisi"], "kontrol, toplam girişim", r["toplam_girisim"])
    for k, v in d.items():
        print("  ", k, v)
    return r


# ------------------------------------------------------------------ render
def _kesit_kapaklari(H, x=35.0):
    """x = 35 yarım kesit kapakları (kırmızı) — y–z düzleminde ince kutular (kesilen parçaların kesit yüzleri)."""
    e = 0.4; z = lambda zp: H + zp
    k = []
    def kp(y0, y1, z0, z1):
        k.append(AG.kutu(x - e, x, y0, y1, z0, z1, 5.0, "kesit", KESIT))
    kp(0, 2, z(-42), z(-26.25)); kp(0, 2, z(-15.75), z(0)); kp(68, 70, z(-42), z(-26.25)); kp(68, 70, z(-15.75), z(0))
    kp(5, 8, z(-70), z(-26.25)); kp(5, 8, z(-15.75), z(0)); kp(62, 65, z(-70), z(-26.25)); kp(62, 65, z(-15.75), z(0))
    kp(2.5, 4.5, z(-120), z(-26.25)); kp(2.5, 4.5, z(-15.75), z(0)); kp(65.5, 67.5, z(-120), z(-26.25))
    kp(65.5, 67.5, z(-15.75), z(0))
    kp(0, 2, M.Z0 + 860, M.Z0 + P.DK1_L); kp(68, 70, M.Z0 + 860, M.Z0 + P.DK1_L)
    kp(-5, 112, z(0), z(3)); kp(-8, -5, z(-42), z(63)); kp(-5, 0, z(-42), z(-26.25)); kp(-5, 0, z(-15.75), z(0))
    kp(0, 12, z(-26), z(-16)); kp(58, 70, z(-26), z(-16))     # butonlar
    return k


def renderler():
    H = H_of(0)
    da, ib, pp, bas, kol, xu, pal, up = sahne_parcalari(H)
    grp = list(da.values()) + [ib] + pp + list(bas.values()) + list(kol.values()) + list(xu.values())
    # 1. bağlam izometrik (alt + üst palet köşesi)
    RN.sahne(pal + up + grp, os.path.join(CIKTI, "SD-DK-03A_baglam_H1000.png"), elev=14, azim=38,
             sinir=((-60, -60, H - 260), (330, 300, H + 170)),
             baslik="SD-DK-03A köşe başlığı — A dikmesi tepesinde, H1000 (H_gerçek 1003), üst palet köşe takozu oturmuş",
             alt_yazi=ALT, etiketler=[
                 ("SD-DK-03A başlık: X1 çatalı (iç 40), kapak, duvarlar t3", (111, 105, H - 45), (60, 20)),
                 ("üst EUR palet (köşe takozu kapak üstünde)", (200, 150, H + 80), (30, 40)),
                 ("yatay kol □40×1,5 ucu (pim x 92, z H − 17)", (300, 55, H - 17), (-30, -50)),
                 ("X kol-2 □38×2,5 üst ucu (pim y 92, z H − 30)", (87, 200, H - 120), (40, -30)),
                 ("SD-DK-02 rev C iç boru □65", (67.5, 50, H - 30), (-90, -40)),
                 ("SD-DK-01 dış boru □70 (tepe z 953)", (70, 60, 900), (-90, -60))],
             olcek=((-40, -40, H - 240), 100.0, "x", "100 mm"))
    # 2. yakın plan: başlık, kol ucu, X ucu (üst palet yok)
    RN.sahne(grp, os.path.join(CIKTI, "SD-DK-03A_detay_cataller.png"), elev=24, azim=40,
             sinir=((-20, -20, H - 110), (230, 210, H + 70)),
             baslik="SD-DK-03A — yakın plan: yatay kol çatalı K1 (iç 44) ve X kol-2 kaçık üst çatalı X1 (iç 40), H1000",
             alt_yazi=ALT, etiketler=[
                 ("K1: SD-DK-03-9 × 2, pim Ø10 (eksen y)", (107, 11, H - 30), (40, 30)),
                 ("X1: SD-DK-03-8 × 2, pim Ø10 (eksen x)", (111, 100, H - 50), (40, -20)),
                 ("SD-BK-01 burç Ø16×2,75", (87, 92, H - 30), (-60, -45)),
                 ("kapak kol kesiği (x ≥ 70, y 13–57)", (100, 35, H + 3), (-40, 45)),
                 ("SD-PM-12 buton (çıkıntı 0)", (35, 70, H - 21), (-70, 15))],
             olcek=((140, -10, H - 100), 50.0, "y", "50 mm"))
    # 3. yarım kesit x = 35 (pim P1, kovan, tapa, iç boru)
    kirp = ((-100, -100, 0), (35.0, 400, 3000))
    RN.sahne(grp, os.path.join(CIKTI, "SD-DK-03A_detay_kesit_pim.png"), elev=12, azim=-12, kirp=kirp,
             kirpma_disi=_kesit_kapaklari(H), sinir=((-10, -15, H - 130), (35, 120, H + 70)),
             baslik="SD-DK-03A — yarım kesit x = 35: SD-PM-12 V-yaylı buton kilidi (tapa içinde, kovan yüzünde çıkıntı 0)",
             alt_yazi=ALT + " · kesit yüzleri kırmızı", etiketler=[
                 ("SD-DK-03-2 iç tapa □60×3 (iç boruyu arkadan destekler)", (35, 35, H - 60), (60, -30)),
                 ("SD-DK-03-1 kovan □70×2 L42", (35, 69, H - 35), (70, 10)),
                 ("SD-DK-02 iç boru □65×2 (0,5/taraf)", (35, 66, H - 100), (70, -10)),
                 ("SD-PM-12 buton Ø10 + V yay", (35, 10, H - 21), (-60, -30)),
                 ("kapak t3 (üstü H + 3)", (35, 50, H + 3), (40, 30)),
                 ("duvar t3 + ara lam t5", (35, -6, H + 30), (-60, 20))],
             olcek=((35, 0, H - 125), 50.0, "y", "50 mm"))


if __name__ == "__main__":
    kontroller()
    if "--render" in sys.argv:
        renderler()
