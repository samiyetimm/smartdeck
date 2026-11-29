"""Gölgeli katı render (yedek yol): matplotlib Poly3DCollection, yüz normali tabanlı aydınlatma.
- Arka yüz ayıklama (kameraya bakmayan üçgenler çizilmez) + ressam algoritması.
- Lambert (2 ışık) + ortam + Blinn-Phong parlama; malzeme rengi üçgen başına.
- Etiketler 2B projeksiyonla (çizgili kılavuz), ölçek çubuğu 3B eksen yönünde.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection, Line3DCollection
from mpl_toolkits.mplot3d import proj3d
import ag as AG

plt.rcParams["font.family"] = "DejaVu Sans"


def _goz(elev, azim):
    e, a = np.deg2rad(elev), np.deg2rad(azim)
    return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])


def golgele(n, C, goz, isiklar=None):
    if isiklar is None:
        # kameraya göre: sol üst ana ışık + sağ dolgu
        up = np.array([0, 0, 1.0]); sag = np.cross(goz, up); sag /= np.linalg.norm(sag) + 1e-12
        ust = np.cross(sag, goz)
        L1 = goz * 0.8 - sag * 0.45 + ust * 0.7; L1 /= np.linalg.norm(L1)
        L2 = goz * 0.6 + sag * 0.7 - ust * 0.1; L2 /= np.linalg.norm(L2)
        isiklar = [(L1, 0.62), (L2, 0.25)]
    k = np.full(len(n), 0.30)
    spec = np.zeros(len(n))
    for L, w in isiklar:
        d = np.clip(n @ L, 0, None); k += w * d
        Hh = L + goz; Hh /= np.linalg.norm(Hh)
        spec += 0.18 * w / 0.62 * np.clip(n @ Hh, 0, None) ** 40
    out = np.clip(C * k[:, None] + spec[:, None], 0, 1)
    return out


def gorunur(P3, goz, cozunurluk=1600):
    """Kimlik tamponu (ID buffer) ile gizli yüz ayıklama: her piksel merkezinde en yakın üçgen.
    Döner: görünür maske. Hiç piksel merkezi kapsamayan (alt-piksel) üçgenler korunur."""
    up = np.array([0, 0, 1.0]); sag = np.cross(up, goz); sag /= np.linalg.norm(sag)
    ust = np.cross(goz, sag)
    V = P3.reshape(-1, 3)
    u = V @ sag; v = V @ ust; d = V @ goz            # d büyük = kameraya yakın
    lo_u, hi_u, lo_v, hi_v = u.min(), u.max(), v.min(), v.max()
    s = (cozunurluk - 1) / max(hi_u - lo_u, hi_v - lo_v)
    X = ((u - lo_u) * s).reshape(-1, 3); Y = ((v - lo_v) * s).reshape(-1, 3); D = d.reshape(-1, 3)
    W = int(np.ceil((hi_u - lo_u) * s)) + 2; Hh = int(np.ceil((hi_v - lo_v) * s)) + 2
    zb = np.full((Hh, W), -np.inf); idb = np.full((Hh, W), -1, int)
    kapsadi = np.zeros(len(X), bool)
    for i in range(len(X)):
        x, y, z = X[i], Y[i], D[i]
        x0, x1 = int(np.ceil(x.min())), int(np.floor(x.max()))
        y0, y1 = int(np.ceil(y.min())), int(np.floor(y.max()))
        if x1 < x0 or y1 < y0:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(den) < 1e-12:
            continue
        l0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
        l1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
        l2 = 1 - l0 - l1
        m = (l0 >= -1e-9) & (l1 >= -1e-9) & (l2 >= -1e-9)
        if not m.any():
            continue
        kapsadi[i] = True
        zz = l0 * z[0] + l1 * z[1] + l2 * z[2]
        gxm, gym, zm = gx[m], gy[m], zz[m]
        yeni = zm > zb[gym, gxm]
        zb[gym[yeni], gxm[yeni]] = zm[yeni]; idb[gym[yeni], gxm[yeni]] = i
    vis = np.zeros(len(X), bool); ids = np.unique(idb[idb >= 0]); vis[ids] = True
    return vis | ~kapsadi


def sahne(aglar, yol, elev=22, azim=-58, sinir=None, baslik=None, alt_yazi=None, etiketler=(),
          olcek=None, boyut=(11, 8.5), dpi=220, kirp=None, cizgiler=(), olcu3d=(), kenar=True,
          zoom=1.0, eksen_kutu=False, kirpma_disi=()):
    """aglar: Ag listesi. kirp: (lo, hi) kutusu dışındaki üçgenler atılır (yakın plan).
    etiketler: [(metin, (x,y,z), (dx_pt, dy_pt))]. olcek: ((x,y,z), uzunluk, yön 'x'|'y'|'z', metin).
    olcu3d: [((p1), (p2), metin, ofset_vektor)] 3B ölçü çizgisi."""
    g = AG.birlestir(aglar)
    P3 = g.V[g.T]; C = g.yuz_renk
    if kirp is not None:
        lo, hi = np.asarray(kirp[0]), np.asarray(kirp[1])
        ok = np.all((P3 >= lo - 1e-6) & (P3 <= hi + 1e-6), axis=(1, 2))
        P3, C = P3[ok], C[ok]
    if kirpma_disi:
        g2 = AG.birlestir(list(kirpma_disi))
        P3 = np.vstack([P3, g2.V[g2.T]]); C = np.vstack([C, g2.yuz_renk])
    goz = _goz(elev, azim)
    n = np.cross(P3[:, 1] - P3[:, 0], P3[:, 2] - P3[:, 0])
    L = np.linalg.norm(n, axis=1); ok = L > 1e-12
    P3, C, n = P3[ok], C[ok], n[ok] / L[ok, None]
    on = n @ goz > 1e-6
    P3, C, n = P3[on], C[on], n[on]
    vis = gorunur(P3, goz)
    P3, C, n = P3[vis], C[vis], n[vis]
    FC = golgele(n, C, goz)
    fig = plt.figure(figsize=boyut, dpi=dpi)
    ax = fig.add_axes([0.0, 0.0, 1.0, 0.93 if baslik else 1.0], projection="3d")
    ax.set_proj_type("ortho")
    pc = Poly3DCollection(P3, facecolors=FC, edgecolors=FC if kenar else "none", linewidths=0.25)
    ax.add_collection3d(pc)
    if sinir is None:
        lo = P3.reshape(-1, 3).min(0); hi = P3.reshape(-1, 3).max(0)
    else:
        lo, hi = map(np.asarray, sinir)
    rng = hi - lo
    ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect(rng, zoom=zoom)
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    ax.computed_zorder = False
    for (p1, p2, renk, lw) in cizgiler:
        ax.plot(*zip(p1, p2), color=renk, lw=lw, zorder=10)
    fig.canvas.draw()

    def p2d(p):
        x2, y2, _ = proj3d.proj_transform(p[0], p[1], p[2], ax.get_proj())
        return x2, y2
    for (metin, p, (dx, dy)) in etiketler:
        x2, y2 = p2d(p)
        ax.annotate(metin, xy=(x2, y2), xycoords="data", xytext=(dx, dy), textcoords="offset points",
                    fontsize=8.5, ha="left" if dx >= 0 else "right", va="center",
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#333333", lw=0.6, alpha=0.95),
                    arrowprops=dict(arrowstyle="-|>", color="#222222", lw=0.7, shrinkA=0, shrinkB=1,
                                    mutation_scale=7), zorder=20)
    for (p1, p2, metin, of) in olcu3d:
        p1 = np.asarray(p1, float); p2 = np.asarray(p2, float); of = np.asarray(of, float)
        a, b = p1 + of, p2 + of
        for q, r in ((p1, a), (p2, b)):
            ax.plot(*zip(q + of * 0.1, r + of * 0.15), color="#0b3d91", lw=0.6, zorder=12)
        A2, B2 = p2d(a), p2d(b)
        ax.annotate("", xy=B2, xytext=A2, xycoords="data",
                    arrowprops=dict(arrowstyle="<|-|>", color="#0b3d91", lw=0.9, mutation_scale=8), zorder=21)
        m = (np.array(A2) + np.array(B2)) / 2
        ax.annotate(metin, xy=m, xycoords="data", xytext=(4, 0), textcoords="offset points", fontsize=8.5,
                    color="#0b3d91", ha="left", va="center",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=22)
    if olcek is not None:
        p0, uz, yon, metin = olcek
        p0 = np.asarray(p0, float); e = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[yon]
        p1 = p0 + uz * np.asarray(e, float)
        A2, B2 = p2d(p0), p2d(p1)
        ax.annotate("", xy=B2, xytext=A2, xycoords="data",
                    arrowprops=dict(arrowstyle="|-|", color="black", lw=1.6, mutation_scale=4), zorder=21)
        nseg = 5
        for i in range(nseg):
            q0 = p0 + (p1 - p0) * i / nseg; q1 = p0 + (p1 - p0) * (i + 1) / nseg
            ax.plot(*zip(q0, q1), color="black" if i % 2 == 0 else "white", lw=3.5, zorder=20,
                    solid_capstyle="butt")
        m = (np.array(A2) + np.array(B2)) / 2
        ax.annotate(metin, xy=m, xycoords="data", xytext=(0, -11), textcoords="offset points",
                    fontsize=8.5, ha="center", va="top", zorder=22)
    if baslik:
        fig.text(0.015, 0.975, baslik, fontsize=12.5, weight="bold", va="top")
    if alt_yazi:
        fig.text(0.015, 0.012, alt_yazi, fontsize=7.6, va="bottom", color="#333333")
    fig.savefig(yol, dpi=dpi, facecolor="white")
    plt.close(fig)
    return len(P3)
