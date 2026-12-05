"""SD-DK-02 Dikme iç boru □55×55×2,0 L997 (A ve B ortak). S350GD+Z275.
Parça koordinatı: x,y ∈ [0, 55], z ∈ [0, 997], üst uç z = 997.
7 kademe deliği Ø14,5 (rev B: Ø16,5) +0,2/0; rev C (2026-12-04): +2 × Ø10,5 ±y yüzlerinde üst uçtan 21 (SD-DK-03 pimi), üst uçtan 92 + k·125 (k = 0..6), ±x yüzlerinde, y = 27,5.
Renk kodu: her deliğin çevresinde 20 mm RAL bant (k=0 beyaz H1000 ... k=6 siyah H1750)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, GALV, olc, hex2rgb

NO = "SD-DK-02"
BANT = 20.0  # mm, renk bandı yüksekliği (TAHMİN; Zeynep etiket tasarımı)


def delik_z():
    return [P.DK2_L - u for u in P.DK2_DELIK_UST]


def ag(renk=GALV, renkli=True):
    b = P.DK2_B
    pr, S, sab, yuz = AG.kare_profil(b, P.DK2_RO, b / 2, b / 2)
    dl = []
    for z in delik_z():
        dl += [(yuz["-x"], z, P.DK1_DELIK_D, 10.0), (yuz["+x"], z, P.DK1_DELIK_D, 10.0)]
    if P.DK2_REV_C:   # rev C (Kerem KARAR a1.9-2c): başlık pimi SD-PM-10, üst uçtan 21'de 2 × Ø10,5 (±y yüzleri)
        dl += [(yuz[f], P.DK2_L + P.DK3_PIM_Z, P.XC_DELIK_D, 8.0) for f in ("-y", "+y")]
    zs = []
    for z in delik_z():
        zs += [z - BANT / 2, z + BANT / 2]
    a = AG.kalin_sac(pr, S, sab, 0.0, P.DK2_L, [], P.DK2_T, dl, True, hs=7.0, hz=20.0, ad=NO, renk=renk)
    if renkli:
        C = np.tile(renk, (len(a.T), 1))
        c = a.V[a.T].mean(1)
        r = np.hypot(c[:, 0] - b / 2, c[:, 1] - b / 2)
        dis = r > b / 2 - P.DK2_T / 2 - 1e-6 + 0.0  # yaklaşık: dış yüz üçgenleri (köşede de)
        # dış yüz: merkezden max-norm mesafesi b/2 civarı
        mn = np.maximum(np.abs(c[:, 0] - b / 2), np.abs(c[:, 1] - b / 2))
        dis = mn > b / 2 - 0.6
        for k, z in enumerate(delik_z()):
            sec = dis & (np.abs(c[:, 2] - z) < BANT / 2)
            C[sec] = hex2rgb(P.RAL_HEX[k])
        a.yuz_renk = C
    return a


if __name__ == "__main__":
    # BOM: dikme kademe 2 □55x1.96 950 mm 2 adet 6.25 kg
    olc(ag(), NO, bom_kg=6.25 / 2 * 997 / 950)  # BOM 950 mm, boy oranıyla
