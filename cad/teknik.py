"""Teknik resim çekirdeği (yedek yol, FreeCAD TechDraw yok): katı ağdan VEKTÖR ortografik görünüş.

- gorunus(): ağların özellik kenarları (dihedral > 20°) + siluet kenarları; görünürlük z-tamponla
  (kenar boyunca örnekleme) → görünür (sürekli kalın) ve gizli (kesik ince) çizgi parçaları, model mm (u, v).
- kesit(): düzlemle dilimleme → kapalı kesit halkaları (iç/dış yönlendirilmiş), taramalı çizilir;
  düzlemin önündeki (kaldırılan) üçgenler görünüşten çıkarılır.
- ciz(): Sayfa üzerine dönüşüm f (model u,v → kağıt mm) ile çizer.
Birinci açı izdüşümü (ISO 5456-2) yerleşimi çağıranındır: 'on' (−y'den bakış), 'sol' (−x'ten, önün SAĞINA konur),
'ust' (+z'den, önün ALTINA konur), 'sag' (+x'ten, önün SOLUNA), 'arka'.
"""
import numpy as np
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import ag as AG
import resim as R

TEMEL = {  # (sağ, yukarı, bakana doğru)
    "on": ((1, 0, 0), (0, 0, 1), (0, -1, 0)),
    "arka": ((-1, 0, 0), (0, 0, 1), (0, 1, 0)),
    "sol": ((0, -1, 0), (0, 0, 1), (-1, 0, 0)),
    "sag": ((0, 1, 0), (0, 0, 1), (1, 0, 0)),
    "ust": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "alt": ((1, 0, 0), (0, -1, 0), (0, 0, -1)),
}


def _temel(yon):
    if isinstance(yon, str):
        return [np.asarray(v, float) for v in TEMEL[yon]]
    return [np.asarray(v, float) for v in yon]


def _kenarlar(a):
    """benzersiz kenarlar (i, j), komşu yüz normalleri n1, n2 (sınır kenarında n2 = n1)."""
    T = a.T; n = a.normaller()
    e = np.vstack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]])
    f = np.tile(np.arange(len(T)), 3)
    es = np.sort(e, 1)
    key = es[:, 0].astype(np.int64) * (len(a.V) + 1) + es[:, 1]
    o = np.argsort(key, kind="stable"); key, es, f = key[o], es[o], f[o]
    u, ilk, say = np.unique(key, return_index=True, return_counts=True)
    E = es[ilk]; n1 = n[f[ilk]]
    n2 = n1.copy()
    iki = say >= 2
    n2[iki] = n[f[ilk[iki] + 1]]
    return E, n1, n2


def _rasterle(P3, r, u, d, lo, px, W, Hh):
    X = ((P3 @ r - lo[0]) * px); Y = ((P3 @ u - lo[1]) * px); D = P3 @ d
    zb = np.full((Hh, W), -np.inf)
    for i in range(len(X)):
        x, y, z = X[i], Y[i], D[i]
        x0, x1 = max(int(np.ceil(x.min())), 0), min(int(np.floor(x.max())), W - 1)
        y0, y1 = max(int(np.ceil(y.min())), 0), min(int(np.floor(y.max())), Hh - 1)
        if x1 < x0 or y1 < y0:
            continue
        den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(den) < 1e-12:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        l0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
        l1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
        l2 = 1 - l0 - l1
        m = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6)
        if not m.any():
            continue
        zz = (l0 * z[0] + l1 * z[1] + l2 * z[2])[m]
        gxm, gym = gx[m], gy[m]
        np.maximum.at(zb, (gym, gxm), zz)
    return zb


def gorunus(aglar, yon, px=5.0, kesit=None, aci=20.0, eps=0.35):
    """aglar: Ag listesi. px: piksel / model mm. kesit: (p0, nk) — nk bakana doğru olan (kaldırılan) taraf.
    Döner {'gor': [(u0,v0,u1,v1)], 'giz': [...], 'lo': (umin, vmin), 'hi': (umax, vmax)}."""
    r, u, d = _temel(yon)
    aglar = [AG.kaynak_vertex(a, 1e-5) for a in aglar]
    Ps = []
    for a in aglar:
        P3 = a.V[a.T]
        if kesit is not None:
            p0, nk = np.asarray(kesit[0], float), np.asarray(kesit[1], float)
            c = P3.mean(1)
            P3 = P3[(c - p0) @ nk < 0]
        Ps.append(P3)
    PA = np.vstack(Ps)
    V = PA.reshape(-1, 3)
    lo = np.array([(V @ r).min(), (V @ u).min()]) - 2; hi = np.array([(V @ r).max(), (V @ u).max()]) + 2
    W = int((hi[0] - lo[0]) * px) + 2; Hh = int((hi[1] - lo[1]) * px) + 2
    zb = _rasterle(PA, r, u, d, lo, px, W, Hh)
    # 3×3 komşulukta sonlu en küçük derinlik
    big = np.where(np.isfinite(zb), zb, np.inf)
    pad = np.pad(big, 1, constant_values=np.inf)
    zmin = np.min(np.stack([pad[1 + dy:1 + dy + Hh, 1 + dx:1 + dx + W] for dy in (-1, 0, 1) for dx in (-1, 0, 1)]), 0)
    cos_e = np.cos(np.deg2rad(aci))
    gor, giz = [], []
    for a in aglar:
        E, n1, n2 = _kenarlar(a)
        oz = (np.einsum("ij,ij->i", n1, n2) < cos_e) | (((n1 @ d) > 1e-6) != ((n2 @ d) > 1e-6))
        # düz görünen yüz (bakışa dik) kenarları: iki yüz de bakışa paralel ve aynı düzlemde değil -> oz zaten
        E = E[oz]
        A3, B3 = a.V[E[:, 0]], a.V[E[:, 1]]
        if kesit is not None:
            p0, nk = np.asarray(kesit[0], float), np.asarray(kesit[1], float)
            m = (((A3 + B3) / 2 - p0) @ nk) < 0
            A3, B3 = A3[m], B3[m]
        for p, q in zip(A3, B3):
            pu, qu = np.array([p @ r, p @ u]), np.array([q @ r, q @ u])
            Lp = np.linalg.norm(qu - pu) * px
            if Lp < 1e-6:
                continue
            n = int(np.ceil(Lp / 0.6)) + 1
            t = np.linspace(0, 1, n)
            uv = pu + (qu - pu) * t[:, None]
            dd = p @ d + (q @ d - p @ d) * t
            ix = np.clip(np.round((uv[:, 0] - lo[0]) * px).astype(int), 0, W - 1)
            iy = np.clip(np.round((uv[:, 1] - lo[1]) * px).astype(int), 0, Hh - 1)
            vis = dd >= zmin[iy, ix] - eps
            # koşular
            k = 0
            while k < n:
                j = k
                while j + 1 < n and vis[j + 1] == vis[k]:
                    j += 1
                if j > k or n == 1:
                    seg = (uv[k, 0], uv[k, 1], uv[j, 0], uv[j, 1])
                    (gor if vis[k] else giz).append(seg)
                k = j + 1
    return {"gor": gor, "giz": giz, "lo": lo + 2, "hi": hi - 2, "r": r, "u": u, "d": d}


