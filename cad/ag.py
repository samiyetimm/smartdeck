"""SmartDeck — kütüphanesiz katı ağ (yedek yol: build123d/OCP yok).

Her parça kapalı, yönlendirilmiş üçgen ağ (manifold) olarak üretilir:
  - kalin_sac(): bir profil eğrisi (kare boru, L profil, düz plaka) et kalınlığıyla
    z boyunca uzatılır; dış ve iç yüzler aynı (s, z) parametre ızgarasını paylaşır,
    delikler bu ızgarada gerçek daire olarak açılır, delik duvarları dış ile iç
    yüzü bağlar (gerçek et kalınlıklı delik).
  - silindir(), simit(), kutu(): pim, halka, palet tahtası.
  - hacim() diverjans teoremi, kontrol() su geçirmezlik (her kenar 2 üçgen, zıt yön).
  - stl_yaz(): ASCII STL.
Birimler mm.
"""
import numpy as np


class Ag:
    def __init__(self, V, T, ad="", renk=(0.72, 0.75, 0.78)):
        self.V = np.asarray(V, float)
        self.T = np.asarray(T, int)
        self.ad = ad
        self.renk = renk
        self.yuz_renk = None  # üçgen başına renk (isteğe bağlı)

    def kopya(self):
        a = Ag(self.V.copy(), self.T.copy(), self.ad, self.renk)
        a.yuz_renk = None if self.yuz_renk is None else self.yuz_renk.copy()
        return a

    def tasi(self, d):
        a = self.kopya(); a.V = a.V + np.asarray(d, float); return a

    def dondur(self, R, merkez=(0, 0, 0)):
        a = self.kopya(); m = np.asarray(merkez, float)
        a.V = (a.V - m) @ np.asarray(R, float).T + m
        if np.linalg.det(R) < 0:
            a.T = a.T[:, ::-1]
        return a

    def normaller(self):
        p = self.V[self.T]
        n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
        L = np.linalg.norm(n, axis=1, keepdims=True); L[L == 0] = 1
        return n / L

    def sinir(self):
        return self.V.min(0), self.V.max(0)


def Rz(a):
    c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])


def Rx(a):
    c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def Ry(a):
    c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def birlestir(aglar, ad=""):
    V, T, C = [], [], []; o = 0
    for a in aglar:
        V.append(a.V); T.append(a.T + o); o += len(a.V)
        C.append(np.tile(a.renk, (len(a.T), 1)) if a.yuz_renk is None else a.yuz_renk)
    g = Ag(np.vstack(V), np.vstack(T), ad); g.yuz_renk = np.vstack(C)
    return g


# ----------------------------------------------------------------------------------
# Parametre alanında delikli ızgara üçgenleme
# ----------------------------------------------------------------------------------
def _kirilmalar(a0, a1, sabit, hmax, delik_araliklari):
    """[a0,a1] aralığı için kırılma noktaları: sabit noktalar + delik hücre sınırları,
    delik hücresi içinde kırılma yok, en büyük aralık hmax."""
    pts = set([a0, a1] + [p for p in sabit if a0 <= p <= a1])
    for (c0, c1) in delik_araliklari:
        pts.add(c0); pts.add(c1)
    pts = sorted(pts)
    pts = [p for p in pts if not any(c0 + 1e-9 < p < c1 - 1e-9 for (c0, c1) in delik_araliklari)]
    out = [pts[0]]
    for p in pts[1:]:
        d = p - out[-1]
        if d < 1e-7:
            continue
        ic = any(abs(out[-1] - c0) < 1e-9 and abs(p - c1) < 1e-9 for (c0, c1) in delik_araliklari)
        n = 1 if ic else max(1, int(np.ceil(d / hmax - 1e-9)))
        a0_ = out[-1]
        for k in range(1, n + 1):
            out.append(a0_ + d * k / n)
    return np.array(out)


