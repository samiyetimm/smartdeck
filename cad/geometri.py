"""SmartDeck — parametrik geometri (build123d yerine numpy tel kafes).

- uye_boylari(v, H): her elemanın açık eksen boyu
- teleskop_bilgi(): kademe boyları, katlanmış boy, kesitler
- kutle(v): ünite kütlesi (perforasyon düşülmüş + ek parçalar)
- cerceve_modeli(v, H): analiz/cerceve.Model nesnesi + etiketler (iki ünite, tam sistem)
- katlanmis_tel(v): katlanmış tek ünite tel kafes segmentleri + bounding box
- acik_tel(v, H): açık sistem tel kafes segmentleri

Koordinat: x uzun kenar (0–1200), y kısa kenar (0–800), z yukarı, z=0 alt palet üst yüzeyi.
Ünite 1: x=0 ucu, A (y=0), B (y=800). Ünite 2: z ekseni etrafında 180° döndürülmüş.
"""
import os, sys
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad"))
sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
from cerceve import Model, kare_boru

ELEMANLAR = ["dikme", "x_capraz", "yatay_kol", "diyag_kol"]
ADET_UNITE = {"dikme": 2, "x_capraz": 2, "yatay_kol": 1, "diyag_kol": 1}


def kesitler(tel):
    return [kare_boru(tel["b0"] - 5 * k, tel["t"], P.PERF_D) for k in range(tel["n"])]


def ic_mesafe(v):
    return v["dikme"]["b0"] / 2.0  # dikme ekseninin palet kenarından içeri mesafesi


def uye_boylari(v, H):
    c = ic_mesafe(v)
    return {
        "dikme": H,
        "x_capraz": float(np.hypot(P.PALET_W - 2 * c, H - P.DZ_X_UST - P.Z_X_ALT)),
        "yatay_kol": P.PALET_L - 2 * c,
        "diyag_kol": float(np.hypot(P.PALET_L - 2 * c, H - P.Z_DIYAG_ALT)),
    }


def teleskop_bilgi(v, Hmax=max(P.H_KADEMELER)):
    """Her eleman için kademe boyu Ls = (Lmax + (n-1)·bindirme)/n."""
    Lmax = uye_boylari(v, Hmax)
    out = {}
    for ad in ELEMANLAR:
        tel = v[ad]
        n, ov = tel["n"], tel["bindirme"]
        Ls = (Lmax[ad] + (n - 1) * ov) / n
        out[ad] = {"Lmax": Lmax[ad], "Ls": Ls, "n": n, "bindirme": ov, "kesitler": kesitler(tel)}
    return out


def perf_orani(s):
    """Perforasyonla giden kütle oranı (dört yüzde Ø d, adım p)."""
    d, p = P.PERF_D, P.PERF_ADIM
    return 4 * (np.pi * d * d / 4) * s["t"] / (s["A"] * p)


def kutle(v):
    tb = teleskop_bilgi(v)
    kalem = {}
    for ad in ELEMANLAR:
        m = 0.0
        for s in tb[ad]["kesitler"]:
            m += tb[ad]["Ls"] * s["A"] * P.RHO * (1 - perf_orani(s))
        kalem[ad] = m * ADET_UNITE[ad]
    kalem.update(P.EK_KUTLE_UNITE)
    return sum(kalem.values()), kalem


# ---------------------------------------------------------------- çerçeve
def _kesit_konumda(tel_info, s_mm, L_act):
    """Eleman boyunca s konumundaki dış kesit (outer stage dış uçta: s=0)."""
    n, Ls, ov = tel_info["n"], tel_info["Ls"], tel_info["bindirme"]
    if n == 1:
        return tel_info["kesitler"][0]
    # gerçek boyda iç kademeler eşit uzatılmış kabul edilir
    ext = (L_act - Ls) / (n - 1)  # her iç kademenin bir öncekinden dışarı çıkan boyu
    if s_mm <= Ls:
        return tel_info["kesitler"][0]
    k = int(np.ceil((s_mm - Ls) / max(ext, 1e-9)))
    return tel_info["kesitler"][min(k, n - 1)]


def _kirilma_noktalari(tel_info, L_act):
    n, Ls = tel_info["n"], tel_info["Ls"]
    if n == 1:
        return []
    ext = (L_act - Ls) / (n - 1)
    return [Ls + k * ext for k in range(n - 1) if 0 < Ls + k * ext < L_act]


