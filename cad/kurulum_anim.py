"""Kurulum animasyonu verisi → 3D görüntüleyicinin "Kurulum" modu (Selin altyapı 2026-12-07; sahibi: Emre, cad/).
Çıktı: cad/cikti/web3d/kurulum.json
  {"model": "H1750",                      # hangi poz dosyasının parçaları kullanılır (GLB orada) — ya da
   "glb": "<base64>",                      # isteğe bağlı: kendi parça seti (yerel koordinatlı katı modeller)
   "kareler": [{"t": s, "adim": "metin", "D": {parça_adı: 16 sayı}, "gizli": [parça_adı, ...]}, ...]}
  D = o karede parçanın, GLB'deki konumuna göre 4×4 rijit dönüşümü (Z-yukarı model koordinatı, mm, satır öncelikli).
  Listede olmayan parça = birim dönüşüm (GLB'deki yerinde). Görüntüleyici kareler arasında konum + dönüşü (slerp)
  yumuşak geçirir. Parça adı = web3d.py düğüm adı ("grup / parça no").
BU SÜRÜM (gösterim): yalnız R17 — üst palet 2 aşamada iner (başlıkların 50 mm üstünde durur). Kinematik (katlı → açık:
pençe, B kayması + X makas, teleskop, kol/bacak, pimler) Emre'nin 12-08 görevi: her parçayı gerçek mafsal ekseniyle
D'ye çevir, hareket boyunca çakışma kontrolü yap (cad/cikti/web3d/cakisma_kurulum.json).
Çalıştır: python3 cad/kurulum_anim.py"""
import json, os, sys
import numpy as np

CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import montaj as M

OUT = os.path.join(CAD, "cikti", "web3d", "kurulum.json")


def oteleme(dz):
    D = np.eye(4); D[2, 3] = dz
    return [round(float(v), 4) for v in D.ravel()]


def main():
    # web3d.py H1750 sahnesinde üst palet = ikinci M.palet() çağrısı → düğüm adları "EUR palet / <ad> #<i>", i ≥ alt palet sayısı
    n_alt = len(M.palet())
    ust = [f"EUR palet / {a.ad} #{n_alt + i}" for i, a in enumerate(M.palet())]
    kare = lambda t, adim, dz: {"t": t, "adim": adim, "D": {k: oteleme(dz) for k in ust}}
    kareler = [
        kare(0.0, "R17 · Forklift üst paleti getirir (başlıkların 600 mm üstünde)", 600.0),
        kare(2.0, "R17 · 1. aşama: başlıkların 50 mm üstünde durur, hizayı kontrol eder", 50.0),
        kare(3.5, "R17 · Hiza tamam (kimse 1 m içinde değil)", 50.0),
        kare(5.0, "R17 · 2. aşama: üst palet köşe başlıklarına oturur", 0.0),
        kare(6.5, "Kurulum tamam · H1750 (şu an KULLANILMAZ, K-43)", 0.0),
    ]
    json.dump({"model": "H1750", "surum": "gösterim — yalnız R17 (üst palet inişi); katlı → açık kinematiği 12-08 Emre",
               "kareler": kareler}, open(OUT, "w"), ensure_ascii=False)
    print("yazıldı", OUT, len(kareler), "kare,", len(ust), "parça hareketli")


if __name__ == "__main__":
    main()
