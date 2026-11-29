"""SmartDeck — numpy tabanlı 3D çerçeve çözücü (PyNite yerine).

- 12 serbestlikli Euler-Bernoulli çubuk elemanı (eksenel, iki eksende eğilme, burulma)
- Mafsal (pim) : "mafsal düğümü" ana düğümle öteleme serbestliklerini paylaşır,
  dönmeler küçük bir yayla (K_MENTESE) bağlanır  -> moment taşımaz.
- Doğrusal statik çözüm, eleman uç kuvvetleri
- Doğrusal burkulma (geometrik rijitlik matrisi Kg, genelleştirilmiş özdeğer)

Birimler: mm, N, MPa.  Doğrulama: analiz/dogrulama.py
"""
import numpy as np
from scipy import linalg

P_FY_REF = 350.0  # gergi elemanlarının "eşdeğer gerilmesi" bu akma değerine göre ölçeklenir


# ---------------------------------------------------------------- kesitler
def kare_boru(b, t, perf_d=0.0, yuz=4):
    """Kare kutu profil (köşe radyüsü ihmal). perf_d>0 ise dört yüzde aynı
    seviyede delik varsayımıyla net kesit değerleri de döner."""
    bi = b - 2 * t
    A = b * b - bi * bi
    I = (b ** 4 - bi ** 4) / 12.0
    # ince cidarlı kapalı kesit burulma sabiti (Bredt): J = 4 Am^2 t / s
    bm = b - t
    J = 4 * (bm * bm) ** 2 * t / (4 * bm)
    c = b / 2.0
    s = {"b": b, "t": t, "A": A, "Iy": I, "Iz": I, "J": J, "W": I / c,
         "kg_m": A * 7.85e-6 * 1000}
    if perf_d > 0:
        d = perf_d
        A_net = A - yuz * d * t
        # eğilme ekseni etrafında: iki flanşta d genişliğinde delik (c-t/2 mesafede),
        # (yuz=4 ise) iki gövdede de d boyunda delik. yuz=2: yalnız iki karşı yüz delikli,
        # muhafazakâr olarak delikler flanşta kabul edilir.
        dI = 2 * (d * t * (c - t / 2) ** 2 + d * t ** 3 / 12) + (2 * (t * d ** 3 / 12) if yuz == 4 else 0.0)
        s.update({"A_net": A_net, "W_net": (I - dI) / c})
    else:
        s.update({"A_net": A, "W_net": I / c})
    return s


def gergi(ad, A_eq, E_oran, WLL, kg_m, T0=0.0):
    """Yalnız çekme elemanı. A_eq: eşdeğer kesit, E_oran: etkin E / E_çelik
    (zincirde < 1), WLL: çalışma yük sınırı (N), kg_m: kütle."""
    A = A_eq * E_oran
    return {"b": 8.0, "t": 0.0, "A": A, "Iy": 1e-3, "Iz": 1e-3, "J": 1e-3, "W": 1.0,
            "A_net": A, "W_net": 1.0, "kg_m": kg_m, "WLL": WLL, "gergi": ad, "T0": T0}