def _tel_uye(m, i, j, tel_info, ara_s=(), maf_i=False, maf_j=False, hedef=120.0, ad="", grup=""):
    """i (dış kademe ucu) -> j teleskopik eleman. ara_s: ekstra düğüm konumları (mm).
    Dönüş: {s: düğüm} sözlüğü (uçlar ve ara noktalar)."""
    pi, pj = m.dugum[i], m.dugum[j]
    L = float(np.linalg.norm(pj - pi))
    kir = sorted(set([0.0, L] + list(ara_s) + _kirilma_noktalari(tel_info, L)))
    kir = [s for s in kir if 0 <= s <= L]
    dugumler = {0.0: m.mafsal(i) if maf_i else i, L: m.mafsal(j) if maf_j else j}
    for s in kir[1:-1]:
        dugumler[s] = m.dugum_ekle(pi + (pj - pi) * s / L)
    for a, b in zip(kir[:-1], kir[1:]):
        nsub = max(1, int(np.ceil((b - a) / hedef)))
        sec = _kesit_konumda(tel_info, (a + b) / 2, L)
        prev = dugumler[a]
        for k in range(1, nsub + 1):
            nxt = dugumler[b] if k == nsub else m.dugum_ekle(pi + (pj - pi) * (a + (b - a) * k / nsub) / L)
            m.eleman_ekle(prev, nxt, sec, ad=ad, grup=grup)
            prev = nxt
    return dugumler


def cerceve_modeli(v, H):
    tb = teleskop_bilgi(v)
    c = ic_mesafe(v)
    m = Model(E=P.E_MOD, Gm=P.G_MOD, k_mentese=P.K_MENTESE)
    zx1, zx2, zd = P.Z_X_ALT, H - P.DZ_X_UST, P.Z_DIYAG_ALT
    # düğüm konumları: (ünite, dikme) -> (x, y)
    xy = {(1, "A"): (c, c), (1, "B"): (c, P.PALET_W - c),
          (2, "A"): (P.PALET_L - c, P.PALET_W - c), (2, "B"): (P.PALET_L - c, c)}
    lab = {}
    for (u, d), (x, y) in xy.items():
        alt = m.dugum_ekle([x, y, 0.0], f"{d}{u}_0")
        ust = m.dugum_ekle([x, y, H], f"{d}{u}_H")
        ara = [zx1, zx2] + ([zd] if d == "A" else [])
        nd = _tel_uye(m, alt, ust, tb["dikme"], ara_s=ara, ad=f"Dikme {d}{u}", grup="dikme")
        lab[f"{d}{u}_0"], lab[f"{d}{u}_H"] = alt, ust
        lab[f"{d}{u}_x1"], lab[f"{d}{u}_x2"] = nd[zx1], nd[zx2]
        if d == "A":
            lab[f"A{u}_d"] = nd[zd]
        m.sabitle(alt, (0, 1, 2, 5))   # ayak: öteleme + dikme ekseninde dönme tutulu
    for u in (1, 2):
        # X çaprazlar (kısa uç düzlemi), alt uç dış kademe
        _tel_uye(m, lab[f"A{u}_x1"], lab[f"B{u}_x2"], tb["x_capraz"], maf_i=True, maf_j=True,
                 ad=f"X çapraz {u}a", grup="x_capraz")
        _tel_uye(m, lab[f"B{u}_x1"], lab[f"A{u}_x2"], tb["x_capraz"], maf_i=True, maf_j=True,
                 ad=f"X çapraz {u}b", grup="x_capraz")
        karsi = 2 if u == 1 else 1
        Lk = uye_boylari(v, H)["yatay_kol"]
        nd = _tel_uye(m, lab[f"A{u}_H"], lab[f"B{karsi}_H"], tb["yatay_kol"], ara_s=[Lk / 2],
                      maf_i=True, maf_j=True, ad=f"Yatay kol {u}", grup="yatay_kol")
        lab[f"kol{u}_orta"] = nd[Lk / 2]
        _tel_uye(m, lab[f"A{u}_d"], lab[f"B{karsi}_H"], tb["diyag_kol"], maf_i=True, maf_j=True,
                 ad=f"Diyagonal kol {u}", grup="diyag_kol")
    return m, lab


# ---------------------------------------------------------------- tel kafes
def acik_tel(v, H):
    """(p1, p2, b, grup) listesi — çizim için, tam sistem."""
    m, lab = cerceve_modeli(v, H)
    seg = []
    for e in m.eleman:
        seg.append((m.dugum[e["i"]], m.dugum[e["j"]], e["s"]["b"], e["grup"]))
    return seg, m, lab


