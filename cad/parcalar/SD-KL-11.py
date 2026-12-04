"""SD-KL-11 Bacak dış kademe (kaynaklı alt grup) — □50×2,5 L660 (X dış kademesiyle aynı kesit ve alt uç: 8 kaçık burç, R17),
H delikleri (pim 1, ±n) alt pimden k1 = L_B/2 − (L2 + L3 − L1 + R1)/2 + 40 + 17; 7 H + katlı, RAL bantları. a1.9-7.
Yedek yol (numpy katı ağ, STEP YOK). Kurucu: _kol.kl11()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc
import _kol as K

NO = "SD-KL-11"


def kur():
    return K.kl11()


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, (k, AG.kontrol(v))
    olc(ag(), NO)
