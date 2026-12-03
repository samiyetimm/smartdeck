"""SD-XC-02 X çaprazı orta kademe — □44×2,5 L700 (EN 10305-5 özel ölçü, a1.9-1). Yerel s: alt uçtan (0…700).
İki sabit delik Ø10,5 +0,2/0 (±n yüzleri) uçlardan 40: alt delik = pim 1 (kademe 1'in H deliğine), üst delik = pim 2
(kademe 3'ün H deliğine). Delik eş eksen Ø0,2; konum ±0,3 (uçtan, birikimsiz)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc
import _teleskop as TL

NO = "SD-XC-02"
RENK = (0.72, 0.56, 0.28)


def kur(renk=RENK):
    (b, t), L2 = TL.x_kademeler()[1], P.XC_L[1]
    e = P.XC_E_SABIT
    return {NO: TL.boru(b, t, 0.0, L2, delik_n=[e, L2 - e], ad=NO, renk=renk)}


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    olc(ag(), NO, bom_kg=4.34 / 2 * 700 / 708)
