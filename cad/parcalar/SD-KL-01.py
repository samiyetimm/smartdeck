"""SD-KL-01 Yatay kol dış kademe (kaynaklı alt grup) — □40×1,5, pim A ucu (s 0): x-duvarları R20 lazer kesim + SD-BK-01-1 burç
Ø16×2,75 L40 (eksende), boru s 20…590, kilit delikleri 2× Ø10,5 ±a yüzlerinde s 550 (açık uçtan 40), düğüm plakaları
SD-KL-01-3 2× t4 (iç 18) kol altında s 488…528, alt ucu R20, delik Ø10,5 (s 508, n −40). Kerem KARAR a1.9-6/7, kararlar 2026-12-04.
BOM: kol □40×1,5 (bom_V2_v13_D70) — dış kademe payı TAHMİN.
Yedek yol (numpy katı ağ, STEP YOK). Kurucu: _kol.kl01()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc
import _kol as K

NO = "SD-KL-01"


def kur():
    return K.kl01()


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, (k, AG.kontrol(v))
    olc(ag(), NO)
