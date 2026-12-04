"""SD-KL-12 Bacak orta kademe — □44×2,5 L645 (EN 10305-5 özel), 2 sabit delik Ø10,5 (±n) uçlardan 40, renk bandı yok.
Yedek yol (numpy katı ağ, STEP YOK). Kurucu: _kol.kl12()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc
import _kol as K

NO = "SD-KL-12"


def kur():
    return K.kl12()


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, (k, AG.kontrol(v))
    olc(ag(), NO)
