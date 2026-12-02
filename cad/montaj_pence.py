"""SD-AY-02 pençe TASLAK montajı (2026-12-03): A köşesinde SD-DA-00 rev B + EUR palet; çakışma, temas, kütle, render.
Bağlantı braketi (SD-AY-03) modellenmedi → TASLAK. STEP YOK.
Çalıştır: python3 cad/montaj_pence.py [--render] -> cad/cikti/V2/revB/SD-AY-02_*.{json,png}
"""
import os, sys, json
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
from _ortak import yukle, CIKTI
import montaj as M
import montaj_revB as MB

AY2 = yukle("SD-AY-02")


def kontroller():
    pg = AY2.gruplar(); pal = M.palet(); da = MB.sd_da_00()
    r = {"cakisma": {}, "temas": {}, "kutle_kg": {}, "not": []}
    for kp, vp in pg.items():
        r["cakisma"][f"{kp} × palet (tüm parçalar)"] = sum(AG.girisim(vp, t, 1500)[0] for t in pal)
        r["cakisma"][f"{kp} × SD-DA-00 rev B"] = sum(AG.girisim(vp, v, 1500)[0] for v in da.values())
    # B köşesi (y aynası) × SD-DB-00 rev B
    db = MB.sd_db_00()
    r["cakisma"]["B: SD-AY-02 (ayna) × SD-DB-00 rev B"] = sum(AG.girisim(AY2.yB(vp), v, 1500)[0]
                                                            for vp in pg.values() for v in db.values())
    r["cakisma"]["B: SD-AY-02 (ayna) × palet"] = sum(AG.girisim(AY2.yB(vp), t, 1500)[0] for vp in pg.values() for t in pal)
    # temas: tırnak üst yüzü z = −44 = enine tahta alt yüzü
    z_enine_alt = -(P.EP_UST_T + P.EP_ENINE_T)
    tl, th = pg["SD-AY-02 tırnak"].sinir()
    r["temas"]["tırnak üst z / enine tahta alt z"] = [float(th[2]), z_enine_alt]
    r["temas"]["kavrama alanı mm² (x 0–65 × b 100)"] = float((th[0] - 0) * (th[1] - tl[1]))
    r["temas"]["gerekli (Deniz, 19,2 kN, C24 f_c90 TAHMİN)"] = 5100
    r["temas"]["takoz y-boşluğu mm"] = float(tl[1] - P.EP_TAKOZ_Y)
    bl, bh = pg["SD-AY-02 bacak"].sinir()
    r["temas"]["dış yüz çıkıntısı mm (bütçe 8, P-2)"] = float(-bl[0])
    r["temas"]["R-8 köşe zarfı: pençe x_min"] = float(bl[0])
    m = {k: round(AG.hacim(v) * P.RHO, 4) for k, v in pg.items()}
    r["kutle_kg"] = {"SD-AY-02": round(sum(m.values()), 3), "kalemler": m,
                     "a1.6 145×50×8 TAHMİN karşılığı": round(145 * 50 * 8 * P.RHO, 3)}
    r["not"] = ["Bağlantı braketi SD-AY-03 (pençe ↔ taban plakası/L kılıf, y 73→102) MODELLENMEDİ → TASLAK",
                "Büküm keskin modellendi (iç R 15 TAHMİN)", "P-2: Kerem KARAR seçenek 2 → bacak t8 (çıkıntı 8), tırnak t10 kaynaklı; Deniz kontrolü bekliyor",
                "Sıra kilidi T-14.1 için yer: bacak üstü z 0…60, mafsal deliği z 30 (mekanizma yok)"]
    return r


def render():
    import render as R
    da = MB.sd_da_00(); pg = list(AY2.gruplar().values())
    R.sahne(M.palet(kes=(330, 480)) + list(da.values()) + pg, os.path.join(CIKTI, "SD-AY-02_TASLAK_izometrik.png"),
            elev=12, azim=-150, kirp=((-60, -60, -170), (340, 500, 340)), sinir=((-40, -20, -150), (220, 470, 320)),
            zoom=1.05, boyut=(11.7, 8.3),
            baslik="TASLAK — SD-AY-02 pençe (bacak t8, tırnak t10 × b100, S355MC): enine + üst tahta paketinin altını kavrar (A köşesi, x = 0 yüzü)",
            alt_yazi="TASLAK · bağlantı braketi yok · P-3 ≥ 19,2 kN (Deniz el hesabı) · STEP YOK · E. Kaya 2026-12-03",
            etiketler=[("SD-AY-02 bacak t8, Ø10,5 mafsal deliği z 30", (-10, 152, 30), (-60, 40)),
                       ("tırnak 65 × 100 × 10 → enine tahta alt yüzü z −44", (30, 152, -49), (-80, -40)),
                       ("köşe takozu 145×100×78", (0, 50, -90), (40, -30)),
                       ("enine tahta 145×22 + üst tahta 22 (kavrama 44)", (0, 250, -30), (-40, 30)),
                       ("SD-DA-00 rev B", (0, 35, 250), (30, 20)),
                       ("bağlantı braketi YOK (SD-AY-03, açık)", (-5, 88, 40), (-30, 60))],
            olcek=((-30, 470, -144), 100, "z", "100 mm"))


if __name__ == "__main__":
    r = kontroller()
    with open(os.path.join(CIKTI, "SD-AY-02_TASLAK_kontrol.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if "--render" in sys.argv:
        render()
