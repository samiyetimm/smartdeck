"""Gölgeli katı render (yedek yol, matplotlib): ortografik z-tamponlu tarama (numpy), yüz normali tabanlı
aydınlatma, parça/derinlik/normal süreksizliğinden kenar ve siluet çizgileri, 2× süper örnekleme.
(İlk sürüm Poly3DCollection ressam algoritmasıydı; iç–dış boru gibi yakın yüzlerde sıralama hatası verdiği
için z-tampona geçildi. Çıktı yine matplotlib figürüdür.)
- Arka yüz ayıklama (kameraya bakmayan üçgenler çizilmez).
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


def _goz_eksen(goz):
    up = np.array([0, 0, 1.0]); sag = np.cross(up, goz); sag /= np.linalg.norm(sag)
    ust = np.cross(goz, sag)
    return sag, ust


def rasterle(P3, goz, px_mm, lo_uv, W, Hh):
    """Z-tamponlu tarama: her pikselde en yakın üçgenin kimliği ve derinliği."""
    sag, ust = _goz_eksen(goz)
    V = P3.reshape(-1, 3)
    X = ((V @ sag - lo_uv[0]) * px_mm).reshape(-1, 3)
    Y = ((V @ ust - lo_uv[1]) * px_mm).reshape(-1, 3)
    D = (V @ goz).reshape(-1, 3)
    zb = np.full((Hh, W), -np.inf); idb = np.full((Hh, W), -1, int)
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
        yeni = zz > zb[gym, gxm]
        zb[gym[yeni], gxm[yeni]] = zz[yeni]; idb[gym[yeni], gxm[yeni]] = i
    return idb, zb


def sahne(aglar, yol, elev=22, azim=-58, sinir=None, baslik=None, alt_yazi=None, etiketler=(),
          olcek=None, boyut=(11, 8.5), dpi=220, kirp=None, cizgiler=(), olcu3d=(), kenar=True,
          zoom=1.0, eksen_kutu=False, kirpma_disi=(), ss=2, kenar_aci=35.0):
    """Z-tamponlu gölgeli katı render (yüz normali aydınlatma + kenar/siluet çizgileri).
    aglar: Ag listesi. kirp: (lo, hi) kutusu (tüm köşeleri içinde kalan üçgenler).
    etiketler: [(metin, (x,y,z), (dx_pt, dy_pt))]. olcek: ((x,y,z), uzunluk, 'x'|'y'|'z', metin).
    olcu3d: [((p1), (p2), metin, ofset_vektörü)]. sinir: görüntülenecek 3B kutu (çerçeveleme)."""
    parca_id = []; Ps = []; Cs = []
    for k, a in enumerate(aglar):
        P3 = a.V[a.T]; C = np.tile(a.renk, (len(a.T), 1)) if a.yuz_renk is None else a.yuz_renk
        if kirp is not None:
            lo, hi = np.asarray(kirp[0]), np.asarray(kirp[1])
            ok = np.all((P3 >= lo - 1e-6) & (P3 <= hi + 1e-6), axis=(1, 2))
            P3, C = P3[ok], C[ok]
        Ps.append(P3); Cs.append(C); parca_id.append(np.full(len(P3), k))
    for j, a in enumerate(kirpma_disi):
        Ps.append(a.V[a.T]); Cs.append(np.tile(a.renk, (len(a.T), 1)) if a.yuz_renk is None else a.yuz_renk)
        parca_id.append(np.full(len(a.T), len(aglar) + j))
    P3 = np.vstack(Ps); C = np.vstack(Cs); pid = np.concatenate(parca_id)
    goz = _goz(elev, azim); sag, ust = _goz_eksen(goz)
    n = np.cross(P3[:, 1] - P3[:, 0], P3[:, 2] - P3[:, 0])
    L = np.linalg.norm(n, axis=1); ok = L > 1e-12
    P3, C, n, pid = P3[ok], C[ok], n[ok] / L[ok, None], pid[ok]
    on = n @ goz > 1e-6
    P3, C, n, pid = P3[on], C[on], n[on], pid[on]
    FC = golgele(n, C, goz)
    # çerçeve
    if sinir is None:
        Q = P3.reshape(-1, 3)
    else:
        lo, hi = map(np.asarray, sinir)
        Q = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    u = Q @ sag; v = Q @ ust
    cu, cv = (u.min() + u.max()) / 2, (v.min() + v.max()) / 2
    ru, rv = (u.max() - u.min()) / 2 / zoom, (v.max() - v.min()) / 2 / zoom
    ust_pay = (0.07 if len(baslik) <= int(boyut[0] * 72 / (12.5 * 0.66)) else 0.10) if baslik else 0.02
    alt_pay = 0.04 if alt_yazi else 0.02
    ax_w, ax_h = boyut[0], boyut[1] * (1 - ust_pay - alt_pay)
    # en-boy uyumu
    if ru / rv > ax_w / ax_h:
        rv = ru * ax_h / ax_w
    else:
        ru = rv * ax_w / ax_h
    Wp = int(ax_w * dpi * ss); Hp = int(ax_h * dpi * ss)
    px_mm = Wp / (2 * ru)
    lo_uv = (cu - ru, cv - rv)
    idb, zb = rasterle(P3, goz, px_mm, lo_uv, Wp, Hp)
    img = np.ones((Hp, Wp, 3))
    m = idb >= 0
    img[m] = FC[idb[m]]
    if kenar:
        # kenar: parça değişimi, derinlik sıçraması, normal açısı
        nb = np.zeros((Hp, Wp, 3)); nb[m] = n[idb[m]]
        pb = np.full((Hp, Wp), -1); pb[m] = pid[idb[m]]
        zz = np.where(m, zb, -1e9)
        e = np.zeros((Hp, Wp), bool)
        cosmax = np.cos(np.deg2rad(kenar_aci))
        dz_esik = max(1.5, 6.0 / px_mm)  # mm; eğik yüzde piksel başı derinlik değişimi kenar sayılmasın
        for dy, dx in ((0, 1), (1, 0), (1, 1)):
            a_ = (slice(0, Hp - dy), slice(0, Wp - dx)); b_ = (slice(dy, Hp), slice(dx, Wp))
            ikisi = m[a_] & m[b_]
            fark = (pb[a_] != pb[b_]) | (ikisi & ((np.abs(zz[a_] - zz[b_]) > dz_esik) |
                                                  ((nb[a_] * nb[b_]).sum(-1) < cosmax)))
            e[a_] |= fark
        img[e] = img[e] * 0.25
    if ss > 1:
        img = img[:Hp - Hp % ss, :Wp - Wp % ss].reshape(Hp // ss, ss, Wp // ss, ss, 3).mean((1, 3))
    fig = plt.figure(figsize=boyut, dpi=dpi)
    ax = fig.add_axes([0, alt_pay, 1, 1 - ust_pay - alt_pay])
    ax.imshow(img, origin="lower", extent=(cu - ru, cu + ru, cv - rv, cv + rv), interpolation="lanczos")
    ax.set_xlim(cu - ru, cu + ru); ax.set_ylim(cv - rv, cv + rv); ax.set_aspect("equal"); ax.axis("off")

    def p2d(p):
        p = np.asarray(p, float); return (p @ sag, p @ ust)
    for (p1, p2, renk, lw) in cizgiler:
        A2, B2 = p2d(p1), p2d(p2); ax.plot([A2[0], B2[0]], [A2[1], B2[1]], color=renk, lw=lw, zorder=10)
    def _etiket(metin, xy, dx, dy):
        return ax.annotate(metin, xy=xy, xycoords="data", xytext=(dx, dy), textcoords="offset points",
                           fontsize=8.5, ha="left" if dx >= 0 else "right", va="center",
                           bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#333333", lw=0.6, alpha=0.95),
                           arrowprops=dict(arrowstyle="-|>", color="#222222", lw=0.7, shrinkA=0, shrinkB=1,
                                           mutation_scale=7), zorder=20)
    # İ-41 (12-10): etiket figür dışına taşarsa ok yönü ters çevrilir; hâlâ taşıyorsa içeri kaydırılır
    rnd = fig.canvas.get_renderer(); FW, FH = fig.bbox.width, fig.bbox.height
    for (metin, p, (dx, dy)) in etiketler:
        xy = p2d(p); an = _etiket(metin, xy, dx, dy)
        bb_ = an.get_window_extent(rnd)
        if bb_.x1 > FW - 4 or bb_.x0 < 4:
            an.remove(); dx = -dx; an = _etiket(metin, xy, dx, dy); bb_ = an.get_window_extent(rnd)
            if bb_.x1 > FW - 4:
                an.remove(); an = _etiket(metin, xy, dx - (bb_.x1 - FW + 8) * 72 / dpi, dy)
            elif bb_.x0 < 4:
                an.remove(); an = _etiket(metin, xy, dx + (8 - bb_.x0) * 72 / dpi, dy)
        if bb_.y1 > FH * (1 - ust_pay) or bb_.y0 < FH * alt_pay:
            an.remove(); an = _etiket(metin, xy, dx, -dy)
    for (p1, p2, metin, of) in olcu3d:
        p1 = np.asarray(p1, float); p2 = np.asarray(p2, float); of = np.asarray(of, float)
        a, b = p1 + of, p2 + of
        for q, r in ((p1, a), (p2, b)):
            Q1, Q2 = p2d(q), p2d(r); ax.plot([Q1[0], Q2[0]], [Q1[1], Q2[1]], color="#0b3d91", lw=0.6, zorder=12)
        A2, B2 = p2d(a), p2d(b)
        ax.annotate("", xy=B2, xytext=A2, xycoords="data",
                    arrowprops=dict(arrowstyle="<|-|>", color="#0b3d91", lw=0.9, mutation_scale=8), zorder=21)
        mm_ = ((A2[0] + B2[0]) / 2, (A2[1] + B2[1]) / 2)
        ax.annotate(metin, xy=mm_, xycoords="data", xytext=(5, 0), textcoords="offset points", fontsize=8.5,
                    color="#0b3d91", ha="left", va="center",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=22)
    if olcek is not None:
        p0, uz, yon, metin = olcek
        p0 = np.asarray(p0, float); e_ = np.asarray({"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[yon], float)
        nseg = 5
        for i in range(nseg):
            Q1 = p2d(p0 + e_ * uz * i / nseg); Q2 = p2d(p0 + e_ * uz * (i + 1) / nseg)
            ax.plot([Q1[0], Q2[0]], [Q1[1], Q2[1]], color="black" if i % 2 == 0 else "#bbbbbb", lw=4,
                    solid_capstyle="butt", zorder=20)
        A2, B2 = p2d(p0), p2d(p0 + e_ * uz)
        ax.annotate(metin, xy=((A2[0] + B2[0]) / 2, (A2[1] + B2[1]) / 2), xycoords="data", xytext=(0, -9),
                    textcoords="offset points", fontsize=8.5, ha="center", va="top", zorder=25,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))
    if baslik:
        import textwrap   # İ-41: uzun başlık figür genişliğine sarılır (kesilmez)
        n_kar = max(40, int(boyut[0] * 72 / (12.5 * 0.66)))
        satir = textwrap.wrap(baslik, n_kar)
        fs = 12.5 if len(satir) == 1 else 11.0
        fig.text(0.015, 0.985, "\n".join(textwrap.wrap(baslik, int(n_kar * 12.5 / fs))), fontsize=fs, weight="bold", va="top")
    if alt_yazi:
        import textwrap
        fig.text(0.015, 0.008, "\n".join(textwrap.wrap(alt_yazi, int(boyut[0] * 72 / (7.6 * 0.55)))), fontsize=7.6,
                 va="bottom", color="#333333")
    fig.savefig(yol, dpi=dpi, facecolor="white")
    plt.close(fig)
    return int(m.sum())
