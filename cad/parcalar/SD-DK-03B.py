"""SD-DK-03B Köşe başlığı, B dikmesi (kaynaklı grup). Geometri SD-DK-03A.py içinde kur("B") ile (Kerem KARAR a1.9:
A ve B ayrı kaynaklı gruplar, ayna değil). Farklar: duvarlar −x ve +y; X kol-1 üst çatalı dikme ekseninde (plakalar x 11–15,
55–59; sırt x 15–55); pim −y'den takılır. Diğer kalemler (kovan, tapa, kapak, duvarlar, ara lam, kol kulağı, X çatal
plakası) 03A ile ortak parça numarasıdır.
Çalıştır: python3 cad/parcalar/SD-DK-03B.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc, yukle

NO = "SD-DK-03B"
_A = yukle("SD-DK-03A")


def kur(H=0.0, pimli=True):
    return _A.kur("B", H, pimli)


def ag():
    return _A.ag("B")


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"], k
    olc(ag(), NO, bom_kg=0.47)