def izgara(sb, zb, delikler, kapali=False, nseg=32):
    """sb, zb: kırılma dizileri. delikler: [(sc, zc, r)] ve her deliğin hücresi
    [sc-h, sc+h]x[zc-h, zc+h] tam olarak bir ızgara hücresidir (h = hücre yarı boyu).
    Döner: P (N,2) parametre noktaları, T (M,3) CCW üçgenler, halkalar [indeks listesi],
    grid indeks fonksiyonu gi(i, j)."""
    ns, nz = len(sb), len(zb)
    ns_eff = ns - 1 if kapali else ns
    P = [(sb[i], zb[j]) for j in range(nz) for i in range(ns_eff)]

    def gi(i, j):
        if kapali:
            i = i % ns_eff
        return j * ns_eff + i

    hucre_delik = {}
    for (sc, zc, r) in delikler:
        # hücre: sb[i0] < sc < sb[i0+1]
        i0 = np.searchsorted(sb, sc) - 1
        j0 = np.searchsorted(zb, zc) - 1
        hucre_delik[(i0, j0)] = (sc, zc, r)
    T = []; halkalar = []
    for j in range(nz - 1):
        for i in range(ns - 1):
            a, b, c, d = gi(i, j), gi(i + 1, j), gi(i + 1, j + 1), gi(i, j + 1)
            if (i, j) not in hucre_delik:
                T += [(a, b, c), (a, c, d)]
                continue
            sc, zc, r = hucre_delik[(i, j)]
            # köşeler açılarına göre: a(-135), b(-45), c(45), d(135)
            th = np.deg2rad(-135) + 2 * np.pi * np.arange(nseg) / nseg
            base = len(P)
            P += [(sc + r * np.cos(t), zc + r * np.sin(t)) for t in th]
            ring = [base + k for k in range(nseg)]
            halkalar.append(ring)
            q = nseg // 4
            kos = [a, b, c, d]
            for side in range(4):
                k0 = kos[side]; k1 = kos[(side + 1) % 4]
                arc = [ring[(side * q + m) % nseg] for m in range(q + 1)]
                mid = arc[q // 2]
                # k0 -> k1 kenarı, yay arc[0] (k0 açısında) -> arc[q] (k1 açısında)
                T.append((k0, k1, mid))
                for m in range(q // 2):
                    T.append((k0, arc[m + 1], arc[m]))
                for m in range(q // 2, q):
                    T.append((k1, arc[m + 1], arc[m]))
    return np.array(P), np.array(T), halkalar, gi, ns_eff


def kalin_sac(profil, S, sb_sabit, z0, z1, zb_sabit, t, delikler, kapali, hs=8.0, hz=20.0,
              ad="", renk=(0.72, 0.75, 0.78), nseg=32):
    """profil(s) -> (p_dis(2,), n_dis(2,)) : s yay uzunluğu (dış yüz), n dışa birim normal.
    İç yüz noktası p_dis - t·n (düz kısımda tam; yayda yarıçap ro - t ile tam).
    delikler: [(s, z, d, h)] dış yüzde daire, h hücre yarı boyu. z ekseni uzatma ekseni."""
    s_ar = [(s - h, s + h) for (s, z, d, h) in delikler]
    z_ar = [(z - h, z + h) for (s, z, d, h) in delikler]
    sb = _kirilmalar(0.0, S, sb_sabit, hs, s_ar)
    zb = _kirilmalar(z0, z1, zb_sabit, hz, z_ar)
    P2, T2, halkalar, gi, ns_eff = izgara(sb, zb, [(s, z, d / 2) for (s, z, d, h) in delikler],
                                         kapali, nseg)
    n = len(P2)
    pd = np.zeros((n, 3)); pi = np.zeros((n, 3))
    for k, (s, z) in enumerate(P2):
        p, nn = profil(s)
        pd[k] = (p[0], p[1], z)
        pi[k] = (p[0] - t * nn[0], p[1] - t * nn[1], z)
    V = np.vstack([pd, pi])
    tris = [T2, T2[:, ::-1] + n]  # dış: CCW(s,z) dışa bakar (s CCW dolaşınca); iç ters
    istek = []
    # z uç kapakları
    ek = []
    for j, isaret in ((0, -1.0), (len(zb) - 1, 1.0)):
        rng = range(len(sb) - 1)
        for i in rng:
            a, b = gi(i, j), gi(i + 1, j)
            ek.append(((a, b, b + n), (0, 0, isaret)))
            ek.append(((a, b + n, a + n), (0, 0, isaret)))
    # açık profil uçları (s = 0 ve s = S)
    if not kapali:
        for i_, isaret in ((0, -1.0), (len(sb) - 1, 1.0)):
            s = sb[i_]
            p, nn = profil(s)
            p2, _ = profil(min(max(s - isaret * 1e-3, 0), S))
            tan = (np.array(p) - np.array(p2))
            tan = np.array([tan[0], tan[1], 0.0]); tan /= np.linalg.norm(tan)
            for j in range(len(zb) - 1):
                a, d_ = gi(i_, j), gi(i_, j + 1)
                ek.append(((a, d_, d_ + n), tuple(tan)))
                ek.append(((a, d_ + n, a + n), tuple(tan)))
    # delik duvarları: istenen normal delik eksenine doğru
    for ring in halkalar:
        c = V[ring].mean(0)
        for k in range(len(ring)):
            a, b = ring[k], ring[(k + 1) % len(ring)]
            m = (V[a] + V[b] + V[a + n] + V[b + n]) / 4
            for tri in ((a, b, b + n), (a, b + n, a + n)):
                # eksene doğru: c'nin dış/iç ortası
                ci = (V[ring].mean(0) + V[[r + n for r in ring]].mean(0)) / 2
                dv = ci - m
                # eksen yönü (dış merkez - iç merkez) bileşenini çıkar
                ax_ = V[ring].mean(0) - V[[r + n for r in ring]].mean(0)
                ax_ /= np.linalg.norm(ax_)
                dv = dv - np.dot(dv, ax_) * ax_
                ek.append((tri, tuple(dv)))
    T_ek = np.array([e[0] for e in ek]); N_ist = np.array([e[1] for e in ek], float)
    p = V[T_ek]; nrm = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    ters = (nrm * N_ist).sum(1) < 0
    T_ek[ters] = T_ek[ters][:, ::-1]
    T = np.vstack(tris + [T_ek])
    a = Ag(V, T, ad, renk)
    # dejenere üçgenleri at (iç köşe yarıçapı 0 vb.)
    pp = a.V[a.T]; ar = np.linalg.norm(np.cross(pp[:, 1] - pp[:, 0], pp[:, 2] - pp[:, 0]), axis=1)
    a.T = a.T[ar > 1e-9]
    # dış yüz yönünü doğrula: hacim pozitif olmalı
    if hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


# ----------------------------------------------------------------------------------
# Profil üreticileri (dış yüz, s yay uzunluğu, CCW)
# ----------------------------------------------------------------------------------
def kare_profil(b, ro, cx=0.0, cy=0.0, nyay=6):
    """Köşe radyüslü kare, dış ölçü b. s=0: alt yüz (-y) düz kısmının başı (x = -b/2+ro).
    Döner: profil(s), S, sabit kırılmalar, yüz merkez s değerleri {'-y','+x','+y','-x'}."""
    f = b - 2 * ro; a = np.pi / 2 * ro; S = 4 * (f + a)
    h = b / 2
    # segmentler: düz(-y), yay(+x,-y köşe), düz(+x), yay, düz(+y), yay, düz(-x), yay
    duz = [((-h + ro, -h), (1, 0), (0, -1)), ((h, -h + ro), (0, 1), (1, 0)),
           ((h - ro, h), (-1, 0), (0, 1)), ((-h, h - ro), (0, -1), (-1, 0))]
    kose_m = [(h - ro, -h + ro), (h - ro, h - ro), (-h + ro, h - ro), (-h + ro, -h + ro)]
    kose_a0 = [-np.pi / 2, 0, np.pi / 2, np.pi]

    def profil(s):
        s = s % S if s < S - 1e-9 else S - 1e-12 if s > S else s
        k = int(s // (f + a)); k = min(k, 3); u = s - k * (f + a)
        if u <= f:
            p0, d, nn = duz[k]
            return (np.array([cx + p0[0] + d[0] * u, cy + p0[1] + d[1] * u]), np.array(nn, float))
        ang = kose_a0[k] + (u - f) / ro
        m = kose_m[k]
        nn = np.array([np.cos(ang), np.sin(ang)])
        return (np.array([cx + m[0] + ro * nn[0], cy + m[1] + ro * nn[1]]), nn)
    sabit = []
    for k in range(4):
        s0 = k * (f + a)
        sabit += [s0, s0 + f] + [s0 + f + a * q / nyay for q in range(1, nyay)]
    yuz = {"-y": f / 2, "+x": (f + a) + f / 2, "+y": 2 * (f + a) + f / 2, "-x": 3 * (f + a) + f / 2}
    return profil, S, sabit, yuz


def L_profil(a_bacak, t, ri, nyay=6):
    """90° L profil, köşe dış (0,0)'da değil: dış yüzler x=0 (bacak y boyunca) ve y=0
    (bacak x boyunca) düzlemlerinde, malzeme x>0,y>0... Burada 'dış yüz' = köşenin
    dış tarafı (x = 0 ve y = 0 düzlemleri), iç yüz t içeride. Dış köşe radyüsü ro = ri + t.
    s=0: (0, a) ucunda, aşağı iner, köşeyi döner, (a, 0) ucunda biter.
    Döner profil(s), S, sabit, normal dış köşeden dışarı (−x / −y)."""
    ro = ri + t
    f = a_bacak - ro; ay = np.pi / 2 * ro; S = 2 * f + ay

    def profil(s):
        if s <= f:
            return np.array([0.0, a_bacak - s]), np.array([-1.0, 0.0])
        if s <= f + ay:
            ang = np.pi + (s - f) / ro  # pi -> 3pi/2
            nn = np.array([np.cos(ang), np.sin(ang)])
            return np.array([ro + ro * nn[0], ro + ro * nn[1]]), nn
        u = s - f - ay
        return np.array([ro + u, 0.0]), np.array([0.0, -1.0])
    sabit = [0, f, f + ay, S] + [f + ay * q / nyay for q in range(1, nyay)]
    return profil, S, sabit


def duz_profil(L):
    """Düz plaka: s boyunca x, dış normal -y (kalınlık +y yönüne; s CCW kuralı). Çağıran döndürür."""
    def profil(s):
        return np.array([s, 0.0]), np.array([0.0, -1.0])
    return profil, L, [0, L]


def plaka(Lx, Ly, t, delikler=(), hs=10.0, hz=10.0, ad="", renk=(0.72, 0.75, 0.78)):
    """x-y düzleminde plaka: x∈[0,Lx], y∈[0,Ly], z∈[0,t]. delikler [(x, y, d, h)]."""
    pr, S, sab = duz_profil(Lx)
    a = kalin_sac(pr, S, sab, 0.0, Ly, [], t, [(x, y, d, h) for (x, y, d, h) in delikler], False,
                  hs, hz, ad, renk)
    # kalin_sac: (s, ., z) -> (x, y=0..t, z=y_plaka). Dönüştür: (x, yy, zz) -> (x, zz, yy) (ayna: yön çevrilir)
    V = a.V.copy(); a.V = np.column_stack([V[:, 0], V[:, 2], V[:, 1]]); a.T = a.T[:, ::-1]
    if hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


def kutu(x0, x1, y0, y1, z0, z1, h=60.0, ad="", renk=(0.8, 0.65, 0.45)):
    """Eksene paralel kutu, yüzler h ızgarasıyla bölünmüş (ressam algoritması için)."""
    return plaka(x1 - x0, y1 - y0, z1 - z0, (), h, h, ad, renk).tasi((x0, y0, z0))


def silindir(r, L, n=32, ad="", renk=(0.6, 0.6, 0.62), nz=1):
    """z ekseninde, z∈[0,L], dolu silindir."""
    th = 2 * np.pi * np.arange(n) / n
    zs = np.linspace(0, L, nz + 1)
    V = [(r * np.cos(t), r * np.sin(t), z) for z in zs for t in th]
    V += [(0, 0, 0), (0, 0, L)]
    c0, c1 = len(V) - 2, len(V) - 1
    T = []
    for j in range(nz):
        for k in range(n):
            a, b = j * n + k, j * n + (k + 1) % n
            T += [(a, b, b + n), (a, b + n, a + n)]
    for k in range(n):
        T.append((c0, (k + 1) % n, k)); T.append((c1, nz * n + k, nz * n + (k + 1) % n))
    a = Ag(V, T, ad, renk)
    if hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


def simit(R, r, n=40, m=16, ad="", renk=(0.6, 0.6, 0.62)):
    """x-y düzleminde, merkez orijin."""
    u = 2 * np.pi * np.arange(n) / n; v = 2 * np.pi * np.arange(m) / m
    V = [((R + r * np.cos(b)) * np.cos(a), (R + r * np.cos(b)) * np.sin(a), r * np.sin(b)) for a in u for b in v]
    T = []
    for i in range(n):
        for j in range(m):
            a = i * m + j; b = ((i + 1) % n) * m + j; c = ((i + 1) % n) * m + (j + 1) % m; d = i * m + (j + 1) % m
            T += [(a, b, c), (a, c, d)]
    a = Ag(V, T, ad, renk)
    if hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


# ----------------------------------------------------------------------------------
def hacim(a):
    p = a.V[a.T]
    return float(np.einsum("ij,ij->i", p[:, 0], np.cross(p[:, 1], p[:, 2])).sum() / 6.0)


def kontrol(a):
    """Su geçirmezlik: her yönlü kenar tam bir kez, tersi de tam bir kez."""
    e = np.vstack([a.T[:, [0, 1]], a.T[:, [1, 2]], a.T[:, [2, 0]]])
    from collections import Counter
    c = Counter(map(tuple, e))
    acik = sum(1 for k, v in c.items() if c.get((k[1], k[0]), 0) != v)
    cift = sum(1 for v in c.values() if v > 1)
    return {"ucgen": len(a.T), "acik_kenar": acik, "cift_kenar": cift, "manifold": acik == 0 and cift == 0}


def kaynak_vertex(a, tol=1e-6):
    """Çakışan köşeleri birleştir (silindir/plaka dikişleri)."""
    key = np.round(a.V / tol).astype(np.int64)
    _, idx, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
    b = a.kopya(); b.V = a.V[idx]; b.T = inv.reshape(-1)[a.T]
    ok = (b.T[:, 0] != b.T[:, 1]) & (b.T[:, 1] != b.T[:, 2]) & (b.T[:, 0] != b.T[:, 2])
    b.T = b.T[ok]
    if b.yuz_renk is not None:
        b.yuz_renk = b.yuz_renk[ok]
    return b


def stl_yaz(a, yol, ad=None):
    nrm = a.normaller(); p = a.V[a.T]
    with open(yol, "w") as f:
        f.write(f"solid {ad or a.ad or 'parca'}\n")
        for k in range(len(a.T)):
            n = nrm[k]
            f.write(f" facet normal {n[0]:.6e} {n[1]:.6e} {n[2]:.6e}\n  outer loop\n")
            for v in p[k]:
                f.write(f"   vertex {v[0]:.5f} {v[1]:.5f} {v[2]:.5f}\n")
            f.write("  endloop\n endfacet\n")
        f.write(f"endsolid {ad or a.ad or 'parca'}\n")


def stl_oku(yol):
    V = []
    with open(yol) as f:
        for ln in f:
            ln = ln.strip()
            if ln.startswith("vertex"):
                V.append([float(x) for x in ln.split()[1:]])
    V = np.array(V); T = np.arange(len(V)).reshape(-1, 3)
    return kaynak_vertex(Ag(V, T), 1e-4)


def kesisim_kutu(a, b, tol=0.0):
    """Sınır kutusu örtüşmesi (hızlı ön kontrol)."""
    a0, a1 = a.sinir(); b0, b1 = b.sinir()
    return bool(np.all(a0 < b1 - tol) and np.all(b0 < a1 - tol))


def icinde(a, Q):
    """Nokta ağın içinde mi (ışın atma, +x yönü). Q (k,3)."""
    p = a.V[a.T]
    out = np.zeros(len(Q), bool)
    eps = np.array([1e-7, 1.3e-6, 0.7e-6])
    for qi, q in enumerate(Q):
        q = q + eps
        v0, v1, v2 = p[:, 0], p[:, 1], p[:, 2]
        # y-z düzleminde üçgen içinde mi
        def kenar(a_, b_):
            return (b_[:, 1] - a_[:, 1]) * (q[2] - a_[:, 2]) - (b_[:, 2] - a_[:, 2]) * (q[1] - a_[:, 1])
        e0, e1, e2 = kenar(v0, v1), kenar(v1, v2), kenar(v2, v0)
        ic = ((e0 > 0) & (e1 > 0) & (e2 > 0)) | ((e0 < 0) & (e1 < 0) & (e2 < 0))
        if not ic.any():
            continue
        n = np.cross(v1 - v0, v2 - v0)
        ok = ic & (np.abs(n[:, 0]) > 1e-12)
        tpar = (np.einsum("ij,ij->i", n[ok], v0[ok]) - n[ok, 1] * q[1] - n[ok, 2] * q[2]) / n[ok, 0]
        out[qi] = (np.sum(tpar > q[0]) % 2) == 1
    return out


def girisim(a, b, n=4000, seed=1):
    """a ile b'nin ortak hacmi var mı: a'nın sınır kutusu ∩ b'nin sınır kutusu içinde rastgele
    noktalar, ikisinin de içinde olan nokta sayısı. 0 → çakışma yok (örnekleme)."""
    a0, a1 = a.sinir(); b0, b1 = b.sinir()
    lo = np.maximum(a0, b0); hi = np.minimum(a1, b1)
    if np.any(lo >= hi):
        return 0, 0.0
    rng = np.random.default_rng(seed)
    Q = lo + rng.random((n, 3)) * (hi - lo)
    ia = icinde(a, Q)
    if not ia.any():
        return 0, 0.0
    ib = icinde(b, Q[ia])
    k = int(ib.sum())
    return k, k / n * float(np.prod(hi - lo))
