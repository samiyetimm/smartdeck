"""Tel kafes görselleri: açık en yüksek, açık en alçak, katlanmış (3D) ve 2D görünüşler.
Kullanım: python3 cad/ciz.py V1   -> cad/cikti/V1/*.png
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad"))
import parametreler as P
import geometri as GEO

RENK = {"dikme": "#1f4e79", "x_capraz": "#c55a11", "yatay_kol": "#2e7d32", "diyag_kol": "#7b1fa2",
        "ust_baslik": "#00838f"}
AD = {"dikme": "Dikme", "x_capraz": "X çapraz / gergi", "yatay_kol": "Yatay kol", "diyag_kol": "Bacak / diyagonal",
      "ust_baslik": "Üst başlık"}


def _kutu(ax, x0, x1, y0, y1, z0, z1, **kw):
    X = [x0, x1]; Y = [y0, y1]; Z = [z0, z1]
    for a in X:
        for b in Y:
            ax.plot([a, a], [b, b], Z, **kw)
    for a in X:
        for c in Z:
            ax.plot([a, a], Y, [c, c], **kw)
    for b in Y:
        for c in Z:
            ax.plot(X, [b, b], [c, c], **kw)


def _esit(ax, lo, hi):
    c = (np.array(lo) + np.array(hi)) / 2; r = (np.array(hi) - np.array(lo)).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    try:
        ax.set_box_aspect((1, 1, 1))
    except Exception:
        pass


def _lejant(ax):
    for g, c in RENK.items():
        ax.plot([], [], color=c, lw=3, label=AD[g])
    ax.legend(loc="upper left", fontsize=8)


def acik_3d(vad, H, yol):
    v = P.VARYANTLAR[vad]
    seg, _, _ = GEO.acik_tel(v, H)
    fig = plt.figure(figsize=(8, 7)); ax = fig.add_subplot(111, projection="3d")
    for p1, p2, b, g in seg:
        ax.plot(*zip(p1, p2), color=RENK[g], lw=1 + b / 12)
    _kutu(ax, 0, P.PALET_L, 0, P.PALET_W, -P.PALET_H, 0, color="#8d6e63", lw=0.8)
    _kutu(ax, 0, P.PALET_L, 0, P.PALET_W, H, H + P.PALET_H, color="#8d6e63", lw=0.8, ls="--")
    _esit(ax, (0, 0, -P.PALET_H), (P.PALET_L, P.PALET_W, H + P.PALET_H))
    ax.view_init(22, -58)
    ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)"); ax.set_zlabel("z (mm)")
    ax.set_title(f"SmartDeck {vad} — açık, H = {H:.0f} mm (tel kafes; palet kesikli)")
    _lejant(ax); fig.tight_layout(); fig.savefig(yol, dpi=130); plt.close(fig)


def katlanmis_3d(vad, yol):
    v = P.VARYANTLAR[vad]
    seg, (lo, hi), uyum = GEO.katlanmis_tel(v)
    ko = GEO.katlanmis_olcu(v)
    fig = plt.figure(figsize=(6, 8)); ax = fig.add_subplot(111, projection="3d")
    for p1, p2, b, g in seg:
        ax.plot(*zip(p1, p2), color=RENK[g], lw=2 + b / 8)
    _kutu(ax, lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], color="grey", lw=0.6, ls=":")
    _esit(ax, lo, hi); ax.view_init(20, -50)
    d = ko["boyut_mm"]
    ax.set_title(f"{vad} — katlanmış tek ünite\n{d[0]:.0f} × {d[1]:.0f} × {d[2]:.0f} mm, {ko['hacim_L']:.1f} L "
                 f"(tel kafes zarfı)", fontsize=10)
    _lejant(ax); fig.tight_layout(); fig.savefig(yol, dpi=130); plt.close(fig)


def gorunusler(vad, H, yol):
    v = P.VARYANTLAR[vad]
    seg, _, _ = GEO.acik_tel(v, H)
    fig, axs = plt.subplots(1, 3, figsize=(15, 5.5))
    plan = [("Kısa uç görünüşü (y–z, x=0'dan)", 1, 2, P.PALET_W),
            ("Uzun kenar görünüşü (x–z, y=0'dan)", 0, 2, P.PALET_L),
            ("Üstten görünüş (x–y)", 0, 1, P.PALET_L)]
    for ax, (bas, i, j, gen) in zip(axs, plan):
        for p1, p2, b, g in seg:
            if bas.startswith("Kısa") and min(p1[0], p2[0]) > 300:
                continue  # yalnız ünite 1 kısa ucu (arka ünite gizli)
            ax.plot([p1[i], p2[i]], [p1[j], p2[j]], color=RENK[g], lw=1 + b / 12)
        if j == 2:
            ax.add_patch(plt.Rectangle((0, -P.PALET_H), gen, P.PALET_H, fc="#d7ccc8", ec="#8d6e63"))
            ax.add_patch(plt.Rectangle((0, H), gen, P.PALET_H, fc="none", ec="#8d6e63", ls="--"))
            ax.axhline(H, color="grey", lw=0.5, ls=":")
            ax.text(gen * 0.02, H + P.PALET_H + 30, f"H = {H:.0f}", fontsize=9)
        else:
            ax.add_patch(plt.Rectangle((0, 0), P.PALET_L, P.PALET_W, fc="none", ec="#8d6e63", ls="--"))
        ax.set_aspect("equal"); ax.set_title(bas, fontsize=10); ax.grid(alpha=0.3)
        ax.set_xlabel("mm")
    for g, c in RENK.items():
        axs[0].plot([], [], color=c, lw=3, label=AD[g])
    axs[0].legend(fontsize=8, loc="center")
    fig.suptitle(f"SmartDeck {vad} — 2D görünüşler, H = {H:.0f} mm")
    fig.tight_layout(); fig.savefig(yol, dpi=130); plt.close(fig)


if __name__ == "__main__":
    for vad in sys.argv[1:] or ["V1"]:          # birden çok varyant: python3 cad/ciz.py V2 V3 V4
        out = os.path.join(KOK, "cad", "cikti", vad)
        os.makedirs(out, exist_ok=True)
        Hmax, Hmin = max(P.H_KADEMELER), min(P.H_KADEMELER)
        acik_3d(vad, Hmax, os.path.join(out, f"{vad}_acik_H{Hmax}.png"))
        acik_3d(vad, Hmin, os.path.join(out, f"{vad}_acik_H{Hmin}.png"))
        katlanmis_3d(vad, os.path.join(out, f"{vad}_katlanmis.png"))
        gorunusler(vad, Hmax, os.path.join(out, f"{vad}_gorunusler_H{Hmax}.png"))
        print("yazıldı:", sorted(os.listdir(out)))
