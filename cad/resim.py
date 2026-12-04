"""Teknik resim kütüphanesi (yedek yol: FreeCAD TechDraw yok) — matplotlib ile A3 vektör PDF.
ISO 5457 çerçeve (dosyalama payı 20, diğer kenar 10, ortalama işaretleri, bölge ızgarası),
ISO 7200 antet, ISO 128 çizgi tipleri, ISO 129-1 ölçülendirme (ok uçlu ölçü çizgisi, yardımcı çizgi,
yazı ölçü çizgisinin üstünde), ISO 5456-2 birinci açı sembolü, kesit taraması 45°.
Kağıt koordinatı mm, orijin sol alt köşe (420 × 297).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Arc, Rectangle, FancyArrowPatch
from matplotlib.backends.backend_pdf import PdfPages

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["hatch.linewidth"] = 0.35
MM = 72 / 25.4  # pt / mm
W, H = 420.0, 297.0
LW = {"kalin": 0.5, "ince": 0.25, "gizli": 0.35, "eksen": 0.25, "kesit": 0.7, "cerceve": 0.7}
YAZI = 3.5  # mm, ölçü yazısı yüksekliği


def pt(mm):
    return mm * MM


class Sayfa:
    def __init__(self):
        self.fig = plt.figure(figsize=(W / 25.4, H / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, W); self.ax.set_ylim(0, H); self.ax.set_aspect("equal"); self.ax.axis("off")

    # ---------------------------------------------------------------- temel çizim
    def cizgi(self, P, tip="kalin", renk="black", kapali=False, z=3):
        P = np.asarray(P, float)
        if kapali:
            P = np.vstack([P, P[:1]])
        ls = {"gizli": (0, (3.0 * MM / 1.0 / MM * 1.0, 1.2)), "eksen": (0, (8, 1.5, 1, 1.5))}.get(tip, "-")
        if tip == "gizli":
            ls = (0, (4, 2))
        if tip == "eksen":
            ls = (0, (14, 3, 2, 3))
        self.ax.plot(P[:, 0], P[:, 1], color=renk, lw=pt(LW.get(tip, 0.25)), ls=ls, solid_capstyle="butt",
                     solid_joinstyle="miter", zorder=z)

    def daire(self, c, r, tip="kalin", z=3):
        th = np.linspace(0, 2 * np.pi, 97)
        self.cizgi(np.column_stack([c[0] + r * np.cos(th), c[1] + r * np.sin(th)]), tip, z=z)

    def yay(self, c, r, a0, a1, tip="kalin"):
        th = np.deg2rad(np.linspace(a0, a1, 25))
        self.cizgi(np.column_stack([c[0] + r * np.cos(th), c[1] + r * np.sin(th)]), tip)

    def tara(self, P, aci=45, z=2):
        hatch = "////" if aci == 45 else "\\\\\\\\"
        self.ax.add_patch(Polygon(np.asarray(P, float), closed=True, fill=False, hatch=hatch, lw=0,
                                  edgecolor="black", zorder=z))

    def dolu(self, P, renk="#dddddd", z=1):
        self.ax.add_patch(Polygon(np.asarray(P, float), closed=True, fc=renk, ec="none", zorder=z))

    def yazi(self, p, s, h=YAZI, ha="left", va="baseline", rot=0, kalin=False, renk="black", z=6):
        self.ax.text(p[0], p[1], s, fontsize=pt(h) / 0.72, ha=ha, va=va, rotation=rot, color=renk,
                     weight="bold" if kalin else "normal", zorder=z, rotation_mode="anchor")

    def ok(self, uc, yon, boy=3.0, z=5):
        """dolu ok ucu, uç noktası 'uc', yön 'yon' (oka doğru), ISO: 15° açılı, 3 mm."""
        yon = np.asarray(yon, float); yon /= np.linalg.norm(yon)
        n = np.array([-yon[1], yon[0]])
        b = np.asarray(uc) - yon * boy
        w = boy * np.tan(np.deg2rad(10))
        self.ax.add_patch(Polygon([uc, b + n * w, b - n * w], closed=True, fc="black", ec="black",
                                  lw=0.2, zorder=z))

    # ---------------------------------------------------------------- ölçülendirme (ISO 129-1)
    def olcu(self, p1, p2, ofset, metin, yon=None, tasma=2.0, bosluk=1.0, h=YAZI, metin_kay=0.0):
        """p1, p2: ölçülen noktalar (kağıt mm). ofset: ölçü çizgisinin p1-p2 doğrusuna dik uzaklığı (+ sol).
        yon: 'yatay' | 'dusey' | None (hizalı)."""
        p1 = np.asarray(p1, float); p2 = np.asarray(p2, float)
        if yon == "yatay":
            d = np.array([1.0, 0]); n = np.array([0, 1.0])
        elif yon == "dusey":
            d = np.array([0, 1.0]); n = np.array([-1.0, 0])
        else:
            d = (p2 - p1) / np.linalg.norm(p2 - p1); n = np.array([-d[1], d[0]])
        # ölçü çizgisi
        base = p1 + n * ofset if yon is None else None
        if yon == "yatay":
            y = max(p1[1], p2[1]) + ofset if ofset > 0 else min(p1[1], p2[1]) + ofset
            a = np.array([p1[0], y]); b = np.array([p2[0], y])
        elif yon == "dusey":
            x = min(p1[0], p2[0]) - ofset if ofset > 0 else max(p1[0], p2[0]) - ofset
            a = np.array([x, p1[1]]); b = np.array([x, p2[1]])
        else:
            a = p1 + n * ofset; b = p2 + n * ofset
        # yardımcı çizgiler
        for p, q in ((p1, a), (p2, b)):
            v = q - p; L = np.linalg.norm(v)
            if L > 1e-6:
                u = v / L
                self.cizgi([p + u * bosluk, q + u * tasma], "ince")
        L = np.linalg.norm(b - a); u = (b - a) / L if L > 0 else d
        if L >= 9:
            self.cizgi([a, b], "ince"); self.ok(a, -u); self.ok(b, u)
        else:  # dar: oklar dışarıdan
            self.cizgi([a - u * 8, b + u * 8], "ince"); self.ok(a, u); self.ok(b, -u)
        m = (a + b) / 2 + u * metin_kay
        ang = np.degrees(np.arctan2(u[1], u[0]))
        if ang > 90.1 or ang < -89.9:
            ang += 180; nn = -np.array([-u[1], u[0]])
        else:
            nn = np.array([-u[1], u[0]])
        nn = np.array([-np.sin(np.deg2rad(ang)), np.cos(np.deg2rad(ang))])
        q = m + nn * 0.8
        self.yazi(q, metin, h, ha="center", va="bottom", rot=ang)

    def cap(self, c, r, metin, aci=45, uzun=12, h=YAZI):
        """çap/yarıçap ölçüsü: kılavuz çizgi, ok çember üstünde."""
        a = np.deg2rad(aci); u = np.array([np.cos(a), np.sin(a)])
        p = np.asarray(c) + u * r
        q = p + u * uzun
        self.cizgi([p, q], "ince"); self.ok(p, -u)
        yatay = 1 if u[0] >= 0 else -1
        L = len(metin) * h * 0.62
        self.cizgi([q, q + np.array([yatay * L, 0])], "ince")
        self.yazi(q + np.array([yatay * L / 2, 0.8]), metin, h, ha="center", va="bottom")

    def kilavuz(self, p, q, metin, h=YAZI, nokta=False):
        p = np.asarray(p, float); q = np.asarray(q, float)
        self.cizgi([p, q], "ince")
        if nokta:
            self.ax.add_patch(Circle(p, 0.7, fc="black", zorder=5))
        else:
            self.ok(p, (p - q))
        yatay = 1 if q[0] >= p[0] else -1
        L = max(len(s) for s in metin.split("\n")) * h * 0.6
        self.cizgi([q, q + np.array([yatay * L, 0])], "ince")
        self.yazi(q + np.array([yatay * L / 2 if yatay > 0 else -L / 2, 0.8]), metin, h, ha="center", va="bottom")

    def balon(self, p, q, no, r=5.0):
        p = np.asarray(p, float); q = np.asarray(q, float)
        v = p - q; v /= np.linalg.norm(v)
        self.cizgi([p, q + v * r], "ince")
        self.ax.add_patch(Circle(p, 0.8, fc="black", zorder=5))
        self.ax.add_patch(Circle(q, r, fc="white", ec="black", lw=pt(0.35), zorder=6))
        self.yazi(q, str(no), 4.5, ha="center", va="center", z=7)

    def kesit_izi(self, p1, p2, harf, yon):
        """kesit düzlemi izi: uçlarda kalın, oklar bakış yönünde, harf."""
        p1 = np.asarray(p1, float); p2 = np.asarray(p2, float); yon = np.asarray(yon, float)
        self.cizgi([p1, p2], "eksen")
        u = (p2 - p1) / np.linalg.norm(p2 - p1)
        for p, s in ((p1, 1), (p2, -1)):
            self.cizgi([p, p + u * s * 6], "kesit")
            self.cizgi([p + u * s * 3, p + u * s * 3 + yon * 8], "ince")
            self.ok(p + u * s * 3 + yon * 8, yon, 3.5)
            self.yazi(p + u * s * 3 + yon * 11 - u * s * 0, harf, 5, ha="center", va="center", kalin=True)

    def gorunus_adi(self, p, s, h=4.5):
        self.yazi(p, s, h, ha="center", va="bottom", kalin=True)

    def eksen(self, p1, p2):
        self.cizgi([p1, p2], "eksen", z=2)

    def tablo(self, x0, y0, kolonlar, satirlar, h=2.6, sh=5.5, baslik=None):
        """kolonlar: [(ad, genişlik)]; satirlar: listeler. y0 üst kenar."""
        Wt = sum(w for _, w in kolonlar)
        y = y0
        if baslik:
            self.cizgi([(x0, y), (x0 + Wt, y), (x0 + Wt, y - sh), (x0, y - sh)], "kalin", kapali=True)
            self.yazi((x0 + 1.5, y - sh + 1.6), baslik, h + 0.2, kalin=True); y -= sh
        for r_i, row in enumerate([[k for k, _ in kolonlar]] + list(satirlar)):
            x = x0
            for (k, w), val in zip(kolonlar, row):
                self.cizgi([(x, y), (x + w, y), (x + w, y - sh), (x, y - sh)], "ince", kapali=True)
                self.yazi((x + 1.2, y - sh + 1.6), str(val), h, kalin=(r_i == 0))
                x += w
            y -= sh
        self.cizgi([(x0, y0), (x0 + Wt, y0), (x0 + Wt, y), (x0, y)], "kalin", kapali=True)
        return y

    # ---------------------------------------------------------------- ISO 5457 çerçeve + ISO 7200 antet
    def cerceve(self):
        x0, y0, x1, y1 = 20.0, 10.0, W - 10.0, H - 10.0
        self.cizgi([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "cerceve", kapali=True)
        self.cizgi([(0.5, 0.5), (W - 0.5, 0.5), (W - 0.5, H - 0.5), (0.5, H - 0.5)], "ince", kapali=True)  # kırpma
        # ortalama işaretleri
        for (a, b) in (((W / 2 + 5, y0), (W / 2 + 5, y0 - 5)), ((W / 2 + 5, y1), (W / 2 + 5, y1 + 5)),
                       ((x0, H / 2), (x0 - 5, H / 2)), ((x1, H / 2), (x1 + 5, H / 2))):
            self.cizgi([a, b], "cerceve")
        # bölge ızgarası: A3 yatay 8 sütun (1–8), 6 satır (A–F), çerçeve ile kırpma arası
        nx, ny = 8, 6
        xs = np.linspace(x0, x1, nx + 1); ys = np.linspace(y0, y1, ny + 1)
        for i in range(nx):
            for yy, yo in ((y0, y0 - 5), (y1, y1 + 5)):
                if i > 0:
                    self.cizgi([(xs[i], yy), (xs[i], yo)], "ince")
                self.yazi(((xs[i] + xs[i + 1]) / 2, (yy + yo) / 2), str(i + 1), 2.5, ha="center", va="center")
        for j in range(ny):
            for xx, xo in ((x0, x0 - 5), (x1, x1 + 5)):
                if j > 0:
                    self.cizgi([(xx, ys[j]), (xo, ys[j])], "ince")
                self.yazi(((xx + xo) / 2, (ys[j] + ys[j + 1]) / 2), "ABCDEF"[ny - 1 - j], 2.5, ha="center",
                          va="center")

    def izdusum_sembolu(self, x, y, s=1.0):
        """ISO 5456-2 birinci açı: kesik koni yan görünüşü solda (dar uç solda), daireler sağda."""
        h1, h2, L = 5 * s, 10 * s, 10 * s
        self.cizgi([(x, y - h1 / 2), (x + L, y - h2 / 2), (x + L, y + h2 / 2), (x, y + h1 / 2)], "kalin", kapali=True)
        self.eksen((x - 2, y), (x + L + 2, y))
        cx = x + L + 6 * s + h2 / 2
        self.daire((cx, y), h2 / 2); self.daire((cx, y), h1 / 2)
        self.eksen((cx - h2 / 2 - 2, y), (cx + h2 / 2 + 2, y)); self.eksen((cx, y - h2 / 2 - 2), (cx, y + h2 / 2 + 2))

    def antet(self, a):
        """ISO 7200 düzeni (180 mm geniş, sağ alt). a: dict alanlar."""
        x1, y0 = W - 10.0, 10.0
        x0 = x1 - 180.0
        sat = [9.0, 9.0, 9.0, 9.0, 9.0, 9.0]  # 54 mm
        Ht = sum(sat)
        self.ax.add_patch(Rectangle((x0, y0), 180, Ht, fc="white", ec="none", zorder=0))
        self.cizgi([(x0, y0), (x1, y0), (x1, y0 + Ht), (x0, y0 + Ht)], "cerceve", kapali=True, z=5)

        def kutu(xa, ya, w, h, etiket, deger, hv=3.2, kalin=False):
            self.cizgi([(xa, ya), (xa + w, ya), (xa + w, ya + h), (xa, ya + h)], "ince", kapali=True, z=5)
            self.yazi((xa + 1.0, ya + h - 2.6), etiket, 1.8, renk="#444444", z=6)
            hv = min(hv, (w - 2.4) / max(len(str(deger)) * (0.72 if kalin else 0.66), 1))   # kutuya sığdır
            self.yazi((xa + 1.2, ya + 1.5), deger, hv, kalin=kalin, z=6)
        y = y0
        # alt satır: kimlik no | rev | tarih | dil | sayfa
        kutu(x0, y, 70, 9, "Kimlik no (parça no)", a["no"], 4.2, True)
        kutu(x0 + 70, y, 20, 9, "Revizyon", a.get("rev", "A"), 3.6, True)
        kutu(x0 + 90, y, 35, 9, "Yayın tarihi", a.get("tarih", "2026-11-30"))
        kutu(x0 + 125, y, 15, 9, "Dil", "tr")
        kutu(x0 + 140, y, 40, 9, "Sayfa", a.get("sayfa", "1/1"))
        y += 9
        kutu(x0, y, 125, 18, "Başlık", "", 4.2)
        self.yazi((x0 + 1.5, y + 8.5), a["ad"], 5.0, kalin=True, z=6)
        self.yazi((x0 + 1.5, y + 2.0), a.get("ek", ""), 2.8, z=6)
        kutu(x0 + 125, y, 55, 9, "Doküman durumu", a.get("durum", "denetim bekliyor"), 3.0, True)
        kutu(x0 + 125, y + 9, 55, 9, "Doküman tipi", a.get("tip", "Parça resmi"), 3.0)
        y += 18
        kutu(x0, y, 62, 9, "Malzeme", a["malzeme"], 2.6)
        kutu(x0 + 62, y, 63, 9, "Yüzey işlemi", a["yuzey"], 2.6)
        kutu(x0 + 125, y, 27, 9, "Kütle (modelden)", a["kutle"], 3.0)
        kutu(x0 + 152, y, 28, 9, "Ölçek", a["olcek"], 3.2)
        y += 9
        kutu(x0, y, 45, 9, "Hazırlayan (çizen)", a.get("cizen", "E. Kaya"))
        kutu(x0 + 45, y, 45, 9, "Kontrol eden", a.get("kontrol", ""))
        kutu(x0 + 90, y, 35, 9, "Onaylayan", a.get("onay", "— (Sami)"), 2.8)
        kutu(x0 + 125, y, 55, 9, "Genel tolerans", "ISO 2768-mK", 3.0)
        y += 9
        kutu(x0, y, 45, 9, "Sorumlu birim", "Ar-Ge / mekanik tasarım", 2.4)
        kutu(x0 + 45, y, 45, 9, "Teknik referans", a.get("ref", "V2 · şartname v1.3"), 2.4)
        kutu(x0 + 90, y, 35, 9, "Firma", "SmartDeck", 3.0, True)
        kutu(x0 + 125, y, 55, 9, "İzdüşüm (ISO 5456-2) · ölçüler mm", "", 2.6)
        self.izdusum_sembolu(x0 + 128, y + 3.0, 0.5)
        self.yazi((x0 + 150, y + 1.4), "birinci açı", 2.4, z=6)
        return x0, y0 + Ht

    def kaydet(self, pdf, png=None, dpi=110):
        if png:
            self.fig.savefig(png, dpi=dpi, facecolor="white")
        pdf.savefig(self.fig)
        plt.close(self.fig)


def donustur(orijin, olcek, ayna_x=False):
    """model (u, v) mm -> kağıt mm."""
    o = np.asarray(orijin, float)

    def f(u, v=None):
        if v is None:
            P = np.asarray(u, float)
            Q = P.copy(); Q[..., 0] = (-P[..., 0] if ayna_x else P[..., 0]); return o + Q * olcek
        return o + np.array([(-u if ayna_x else u), v]) * olcek
    return f


def kare_kesit(b, ro, t, n=10):
    """Köşe radyüslü kare boru kesiti dış ve iç sınırı (merkez orijin), CCW nokta listeleri."""
    def loop(h, r):
        pts = []
        for cx, cy, a0 in ((h - r, h - r, 0), (-h + r, h - r, 90), (-h + r, -h + r, 180), (h - r, -h + r, 270)):
            for a in np.deg2rad(np.linspace(a0, a0 + 90, n)):
                pts.append((cx + r * np.cos(a), cy + r * np.sin(a)))
        return np.array(pts)
    return loop(b / 2, ro), loop(b / 2 - t, max(ro - t, 0.0))
