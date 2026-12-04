"""SD-KL-02 Yatay kol iç kademe (kaynaklı alt grup) — □35×1,5 L556 (s −576…−20, pim B s 0), uç kovanı SD-KL-02-2 □40×2,5 L30
(s −50…−20, boruya geçme + kaynak), pim B ucu R20 + SD-BK-01-1 burç. Kilit delikleri 2× Ø10,5 ±a: açık s −466 (pim–pim 1016),
katlı s −95 (pim–pim 645, 2026-12-05 düzeltme: 620'de uç kovanı dış boruya çarpıyordu).
Yedek yol (numpy katı ağ, STEP YOK). Kurucu: _kol.kl02()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc
import _kol as K

NO = "SD-KL-02"


def kur():
    return K.kl02()


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, (k, AG.kontrol(v))
    olc(ag(), NO)
