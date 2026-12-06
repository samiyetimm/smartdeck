"""Paket B (K-34…K-42) renderleri — TASLAK, v0 dondurma adayı. E. Kaya 2026-12-07. STEP YOK (numpy katı ağ, z-tamponlu
gölgeli render cad/render.py). Çıktı cad/cikti/V2/paketB/:
  SD-URUN_paketB_H1750_TASLAK.png   ürün montajı açık H1750, EUR palet (EN 13698-1), RAL renk kodlu kademeler, etiket, ölçek
  SD-URUN_paketB_katli_TASLAK.png   tek ünite katlı (B ekseni y 224)
  SD-X_paketB_detay_ust_A.png       A tepe D-3: X kol-2 dil t8 (x 90, pim y 77, e_y 42, e_x 55), SD-DK-03-8A çatal
  SD-X_paketB_detay_ust_B.png       B tepe D-1: X kol-1 dil t8 (x 35, pim y 714, e_y 51), SD-DK-03-8B çatal
Çalıştır: python3 cad/render_paketB.py"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import render as RN
from _ortak import CIKTI
import montaj as M
import montaj_X as MX
import montaj_urun as MU

assert P.PAKET == "B", "paket B ile çalıştır (SD_PAKET=B, varsayılan)"
ALT = MU.ALT


def urun_H1750():
    g = MU.urun("H1750"); H = MX.POZ["H1750"][0]
    ag_ = [v for d in g.values() for v in d.values()]
    pal = M.palet()
    up = M.palet(z_ust=H + P.DK3_KAPAK_T + P.PALET_H)
    RN.sahne(pal + up + ag_, os.path.join(CIKTI, "SD-URUN_paketB_H1750_TASLAK.png"), elev=18, azim=-52, dpi=170,
             baslik="SmartDeck paket B — açık en yüksek H1750 (etiket 250 kg, K-42) — TASLAK — v0 dondurma adayı",
             alt_yazi=ALT,
             etiketler=[("dikme □70×2,5 / □63,4×2,5", (35, 35, 600), (30, -70)),
                        ("SD-DK-03A başlık (kovan □70×2,5 L42)", (35, 35, H + 20), (-10, 40)),
                        ("yatay kol □40/35×1,5", (900, 35, H - 17), (20, -40)),
                        ("bacak □50/44/38×2,5", (400, 35, H * 0.55), (-60, -50)),
                        ("X çaprazı □50/44×2,5 + □38×3,0, üst dil t8", (60, 400, H * 0.5), (-90, 10)),
                        ("ünite 2 (180° döndürülmüş)", (1165, 765, 300), (40, 30)),
                        ("EUR palet 1200×800×144 (EN 13698-1)", (600, 0, 72), (30, -40))],
             olcek=((0, -100, 0), 500.0, "x", "500 mm"))


def katli():
    g = MU.unite("katlı"); ag_ = [v for d in g.values() for v in d.values()]
    RN.sahne(M.palet() + ag_, os.path.join(CIKTI, "SD-URUN_paketB_katli_TASLAK.png"), elev=22, azim=-40,
             sinir=((-60, -60, -80), (420, 420, 1100)),
             baslik=f"Paket B — ünite katlı (H1000, B ekseni y {P.B_KATLI_Y:.0f}, X pimli, bacaklar yukarı) — TASLAK — v0 dondurma adayı",
             alt_yazi=ALT,
             etiketler=[("başlık duvarı z 1063", (-8, 30, 1063), (-60, 20)), ("pençe z −54", (-4, 120, -40), (-60, -20)),
                        (f"B ekseni y {P.B_KATLI_Y:.0f} (rev D 210; A e_y 42 → +14)", (35, P.B_KATLI_Y, 1000), (60, 20))],
             olcek=((250, -40, -60), 200.0, "y", "200 mm"))


def detay_ust():
    H = 1750.0
    g = MX.unite_kisa("H1750"); ag_ = [v for d in g.values() for v in d.values()]
    zp = H + P.DK3_X_PIM_Z
    # A tepe (D-3): kol-2 x 90
    ya = P.X_UST_Y_A
    RN.sahne(ag_, os.path.join(CIKTI, "SD-X_paketB_detay_ust_A.png"), elev=18, azim=-30,
             sinir=((-20, -20, H - 200), (150, 210, H + 40)),
             baslik=f"Paket B A tepesi D-3: X kol-2 üst dili t8×b28 (x 90, pim y {ya:.0f}, e_y 42, e_x 55), SD-DK-03-8A çatal — TASLAK",
             alt_yazi=ALT,
             etiketler=[("SD-DK-03-8A çatal 2 × t4, iç 9 (kol kulağı #2 + kapağa kaynaklı)", (98, ya + 10, zp + 10), (50, 40)),
                        ("SD-XC-03-3 dil t8×b28, Ø10,5 (K-39)", (90, ya + 20, zp - 25), (60, -10)),
                        ("SD-PM-10 Ø10 uç pimi (baş +x)", (100, ya, zp), (70, 10)),
                        ("SD-XC-03 □38×3,0 + uç plakası t8 (pimden 85)", (90, ya + 35, zp - 85), (60, -30)),
                        ("çentik: yatay kol uç pimi ucu (y 61–66)", (94, 63, H - 17), (-120, 40)),
                        ("SD-DK-03A kovan □70×2,5 L42", (35, 35, H - 20), (-100, 10))],
             olcek=((140, 0, H - 190), 50.0, "y", "50 mm"))
    # B tepe (D-1): kol-1 x 35
    yb = P.X_UST_Y_B
    RN.sahne(ag_, os.path.join(CIKTI, "SD-X_paketB_detay_ust_B.png"), elev=18, azim=-140,
             sinir=((-20, 600, H - 200), (130, 810, H + 40)),
             baslik=f"Paket B B tepesi D-1: X kol-1 üst dili t8×b28 (x 35, pim y {yb:.0f}, e_y 51), SD-DK-03-8B çatal — TASLAK",
             alt_yazi=ALT,
             etiketler=[("SD-DK-03-8B çatal 2 × t4, iç 9 (kovan yüzü + kapak)", (43, yb - 10, zp + 10), (-60, 40)),
                        ("SD-XC-03-3 dil t8×b28", (35, yb - 20, zp - 25), (-80, -10)),
                        ("SD-PM-10 Ø10 uç pimi", (47, yb, zp), (-90, 20)),
                        ("SD-XC-03 □38×3,0 (pimden 85)", (35, yb - 40, zp - 85), (-80, -30)),
                        ("SD-DK-03B kovan □70×2,5 L42", (35, 765, H - 20), (40, 10))],
             olcek=((0, 610, H - 190), 50.0, "y", "50 mm"))


if __name__ == "__main__":
    detay_ust()
    urun_H1750()
    katli()
    print("tamam")