def kesit(aglar, p0, nk, yon):
    """Düzlem (p0, normal nk) ile dilim. Döner: ağ başına halka listesi [(N,2) u,v]."""
    r, u, d = _temel(yon)
    p0, nk = np.asarray(p0, float), np.asarray(nk, float)
    out = []
    for a in aglar:
        a = AG.kaynak_vertex(a, 1e-5)
        s = (a.V - p0) @ nk
        s = np.where(np.abs(s) < 1e-7, 1e-7, s)
        segs = []
        for tri in a.T:
            ss = s[tri]
            if (ss > 0).all() or (ss < 0).all():
                continue
            pts = []
            for i0, i1 in ((0, 1), (1, 2), (2, 0)):
                if (ss[i0] > 0) != (ss[i1] > 0):
                    t = ss[i0] / (ss[i0] - ss[i1])
                    pts.append(a.V[tri[i0]] + t * (a.V[tri[i1]] - a.V[tri[i0]]))
            if len(pts) == 2:
                segs.append(pts)
        if not segs:
            out.append([]); continue
        # halka birleştirme
        key = lambda p: tuple(np.round(p, 4))
        komsu = {}
        for k, (p, q) in enumerate(segs):
            komsu.setdefault(key(p), []).append((k, 0)); komsu.setdefault(key(q), []).append((k, 1))
        kul = np.zeros(len(segs), bool); halkalar = []
        for k0 in range(len(segs)):
            if kul[k0]:
                continue
            kul[k0] = True
            hal = [segs[k0][0], segs[k0][1]]
            son = key(segs[k0][1])
            for _ in range(len(segs)):
                bulundu = False
                for (k, e) in komsu.get(son, []):
                    if not kul[k]:
                        kul[k] = True; q = segs[k][1 - e]; hal.append(q); son = key(q); bulundu = True; break
                if not bulundu:
                    break
            H3 = np.array(hal)
            halkalar.append(np.column_stack([H3 @ r, H3 @ u]))
        out.append(halkalar)
    return out


def _alan(P2):
    x, y = P2[:, 0], P2[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)


def _icinde(p, P2):
    return Path(P2).contains_point(p)


def ciz(sf, g, f, olcek, gizli=True, kalin="kalin"):
    """g: gorunus() çıktısı; f: donustur (model u,v → kağıt)."""
    for (u0, v0, u1, v1) in g["gor"]:
        sf.cizgi([f(u0, v0), f(u1, v1)], kalin)
    if gizli:
        for (u0, v0, u1, v1) in g["giz"]:
            sf.cizgi([f(u0, v0), f(u1, v1)], "gizli")


def ciz_kesit(sf, halkalar_listesi, f, acilar=None):
    """Her ağın kesiti ayrı tarama açısıyla (komşu parçalar ayırt edilsin, ISO 128-50)."""
    for k, halkalar in enumerate(halkalar_listesi):
        if not halkalar:
            continue
        hs = [h for h in halkalar if len(h) >= 3 and abs(_alan(h)) > 1e-3]
        if not hs:
            continue
        verts, codes = [], []
        for h in hs:
            # derinlik: kaç halkanın içinde
            der = sum(_icinde(h[0] + 1e-6, g) for g in hs if g is not h)
            hh = h if (_alan(h) > 0) == (der % 2 == 0) else h[::-1]
            Q = np.array([f(p[0], p[1]) for p in hh])
            verts += list(Q) + [Q[0]]; codes += [Path.MOVETO] + [Path.LINETO] * (len(Q) - 1) + [Path.CLOSEPOLY]
            sf.cizgi(Q, "kalin", kapali=True, z=4)
        aci = (acilar[k] if acilar else (45 if k % 2 == 0 else 135))
        hatch = "////" if aci == 45 else ("\\\\\\\\" if aci == 135 else "xxxx")
        sf.ax.add_patch(PathPatch(Path(np.array(verts), codes), fill=True, fc="white", hatch=hatch, lw=0,
                                  edgecolor="black", zorder=3.5))
