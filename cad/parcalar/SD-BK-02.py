"""SD-BK-02 Dikme çatal kulak plakası 40×40×4, S355MC. Delik Ø10,5 +0,1/0, merkez boru yüzünden 22, kenar 18.
Parça koordinatı: x = çıkıntı (0 = boruya kaynaklı kenar), y = yükseklik, z = kalınlık [0,4]; delik (22, 20)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, KAYNAKLI, olc

NO = "SD-BK-02"


def ag(renk=KAYNAKLI):
    return AG.plaka(P.BK2_C, P.BK2_H, P.BK2_T, [(P.BK2_E, P.BK2_H / 2, P.BK2_D, 8.0)], 6.0, 6.0, NO, renk)


if __name__ == "__main__":
    # BOM: "kol mafsal braketleri / kulaklar" 0.50 kg toplam (ünite), ayrıntısız -> karşılaştırma yok
    olc(ag(), NO)
