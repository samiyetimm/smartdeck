"""SD-DK-01 Dikme dış boru □60×60×2,0 L950 (A ve B ortak). S350GD+Z275, EN 10305-5.
Parça koordinatı: dış yüzler x,y ∈ [0, 60], z ∈ [0, 950] (alt uç z = 0).
Kademe yuvası: Ø14,5 +0,2/0, z = 905 (üst uçtan 45), −x ve +x yüzlerinde, y = 30 (pim ekseni x).
Çalıştır: python3 cad/parcalar/SD-DK-01.py  -> cad/cikti/V2/stl/SD-DK-01.stl + ölçüm."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, GALV, olc

NO = "SD-DK-01"
DELIKLER = [  # (yüz, z, çap) — parça koordinatı
    ("-x", P.DK1_DELIK_Z, P.DK1_DELIK_D), ("+x", P.DK1_DELIK_Z, P.DK1_DELIK_D)]


def ag(renk=GALV):
    b = P.DK1_B
    pr, S, sab, yuz = AG.kare_profil(b, P.DK_RO, b / 2, b / 2)
    dl = [(yuz[f], z, d, 10.0) for (f, z, d) in DELIKLER]
    return AG.kalin_sac(pr, S, sab, 0.0, P.DK1_L, [], P.DK1_T, dl, True, hs=7.0, hz=20.0, ad=NO, renk=renk)


if __name__ == "__main__":
    # BOM (analiz/sonuclar/bom_V2.csv): dikme kademe 1 □60x1.96 950 mm 2 adet 6.91 kg -> 3.455 kg/adet
    olc(ag(), NO, bom_kg=6.91 / 2)
