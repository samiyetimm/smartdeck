"""SD-XC-01 X çaprazı dış kademe (kaynaklı alt grup) — □50×2,5 L720 (P.XC_B0/XC_T/XC_L[0]), Kerem KARAR a1.9.
Kol yerel çerçeve (a = pim ekseni x, n = kol düzleminde dik [alt dikmeden uzaklaşan], s = boru ekseni), O = boru ekseni
alt pim hizasında. Alt pim (s 0, n −8): burç SD-BK-01-1 Ø16×2,75 L50, boru ekseninden 8 dikme tarafına kaçık (a1.9-3),
dikme tarafında uç yarıçapı R17 (lazer boru kesimi: x-duvarları yıldız profil), uç plakası t2,5.
Boru gövdesi s 17…703; uç bölgesi s −17…17. Kademe delikleri (pim 1, ±n yüzleri) alt uçtan L/2 − 280: 7 H + katlı (gri),
her deliğin çevresinde 20 mm RAL bandı (dikme ile aynı renk kodu). Malzeme EN 10305-5 □50×2,5 S355 (TAHMİN), Zn rötuş."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, GALV, olc
import _teleskop as TL

NO = "SD-XC-01"
RENK = (0.78, 0.60, 0.30)   # görselde X turuncu-bronz (kademe ayrımı için); gerçek yüzey galvaniz/Zn rötuş


def delikler(kol=1):
    """[(alt uçtan s, renk)]"""
    return [(v["k1_delik"], v["renk"]) for v in TL.x_delikler(kol).values()]


def kur(renk=RENK, kol=1):
    (b, t), L1 = TL.x_kademeler()[0], P.XC_L[0]
    R1 = b / 2 - P.XC_KACIK
    dl = delikler(kol)
    p = {"SD-XC-01 boru": TL.boru(b, t, R1, L1 - R1, delik_n=[s - R1 for s, _ in dl], ad=NO, renk=renk,
                                  renkli=[(s - R1, h) for s, h in dl])}
    p.update(TL.alt_uc(b, t, P.XC_KACIK, "SD-XC-01 alt uç", renk))
    return p


def ag():
    return AG.birlestir(list(kur().values()), NO)


if __name__ == "__main__":
    for k, v in kur().items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, (k, AG.kontrol(v))
    # BOM (bom_V2_v13_D70.csv): x_capraz kademe 1 □50x2.46 708 mm, 2 adet 4.89 kg → 2,445 kg/adet
    olc(ag(), NO, bom_kg=4.89 / 2)
