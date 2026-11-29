"""Çerçeve çözücü doğrulaması: bilinen el hesabı çözümleriyle karşılaştırma.
Çalıştır: python3 analiz/dogrulama.py   -> analiz/sonuclar/dogrulama.csv
Tüm testler %1'den iyi uyuşmalıdır; aksi halde çıkış kodu 1.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from cerceve import Model, kare_boru

E = 210000.0
s = kare_boru(40, 2.0)
I, A = s["Iy"], s["A"]
sonuc = []


def kaydet(ad, hesap, el):
    hata = abs(hesap - el) / abs(el) * 100
    sonuc.append((ad, hesap, el, hata))


# 1) Konsol kiriş, uçta P: δ = PL³/3EI, kökte M = PL
L, P = 1000.0, 1000.0
m = Model()
a = m.dugum_ekle([0, 0, 0]); b = m.dugum_ekle([L, 0, 0])
m.cubuk(a, b, s, n=4)
m.sabitle(a, range(6))
r = m.coz({b: [0, 0, -P]})
kaydet("Konsol uç sehimi (mm)", -m.oteleme(r["u"], b)[2], P * L ** 3 / (3 * E * I))
kaydet("Konsol kök momenti (Nmm)", abs(r["R"][m.dof[a][4]]), P * L)

# 2) Basit mesnetli kiriş (iki uç mafsal), ortada P: δ = PL³/48EI
m = Model()
a = m.dugum_ekle([0, 0, 0]); b = m.dugum_ekle([L, 0, 0])
nd = m.cubuk(a, b, s, n=4, mafsal_i=True, mafsal_j=True)
m.sabitle(a, (0, 1, 2, 3)); m.sabitle(b, (1, 2, 3))
mid = nd[2]
r = m.coz({mid: [0, 0, -P]})
kaydet("Basit kiriş orta sehim (mm)", -m.oteleme(r["u"], mid)[2], P * L ** 3 / (48 * E * I))

# 3) Euler burkulması, iki ucu mafsallı kolon: Pcr = π²EI/L²
L = 1750.0
m = Model()
a = m.dugum_ekle([0, 0, 0]); b = m.dugum_ekle([0, 0, L])
m.cubuk(a, b, s, n=8, mafsal_i=True, mafsal_j=True)
m.sabitle(a, (0, 1, 2)); m.sabitle(b, (0, 1))
# alt ana düğümün dönmeleri sabit; mafsal düğümü dönmede serbest kalır
m.sabitle(a, (3, 4, 5))
r = m.coz({b: [0, 0, -1.0]})
lam, _ = m.burkulma(r["N"])
kaydet("Euler mafsallı kolon Pcr (N)", lam[0], np.pi ** 2 * E * I / L ** 2)

# 4) Konsol kolon (alt ankastre, üst serbest): Pcr = π²EI/(4L²)
m = Model()
a = m.dugum_ekle([0, 0, 0]); b = m.dugum_ekle([0, 0, L])
m.cubuk(a, b, s, n=8)
m.sabitle(a, range(6))
r = m.coz({b: [0, 0, -1.0]})
lam, _ = m.burkulma(r["N"])
kaydet("Konsol kolon Pcr (N)", lam[0], np.pi ** 2 * E * I / (4 * L ** 2))

# 5) İki çubuklu kafes (45°), tepede düşey P: her çubukta N = P/(2 sin45)
m = Model()
a = m.dugum_ekle([0, 0, 0]); c = m.dugum_ekle([2000, 0, 0]); t = m.dugum_ekle([1000, 0, 1000])
m.cubuk(a, t, s, n=1, mafsal_i=True, mafsal_j=True)
m.cubuk(c, t, s, n=1, mafsal_i=True, mafsal_j=True)
m.sabitle(a, range(6)); m.sabitle(c, range(6)); m.sabitle(t, (1, 3, 4, 5))
r = m.coz({t: [0, 0, -P]})
kaydet("Kafes çubuk kuvveti (N)", abs(r["N"][0]), P / (2 * np.sin(np.pi / 4)))

# 6) Gergi (yalnız çekme) X: kare panel, üstte yatay P. Basınçtaki gergi devreden
#    çıkar, çekme gergisi N = P/cos45 taşır (dikmeler mafsallı, üst kiriş rijit eksenel)
from cerceve import gergi
g = gergi("test", 50.0, 1.0, 1e5, 0.4)
m = Model()
a = m.dugum_ekle([0, 0, 0]); b = m.dugum_ekle([1000, 0, 0])
c_ = m.dugum_ekle([0, 0, 1000]); d = m.dugum_ekle([1000, 0, 1000])
m.cubuk(a, c_, s, n=1, mafsal_i=True, mafsal_j=True)
m.cubuk(b, d, s, n=1, mafsal_i=True, mafsal_j=True)
m.cubuk(c_, d, s, n=1, mafsal_i=True, mafsal_j=True)
for (i, j) in ((a, d), (b, c_)):
    m.eleman_ekle(m.mafsal(i), m.mafsal(j), g, cekme=True)
for k in (a, b):
    m.sabitle(k, range(6))
for k in (c_, d):
    m.sabitle(k, (1, 3, 4, 5))
r = m.coz({c_: [P, 0, 0]})
kaydet("Gergi X çekme kuvveti (N)", max(r["N"][3:]), P * np.sqrt(2))
kaydet("Gergi X basınç elemanı (N, 0 beklenir +1)", abs(min(r["N"][3:])) + 1, 1.0)

os.makedirs(os.path.join(os.path.dirname(__file__), "sonuclar"), exist_ok=True)
yol = os.path.join(os.path.dirname(__file__), "sonuclar", "dogrulama.csv")
with open(yol, "w") as f:
    f.write("test;cozucu;el_hesabi;hata_yuzde\n")
    for ad, h, e, er in sonuc:
        f.write(f"{ad};{h:.4g};{e:.4g};{er:.3f}\n")
        print(f"{ad:32s} çözücü={h:12.5g}  el={e:12.5g}  hata=%{er:.3f}")
ok = all(er < 1.0 for *_, er in sonuc)
print("DOĞRULAMA", "GEÇTİ" if ok else "KALDI")
sys.exit(0 if ok else 1)