# ---------------------------------------------------------------- model
class Model:
    def __init__(self, E=210000.0, Gm=80769.0, k_mentese=1.0e3):
        self.E, self.G, self.k_m = E, Gm, k_mentese
        self.dugum = []          # koordinatlar
        self.dof = []            # her düğüm için 6 dof indisi
        self.ndof = 0
        self.eleman = []         # dict(i, j, kesit, ref, ad)
        self.yay = []            # (ana, mafsal) dönme yayları
        self.mesnet = set()      # sabitlenmiş dof indisleri
        self.etiket = {}

    def dugum_ekle(self, xyz, ad=None):
        self.dugum.append(np.asarray(xyz, float))
        self.dof.append(list(range(self.ndof, self.ndof + 6)))
        self.ndof += 6
        k = len(self.dugum) - 1
        if ad:
            self.etiket[ad] = k
        return k

    def mafsal(self, ana):
        """Ana düğümle ötelemeleri paylaşan, dönmesi serbest yeni düğüm."""
        self.dugum.append(self.dugum[ana].copy())
        d = self.dof[ana][:3] + list(range(self.ndof, self.ndof + 3))
        self.ndof += 3
        self.dof.append(d)
        k = len(self.dugum) - 1
        self.yay.append((ana, k))
        return k

    def eleman_ekle(self, i, j, kesit, ref=None, ad="", grup="", cekme=False):
        """cekme=True: yalnız çekme taşıyan gergi elemanı (zincir/halat/şerit)."""
        self.eleman.append({"i": i, "j": j, "s": kesit, "ref": ref, "ad": ad, "grup": grup,
                            "cekme": cekme, "aktif": True})
        return len(self.eleman) - 1

    def cubuk(self, i, j, kesit, n=4, ad="", grup="", mafsal_i=False, mafsal_j=False, ref=None):
        """i–j arasında n alt elemana bölünmüş çubuk. Ara düğüm indislerini döner."""
        pi, pj = self.dugum[i], self.dugum[j]
        a = self.mafsal(i) if mafsal_i else i
        b = self.mafsal(j) if mafsal_j else j
        ara = [a]
        for k in range(1, n):
            ara.append(self.dugum_ekle(pi + (pj - pi) * k / n))
        ara.append(b)
        for k in range(n):
            self.eleman_ekle(ara[k], ara[k + 1], kesit, ref, ad, grup)
        return ara

    def sabitle(self, dugum, dofs=(0, 1, 2)):
        for d in dofs:
            self.mesnet.add(self.dof[dugum][d])

    # ------------------------------------------------------------ eleman
    def _T(self, e):
        pi, pj = self.dugum[e["i"]], self.dugum[e["j"]]
        v = pj - pi
        L = np.linalg.norm(v)
        x = v / L
        ref = e["ref"]
        if ref is None:
            ref = np.array([0, 0, 1.0]) if abs(x[2]) < 0.95 else np.array([1.0, 0, 0])
        y = np.cross(ref, x); y /= np.linalg.norm(y)
        z = np.cross(x, y)
        R = np.vstack([x, y, z])
        T = np.zeros((12, 12))
        for k in range(4):
            T[3 * k:3 * k + 3, 3 * k:3 * k + 3] = R
        return T, L

    def _k_yerel(self, s, L):
        E, G = self.E, self.G
        A, Iy, Iz, J = s["A"], s["Iy"], s["Iz"], s["J"]
        k = np.zeros((12, 12))
        ea = E * A / L
        k[0, 0] = k[6, 6] = ea; k[0, 6] = k[6, 0] = -ea
        gj = G * J / L
        k[3, 3] = k[9, 9] = gj; k[3, 9] = k[9, 3] = -gj
        # v–θz düzlemi (Iz)
        a = E * Iz / L ** 3
        for (r, c, val) in [(1, 1, 12), (1, 5, 6 * L), (1, 7, -12), (1, 11, 6 * L),
                            (5, 5, 4 * L * L), (5, 7, -6 * L), (5, 11, 2 * L * L),
                            (7, 7, 12), (7, 11, -6 * L), (11, 11, 4 * L * L)]:
            k[r, c] = k[c, r] = a * val
        # w–θy düzlemi (Iy)
        a = E * Iy / L ** 3
        for (r, c, val) in [(2, 2, 12), (2, 4, -6 * L), (2, 8, -12), (2, 10, -6 * L),
                            (4, 4, 4 * L * L), (4, 8, 6 * L), (4, 10, 2 * L * L),
                            (8, 8, 12), (8, 10, 6 * L), (10, 10, 4 * L * L)]:
            k[r, c] = k[c, r] = a * val
        return k

    def _kg_yerel(self, s, L, N):
        """Geometrik rijitlik (N>0 çekme). Przemieniecki tutarlı formu."""
        kg = np.zeros((12, 12))
        a = N / L
        for (r, c, val) in [(1, 1, 6 / 5), (1, 5, L / 10), (1, 7, -6 / 5), (1, 11, L / 10),
                            (5, 5, 2 * L * L / 15), (5, 7, -L / 10), (5, 11, -L * L / 30),
                            (7, 7, 6 / 5), (7, 11, -L / 10), (11, 11, 2 * L * L / 15),
                            (2, 2, 6 / 5), (2, 4, -L / 10), (2, 8, -6 / 5), (2, 10, -L / 10),
                            (4, 4, 2 * L * L / 15), (4, 8, L / 10), (4, 10, -L * L / 30),
                            (8, 8, 6 / 5), (8, 10, L / 10), (10, 10, 2 * L * L / 15)]:
            kg[r, c] = kg[c, r] = a * val
        ip = (s["Iy"] + s["Iz"]) / s["A"]
        kg[3, 3] = kg[9, 9] = a * ip; kg[3, 9] = kg[9, 3] = -a * ip
        return kg

    def _edof(self, e):
        return self.dof[e["i"]] + self.dof[e["j"]]

    def _topla(self, Nler=None):
        K = np.zeros((self.ndof, self.ndof))
        Kg = np.zeros((self.ndof, self.ndof)) if Nler is not None else None
        for n, e in enumerate(self.eleman):
            if not e["aktif"]:
                continue
            T, L = self._T(e)
            idx = self._edof(e)
            K[np.ix_(idx, idx)] += T.T @ self._k_yerel(e["s"], L) @ T
            if Nler is not None:
                Kg[np.ix_(idx, idx)] += T.T @ self._kg_yerel(e["s"], L, Nler[n]) @ T
        for (a, b) in self.yay:
            for k in range(3, 6):
                i, j = self.dof[a][k], self.dof[b][k]
                K[i, i] += self.k_m; K[j, j] += self.k_m
                K[i, j] -= self.k_m; K[j, i] -= self.k_m
        return K, Kg

    def _serbest(self):
        return np.array([d for d in range(self.ndof) if d not in self.mesnet])

    # ------------------------------------------------------------ çözüm
    def coz(self, yukler, iter_maks=20):
        """yukler: {dugum: [Fx,Fy,Fz,Mx,My,Mz]}. Sonuç dict.
        Gergi (yalnız çekme) elemanları varsa: basınca düşen gergiler devreden
        çıkarılıp yeniden çözülür; durum değişmeyene kadar (Model.aktif korunur,
        burkulma aynı aktif kümeyle hesaplanır)."""
        for e in self.eleman:
            e["aktif"] = True
        for _ in range(iter_maks):
            r = self._coz1(yukler)
            degisti = False
            for n, e in enumerate(self.eleman):
                if e["cekme"]:
                    yeni = (r["N"][n] > -1e-6) if e["aktif"] else (r["uzama"][n] > 0)
                    if yeni != e["aktif"]:
                        e["aktif"] = yeni; degisti = True
            if not degisti:
                return r
        raise RuntimeError("gergi iterasyonu yakınsamadı")

    def _coz1(self, yukler):
        F = np.zeros(self.ndof)
        for d, f in yukler.items():
            f = np.asarray(f, float)
            for k in range(len(f)):
                F[self.dof[d][k]] += f[k]
        # gergi ön gerilmesi T0: uçları birbirine çeken öz-dengeli düğüm kuvvetleri
        for e in self.eleman:
            T0 = e["s"].get("T0", 0.0)
            if e["cekme"] and e["aktif"] and T0 > 0:
                x = self.dugum[e["j"]] - self.dugum[e["i"]]; x = x / np.linalg.norm(x)
                for k in range(3):
                    F[self.dof[e["i"]][k]] += T0 * x[k]
                    F[self.dof[e["j"]][k]] -= T0 * x[k]
        K, _ = self._topla()
        fr = self._serbest()
        u = np.zeros(self.ndof)
        u[fr] = linalg.solve(K[np.ix_(fr, fr)], F[fr], assume_a="sym")
        R = K @ u - F
        uc, uz = [], []
        for e in self.eleman:
            T, L = self._T(e)
            idx = self._edof(e)
            ul = T @ u[idx]
            uz.append(ul[6] - ul[0])
            f = self._k_yerel(e["s"], L) @ ul
            uc.append(f if e["aktif"] else np.zeros(12))
        uc = np.array(uc)
        N = -uc[:, 0]  # çekme pozitif
        for n, e in enumerate(self.eleman):
            if e["cekme"] and e["aktif"]:
                N[n] += e["s"].get("T0", 0.0)
        return {"u": u, "R": R, "uc": uc, "N": N, "K": K, "uzama": np.array(uz)}

    def burkulma(self, N, mod_sayisi=3):
        """Doğrusal burkulma: (K + λ Kg) φ = 0  ->  en küçük pozitif λ."""
        K, Kg = self._topla(N)
        fr = self._serbest()
        Kf, Kgf = K[np.ix_(fr, fr)], Kg[np.ix_(fr, fr)]
        # -Kg φ = (1/λ) K φ ;  K pozitif tanımlı
        try:
            mu, vec = linalg.eigh(-Kgf, Kf)
        except linalg.LinAlgError:
            # K pozitif tanımlı değil -> mekanizma / kararsız: λ = 0
            return np.array([0.0] * mod_sayisi), [np.zeros(self.ndof)] * mod_sayisi
        pos = mu > 1e-12
        lam = 1.0 / mu[pos]
        sira = np.argsort(lam)
        lam = lam[sira][:mod_sayisi]
        modlar = []
        for k in sira[:mod_sayisi]:
            ph = np.zeros(self.ndof); ph[fr] = vec[:, pos][:, k]
            modlar.append(ph)
        return lam, modlar

    def gerilme(self, sonuc):
        """Her eleman için max(|N|/A_net + |My|/W_net + |Mz|/W_net) iki uçta."""
        out = []
        for n, e in enumerate(self.eleman):
            s, f = e["s"], sonuc["uc"][n]
            if e["cekme"]:  # gergi: SF = 2·WLL/F  (SF ≥ 2  <=>  F ≤ WLL)
                out.append(P_FY_REF * max(sonuc["N"][n], 0.0) / (2 * s["WLL"]))
                continue
            sig = 0.0
            for o in (0, 6):
                sig = max(sig, abs(f[o]) / s["A_net"] + abs(f[o + 4]) / s["W_net"]
                          + abs(f[o + 5]) / s["W_net"])
            out.append(sig)
        return np.array(out)

    def oteleme(self, u, dugum):
        return np.array([u[self.dof[dugum][k]] for k in range(3)])
