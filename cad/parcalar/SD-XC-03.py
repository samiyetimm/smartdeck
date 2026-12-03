"""SD-XC-03 X çaprazı iç kademe (kaynaklı alt grup) — □38×2,5, alt uçtan üst pime 677 (P.XC_L[2]).
Üst pim (s' = 0) eksende (a1.9-3: kaçıklık yok), uç yarım daire R19 (x-duvarları lazer kesim), burç SD-BK-01-1
Ø16×2,75 L38; çatal iç açıklığı 40 (SD-DK-03-8). Kademe delikleri (pim 2, ±n yüzleri) alt uçtan 1000 − L/2: 7 H + katlı,
RAL bantları. Yerel s: alt uçtan; üst pim s = 677."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc
import _teleskop as TL

NO = "SD-XC-03"
RENK = (0.66, 0.52, 0.26)


def delikler():
    return [(v["k3_delik"], v["renk"]) for v in TL.x_delikler().values()]


def kur(renk=RENK):
    (b, t), L3 = TL.x_kademeler()[2], P.XC_L[2]
    dl = delikler()
    p = {"SD-XC-03 boru": TL.boru(b, t, 0.0, L3 - b / 2, delik_n=[s for s, _ in dl], ad=NO, renk=renk, renkli=dl)}
    for k, v in TL.ust_uc(b, t, "SD-XC-03 üst uç", renk).items():
        p[k] = v.tasi((0, 0, L3))
    return p


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, (k, AG.kontrol(v))
    olc(ag(), NO, bom_kg=3.78 / 2 * 696 / 708)
