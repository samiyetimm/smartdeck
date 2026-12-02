"""SD-BK-04 Düz yarım manşon (yalnız B dikmesi; ÖNERİ M-1): soğuk büküm L 73×73×3, ri 4, boy 180, S350GD+Z275.
SD-BK-03-1 ile aynı profil ve boy, kulaksız. B'de borunun dış yüzlerine (x = 0 ve y = 800) oturur ve SD-BK-03-1 ile
uç uca kaynakla kapalı halka yapar (A'da bu görevi L kılıf SD-DA-01 görür). Dış yüz çıkıntısı 3 mm (≤ 8, §14.3-7).
Parça koordinatı: dış köşe orijinde, malzeme x,y ≥ 0 (SD-DA-01 ile aynı yönelim), z ∈ [0, 80]."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc

NO = "SD-BK-04"
RENK = (0.66, 0.70, 0.74)


def ag(renk=RENK):
    pr, S, sab = AG.L_profil(P.BK3_A, P.BK3_T, P.DK_RO)
    return AG.kalin_sac(pr, S, sab, 0.0, P.BK3_L, [], P.BK3_T, [], False, hs=8.0, hz=10.0, ad=NO, renk=renk)


if __name__ == "__main__":
    olc(ag(), NO)
