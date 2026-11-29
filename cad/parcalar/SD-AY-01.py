"""SD-AY-01 Taban plakası 100×80×3, S355MC+Z rötuş. Drenaj deliği Ø8 boru ekseninde (30, 30) (TAHMİN).
Parça koordinatı: x ∈ [0,100], y ∈ [0,80], z ∈ [0,3]."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, KAYNAKLI, olc

NO = "SD-AY-01"
DELIKLER = [(P.DK1_B / 2, P.DK1_B / 2, P.AY1_DRENAJ_D)]


def ag(renk=KAYNAKLI):
    return AG.plaka(P.AY1_X, P.AY1_Y, P.AY1_T, [(x, y, d, 7.0) for (x, y, d) in DELIKLER], 10.0, 10.0, NO, renk)


if __name__ == "__main__":
    # BOM: "ayak taban plakaları 2x (100x80x3)" 0.38 kg -> 0.19 kg/adet
    olc(ag(), NO, bom_kg=0.19)
