"""SD-DB-00 B dikmesi kaynaklı grubu (V2, ünite 1, köşe x = 0, y = 800). Yedek yol: numpy katı ağ, STEP YOK.
Bileşimi (arayuzler a1.2 §2): SD-DK-01 dış boru ×1, SD-AY-01 taban plakası ×1, SD-BK-02 çatal kulak ×4, SD-PM-02 yay gövdesi ×1.
L kılıf YOK (B, katlanırken y boyunca A'ya kayar). Dış boru / taban plakası / kulak / yay gövdesi A ile ORTAK parça.
Yerleşim = SD-DA-00'ın y = 400 düzlemine göre aynası (A ↔ B simetrik):
  dış boru x ∈ [0, 60], y ∈ [740, 800], z ∈ [3, 953]; taban plakası x ∈ [0, 100], y ∈ [720, 800], z ∈ [0, 3]
  X alt kulağı (çift plaka) −y yüzünde (y = 740, A'ya bakar), z = 100; bacak alt kulağı +x yüzünde, z = 150
  kademe yuvası Ø14,5 z = 908, y = 770; yay gövdesi +x yüzünde (x 60–150), pim ucu x = 0'da gömme.
X_KULAK_YUZU = "-y" (a1.2, bağlayıcı) | "+x" (G-4 geçici karar (c), Kerem onayıyla — bu dosyada "+x" henüz yok).
Çalıştır: python3 cad/parcalar/SD-DB-00.py -> cad/cikti/V2/stl/SD-DB-00.stl + SD-DB-00_olcum.json"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc, yukle, KAYNAKLI, GALV

NO = "SD-DB-00"
X_KULAK_YUZU = "-y"
DK1 = yukle("SD-DK-01"); AY1 = yukle("SD-AY-01"); BK2 = yukle("SD-BK-02"); PM1 = yukle("SD-PM-01")
YB = P.PALET_W                       # B köşesi y (açık konum); katlıda montaj bu değeri değiştirir
Y_EKSEN = P.DK1_B / 2                # köşeden eksen mesafesi 30


def _ayna(a, yB):
    """y -> yB − y (yerel A-benzeri koordinattan B konumuna); üçgen yönü korunur."""
    b = a.kopya(); b.V = b.V.copy(); b.V[:, 1] = yB - b.V[:, 1]; b.T = b.T[:, ::-1].copy()
    return b


def gruplar(yB=YB):
    """Döner {anahtar: Ag} montaj koordinatında. Yerel üretim A gibi (köşe y = 0), sonra y aynası."""
    p = {}
    b = P.DK1_B
    p["SD-DK-01"] = DK1.ag().tasi((0, 0, P.DK1_Z0))
    p["SD-AY-01"] = AY1.ag()
    k = BK2.ag()
    Rxk = np.array([[0, 0, 1.0], [1, 0, 0], [0, 1, 0]])      # X kulağı: plaka y–z düzleminde, kalınlık x
    Rbk = np.array([[1.0, 0, 0], [0, 0, 1], [0, 1, 0]])      # bacak kulağı: plaka x–z düzleminde, kalınlık y
    zx = P.Z_KULAK_X - P.BK2_H / 2; zb = P.Z_KULAK_BACAK - P.BK2_H / 2
    if X_KULAK_YUZU != "-y":
        raise NotImplementedError("G-4 (c) +x X kulağı: Kerem KARARI ve kulak parçası bekleniyor")
    p["SD-BK-02 X-1"] = k.dondur(Rxk).tasi((0, b, zx))                 # yerel +y yüzü -> aynada −y (A'ya)
    p["SD-BK-02 X-2"] = k.dondur(Rxk).tasi((b - P.BK2_T, b, zx))
    p["SD-BK-02 B-1"] = k.dondur(Rbk).tasi((b, 0, zb))
    p["SD-BK-02 B-2"] = k.dondur(Rbk).tasi((b, b - P.BK2_T, zb))
    for i, g in enumerate(PM1.ag_govde()):
        p["SD-PM-02" + ("" if i == 0 else " kapak")] = g.tasi((0, Y_EKSEN, P.DK1_Z0 + P.DK1_DELIK_Z))
    return {kk: _ayna(v, yB) for kk, v in p.items()}


def ag(yB=YB):
    return AG.birlestir(list(gruplar(yB).values()), NO)   # ayrı kabuklar (her biri su geçirmez)


def kutleler(yB=YB):
    g = gruplar(yB)
    return {kk: AG.hacim(v) * P.RHO for kk, v in g.items()}


if __name__ == "__main__":
    import json
    g = gruplar()
    for kk, v in g.items():
        c = AG.kontrol(v)
        assert c["manifold"], kk
        assert AG.hacim(v) > 0, kk
    # BOM karşılaştırması (analiz/sonuclar/bom_V2.csv): dikme dış boru 3,455 + taban plakası 0,19
    # + kulaklar (BOM'da ünite toplamı 0,50 kg "braket/kulak", ayrıntısız; 4 kulak payı TAHMİN 0,20)
    # + yay gövdesi (BOM'da yok). BOM B dikmesi = 3,455 + 0,19 + 0,20 = 3,845 kg (TAHMİN payı içerir)
    r = olc(ag(), NO, bom_kg=3.845)
    m = kutleler()
    r["kalemler_kg"] = {kk: round(v, 4) for kk, v in m.items()}
    r["toplam_kalem_kg"] = round(sum(m.values()), 4)
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cikti", "V2", "stl",
                           NO + "_olcum.json"), "w") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print(json.dumps(r["kalemler_kg"], ensure_ascii=False))