def katlanmis_tel(v):
    """Tek ünitenin katlanmış hâli. A dikmesi orijinde; B, A'ya doğru (y) kaymış;
    X çaprazlar dikmelerin önünde/arkasında dikleşmiş; kollar A'nın uzun kenar
    yüzüne yatırılmış (yatay kol tepeden aşağı, diyagonal kol alttan yukarı).
    Dönüş: segmentler, bbox (min, max), uyum kontrolleri."""
    tb = teleskop_bilgi(v)
    bd = v["dikme"]["b0"]; bx = v["x_capraz"]["b0"]
    bk = v["yatay_kol"]["b0"]; bdg = v["diyag_kol"]["b0"]
    Lp = tb["dikme"]["Ls"]
    yB = bd + 10.0                       # B ekseni, A'ya kaymış (L pabucu + boşluk)
    seg = []
    seg.append((np.array([0, 0, 0.]), np.array([0, 0, Lp]), bd, "dikme"))
    seg.append((np.array([0, yB, 0.]), np.array([0, yB, Lp]), bd, "dikme"))
    # X çaprazlar: alt uç z=Z_X_ALT, üst uç kapalı dikmede (Lp - DZ)
    span = (Lp - P.DZ_X_UST) - P.Z_X_ALT
    Lx_kapali = tb["x_capraz"]["Ls"]
    for sgn, (y1, y2) in ((-1, (0, yB)), (1, (yB, 0))):
        xo = sgn * (bd / 2 + bx / 2 + 2)
        dz = np.sqrt(max(Lx_kapali ** 2 - yB ** 2, 0))
        seg.append((np.array([xo, y1, P.Z_X_ALT]), np.array([xo, y2, P.Z_X_ALT + max(dz, span)]), bx, "x_capraz"))
    # kollar A'nın +x (uzun kenar) yüzünde
    xo = bd / 2 + bx + 4 + bk / 2
    Lk = tb["yatay_kol"]["Ls"]
    seg.append((np.array([xo, 0, Lp]), np.array([xo, 0, Lp - Lk]), bk, "yatay_kol"))
    xo2 = xo + bk / 2 + bdg / 2 + 2
    Ld = tb["diyag_kol"]["Ls"]
    seg.append((np.array([xo2, 0, P.Z_DIYAG_ALT]), np.array([xo2, 0, P.Z_DIYAG_ALT + Ld]), bdg, "diyag_kol"))
    pts = []
    for p1, p2, b, _ in seg:
        for p in (p1, p2):
            pts.append(p - b / 2); pts.append(p + b / 2)
    pts = np.array(pts)
    # L pabucu (50x50) ve ayak plakası (100x80x3) zarfı
    pts = np.vstack([pts, [[-25, -25, -3], [25, 25, 0], [-50, -40, -3], [50, yB + 40, 0]]])
    lo, hi = pts.min(0), pts.max(0)
    uyum = {
        "X kapalı boy ≤ kapalı dikme açıklığı": Lx_kapali <= span + 1e-6 or (Lx_kapali ** 2 - yB ** 2) ** 0.5 <= span,
        "X çapraz kapalıyken dikme dışına taşmıyor": P.Z_X_ALT + max(np.sqrt(max(Lx_kapali ** 2 - yB ** 2, 0)), span) <= Lp + 1,
        "Yatay kol kapalı ≤ dikme kapalı": Lk <= Lp + 1,
        "Diyagonal kol kapalı ≤ dikme kapalı": P.Z_DIYAG_ALT + Ld <= Lp + 1,
    }
    return seg, (lo, hi), uyum


def katlanmis_olcu(v):
    _, (lo, hi), uyum = katlanmis_tel(v)
    d = hi - lo
    return {"boyut_mm": d, "en_uzun_mm": float(d.max()), "hacim_L": float(np.prod(d) / 1e6), "uyum": uyum}


if __name__ == "__main__":
    for ad, v in P.VARYANTLAR.items():
        mk, kalem = kutle(v)
        ko = katlanmis_olcu(v)
        print(f"{ad}: ünite kütlesi {mk:.2f} kg")
        for k, x in kalem.items():
            print(f"   {k:45s} {x:6.2f} kg")
        print(f"   katlanmış (x,y,z) = {np.round(ko['boyut_mm'])} mm, en uzun {ko['en_uzun_mm']:.0f} mm, "
              f"hacim {ko['hacim_L']:.1f} L")
        for k, ok in ko["uyum"].items():
            print(f"   [{'OK' if ok else 'HATA'}] {k}")
        tb = teleskop_bilgi(v)
        for e in ELEMANLAR:
            print(f"   {e:10s} Lmax={tb[e]['Lmax']:.0f}  Ls={tb[e]['Ls']:.0f}  n={tb[e]['n']}")
