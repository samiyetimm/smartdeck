"""SD-DA-01 L kılıf (köşe pabucu) L65×65×3, L300. S355MC+Z (TAHMİN: Kerem malzeme teyidi), kaynak sonrası
çinkoca zengin boya rötuşu (şartname §13.7-3). İç köşe radyüsü ri = 4 (boru dış radyüsü ile eş merkezli).
Parça koordinatı: dış köşe orijinde, dış yüzler x = 0 ve y = 0, malzeme x,y ≥ 0, z ∈ [0, 300]."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, KAYNAKLI, olc

NO = "SD-DA-01"


def ag(renk=KAYNAKLI):
    pr, S, sab = AG.L_profil(P.DA1_A, P.DA1_T, P.DA1_RI)
    return AG.kalin_sac(pr, S, sab, 0.0, P.DA1_L, [], P.DA1_T, [], False, hs=8.0, hz=20.0, ad=NO, renk=renk)


if __name__ == "__main__":
    # BOM: "L köşe pabucu 50x50x3, 300 mm" 0.70 kg (kesit 50 -> 65 büyüdü, Kerem KARAR)
    olc(ag(), NO, bom_kg=0.70)
