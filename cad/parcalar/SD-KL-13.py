"""SD-KL-13 Bacak iç kademe (kaynaklı alt grup) — □38×2,5 L565 + uç plakası SD-KL-13-2 t3 + dil SD-KL-13-3 t8×b28 (R14, e1 16, Ø10,5; Deniz 2026-12-05),
dil a'da −5 kaçık (ünite 2'de 180° → +5; düğüm çatalı iç 18'de iki dil yan yana). Dil pimi alt uçtan 637. H delikleri (pim 2)
alt uçtan k3. Tek parça çeşidi (A = B).
Yedek yol (numpy katı ağ, STEP YOK). Kurucu: _kol.kl13()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc
import _kol as K

NO = "SD-KL-13"


def kur():
    return K.kl13()


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, (k, AG.kontrol(v))
    olc(ag(), NO)
