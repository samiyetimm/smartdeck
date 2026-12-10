"""DD-L8 ince dış dikme konsepti — set montajı (iki ünite + EUR palet alt/üst), build123d (OpenCascade), STEP + STL.
Emre Kaya 2026-12-09. Kaynak: Kerem K-53…K-60 (K-58 iptal) (şartname v1.11 §22, arayüzler a2.5 §6), Deniz dis_dikme_fizibilite §5.
Pozlar: H1750 açık, H1000 açık, kurulum (H1750, üst palet 300 mm yukarıda iniyor), katlı (tek ünite, 3 modül).
Ölçümler: kütle/hacim (modelden), dorse zarfı (palet ayak izi dışına taşma), yük zarfı (z 0…H−20 ayak izi içi boş mu),
çakışma (OCC kesişim hacmi), katlı zarf ve modül kütleleri (≤ 25 kg).
Çalıştır (repo kökünden):
  python3 cad/montaj_DDL8.py            → ölçümler + STEP/STL + cad/cikti/DD-L8/ozet_DDL8.json
  python3 cad/montaj_DDL8.py --render   → ayrıca gölgeli render PNG'leri
web3d girişi: web3d_gruplar(poz) → ({grup: {ad: Ag}}, [palet Ag]) — cad/web3d.py --varyant DD-L8 kullanır."""
import os, sys, json, time, datetime
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
DD = os.path.join(CAD, "parcalar", "DD-L8")
sys.path.insert(0, CAD); sys.path.insert(0, DD)
import parametreler as P
from _dd import (yukle, kutu, pim, ayna_y, unite2, kutle, CIKTI, GALV, GALV_KOYU, LAMA, PIM, PED, KAVRAMA, hex2rgb,
                 lama_duzlem, Pos, Rot, Compound)
from build123d import export_step, export_stl

DD01, DD02, DD04, DD06 = (yukle(n) for n in ("SD-DD-01", "SD-DD-02", "SD-DD-04", "SD-DD-06"))
UB01, UB02, UB03, XL = (yukle(n) for n in ("SD-UB-01", "SD-UB-02", "SD-UB-03", "SD-XL"))
AHSAP, AHSAP_KOYU, TAKOZ = (0.83, 0.68, 0.47), (0.72, 0.56, 0.37), (0.76, 0.60, 0.40)
DURUM = "TASLAK v0.2 (K-62 takoz izi, K-63 rev 1 e ≤ 70, UB yatay kulak, K-64 4 kademe) · build123d STEP · E. Kaya 2026-12-10 · kontrol eden: — · denetim bekliyor"


class Ogesi:
    def __init__(self, ad, no, s, renk, grup):
        self.ad, self.no, self.s, self.renk, self.grup = ad, no, s, renk, grup


def H_renk(H):
    k = P.DD_H_RAL.get(H, P.DD_H.index(H) if H in P.DD_H else 0)
    return hex2rgb(P.RAL_HEX[k % len(P.RAL_HEX)])


# ------------------------------------------------------------------------------------------------ EUR palet (EN 13698-1)
def palet(z_ust=0.0, ad="alt"):
    L, W = P.PALET_L, P.PALET_W
    out = []
    gen = P.EP_UST_GEN; bos = (W - sum(gen)) / (len(gen) - 1); y = 0.0
    for i, g in enumerate(gen):
        out.append(Ogesi(f"{ad} palet üst tahta {i+1}", "EUR", kutu(0, L, y, y + g, z_ust - P.EP_UST_T, z_ust), AHSAP, f"palet {ad}"))
        y += g + bos
    z1 = z_ust - P.EP_UST_T
    for i, x in enumerate((0.0, (L - P.EP_ENINE_GEN) / 2, L - P.EP_ENINE_GEN)):
        out.append(Ogesi(f"{ad} palet enine tahta {i+1}", "EUR", kutu(x, x + P.EP_ENINE_GEN, 0, W, z1 - P.EP_ENINE_T, z1),
                         AHSAP_KOYU, f"palet {ad}"))
    z2 = z1 - P.EP_ENINE_T; k = 0
    for x in (0.0, (L - P.EP_TAKOZ_X) / 2, L - P.EP_TAKOZ_X):
        for y in (0.0, (W - P.EP_TAKOZ_Y) / 2, W - P.EP_TAKOZ_Y):
            k += 1
            out.append(Ogesi(f"{ad} palet takoz {k}", "EUR", kutu(x, x + P.EP_TAKOZ_X, y, y + P.EP_TAKOZ_Y, z2 - P.EP_TAKOZ_H, z2),
                             TAKOZ, f"palet {ad}"))
    z3 = z2 - P.EP_TAKOZ_H
    ys = [0.0, (W - P.EP_ALT_GEN[1]) / 2, W - P.EP_ALT_GEN[2]]
    for i, (y, g) in enumerate(zip(ys, P.EP_ALT_GEN)):
        out.append(Ogesi(f"{ad} palet alt tahta {i+1}", "EUR", kutu(0, L, y, y + g, z3 - P.EP_ALT_T, z3), AHSAP_KOYU, f"palet {ad}"))
    return out


# ------------------------------------------------------------------------------------------------ ünite (açık)
def kose(H, B=False, kavrama="acik"):
    """Köşe A (y=0) parçaları; B=True → y=400 aynası (sağ/sol el)."""
    c = "B" if B else "A"
    tx, ty = P.DD_TOPUK
    o = [Ogesi(f"SD-DD-01-{c} alt dikme", f"SD-DD-01-{c}", DD01.parca(), GALV, "dikme"),
         Ogesi(f"SD-DD-02-{c} üst dikme", f"SD-DD-02-{c}", DD02.parca(), GALV, "dikme"),
         Ogesi(f"SD-DD-04-{c} bilezik+ped", f"SD-DD-04-{c}", DD04.parca(H), PED, "bilezik")]
    if P.DD_KAVRAMA_VAR:
        o.append(Ogesi(f"SD-DD-06 kavrama {c}", "SD-DD-06", DD06.parca(kavrama), KAVRAMA, "kavrama"))
    pm = []
    for z in P.DD_EK_PIM_Z:   # orta ek
        pm.append(("ek S", pim((tx, P.DD_EK_PIM_Y, z), "x", 8.0, -1), PIM))
        pm.append(("ek L", pim((P.DD_EK_PIM_X, ty, z), "y", 8.0, -1), PIM))
    for dz in P.DD_BLZ_PIM_DZ:   # bilezik (renk kodlu kademe)
        pm.append((f"bilezik z{H - dz:g}", pim((P.DD_BLZ_DIS[0], P.DD_BLZ_PIM_Y, H - dz), "x", 14.5, -1), H_renk(H)))
        pm.append((f"bilezik L z{H - dz:g}", pim((P.DD_BLZ_PIM_X, P.DD_TOPUK[1], H - dz), "y", 10.0, -1), H_renk(H)))
    zu = H - P.DD_DUGUM_UST_DZ      # K-60: üst düğüm H ile hareket eder (kısa: bilezik dili, uzun: UB-02)
    for z in (P.DD_DUGUM_ALT_Z, zu):   # X düğümleri
        pm.append((f"X kısa z{z:g}", pim((P.DD_LAMA_KISA[0], P.DD_DUGUM["kisa"], z), "x", 7.0, -1), PIM))
        pm.append((f"X uzun z{z:g}", pim((P.DD_DUGUM["uzun"], P.DD_LAMA_UZUN[0], z), "y", 7.0, -1), PIM))
    # v0.2 (İ-37 b): UB yatay kulak pimleri (bindirme t4 + dil/kulak t4), z H − 29,5
    pm.append(("UB-01 kulak", pim((P.DD_P_KISA[0] - 4.0, P.DD_UB_KULAK_S["UB-01"], H - P.DD_UB_KULAK_DZ), "x", 8.0, -1), PIM))
    pm.append(("UB-02 kulak", pim((P.DD_UB_KULAK_S["UB-02"], P.DD_P_UZUN[0] - 4.0, H - P.DD_UB_KULAK_DZ), "y", 8.0, -1), PIM))
    for i, (ad, s, r) in enumerate(pm):
        o.append(Ogesi(f"SD-PM-11 {c} {ad}", "SD-PM-11", s, r, "pim"))
    if B:
        for e in o:
            e.s = ayna_y(e.s)
    return o


def x_takimi(taraf, H=1750.0):
    """4 yarım lama + düğüm plakası + 8 pim (4 orta); taraf 'kisa' (x≈−8) | 'uzun' (y≈−6)."""
    no = "SD-XL-01" if taraf == "kisa" else "SD-XL-02"
    o = []
    m, dug, r = XL.geometri(taraf, H)
    for i in range(4):
        l, L = XL.yarim_lama(taraf, i, H)
        o.append(Ogesi(f"{no} {taraf} X yarım {i+1}", no, l, LAMA, "X lama"))
        u = (dug[i] - m) / np.linalg.norm(dug[i] - m); p = m + r * u
        if taraf == "uzun":
            s = pim((p[0], P.DD_LAMA_UZUN[0], p[1]), "y", 7.0, -1)
        else:
            s = pim((P.DD_LAMA_KISA[0], p[0], p[1]), "x", 7.0, -1)
        o.append(Ogesi(f"SD-PM-11 X orta {taraf} {i+1}", "SD-PM-11", s, PIM, "pim"))
    o.append(Ogesi(f"SD-XL-03 düğüm plakası {taraf} (H{H:g} takımı)", "SD-XL-03", XL.plaka(taraf, H), H_renk(H), "X lama"))
    return o


def unite(H, kavrama="acik"):
    """Ünite 1: 2 köşe + UB-01 + kısa X + uzun kenar (y=0) UB-02 ×1 (A) + UB-02 (B tarafı, y=800) + UB-03 (y=0) + uzun X (y=0).
    Set = ünite 1 + ünite 2 (180°) → her uzun kenarda 2 UB-02, 1 UB-03, 1 X."""
    o = kose(H, False, kavrama) + kose(H, True, kavrama)
    o.append(Ogesi("SD-UB-01 kısa uç üst kirişi", "SD-UB-01", UB01.parca(H), GALV, "üst bağ"))
    o.append(Ogesi("SD-UB-02 basma çubuğu A", "SD-UB-02", UB02.parca(H), GALV, "üst bağ"))
    o.append(Ogesi("SD-UB-02 basma çubuğu B", "SD-UB-02", ayna_y(UB02.parca(H)), GALV, "üst bağ"))
    o.append(Ogesi("SD-UB-03 basma çubuğu orta eki", "SD-UB-03", UB03.parca(H), GALV_KOYU, "üst bağ"))
    for i, x in enumerate(P.DD_UB03_PIM_X):
        o.append(Ogesi(f"SD-PM-11 UB-03 {i+1}", "SD-PM-11", pim((x, 15.0, H - P.DD_UB_Z1 + P.DD_UB03[1]), "z", 8.0, 1), PIM, "pim"))
    o += x_takimi("kisa", H) + x_takimi("uzun", H)
    return o


def set_montaj(H, kavrama="acik"):
    u1 = unite(H, kavrama)
    u2 = [Ogesi(e.ad + " (ü2)", e.no, unite2(e.s), e.renk, e.grup) for e in u1]
    for e in u1:
        e.ad += " (ü1)"
    return u1, u2


# ------------------------------------------------------------------------------------------------ katlı (tek ünite, 3 modül)
def _yerlestir(s, rot_z=0.0, d=(0, 0, 0), merkez=(0, 0, 0)):
    s = Pos(*merkez) * (Rot(0, 0, rot_z) * (Pos(-merkez[0], -merkez[1], -merkez[2]) * s))
    return Pos(*d) * s


def _koy(s, nokta, rot=None):
    """s'yi (isteğe bağlı döndürüp) sınır kutusu alt köşesi `nokta`ya gelecek şekilde taşı."""
    if rot is not None:
        s = Rot(*rot) * s
    b = s.bounding_box()
    return Pos(nokta[0] - b.min.X, nokta[1] - b.min.Y, nokta[2] - b.min.Z) * s


def katli():
    """Tek ünite katlı = 3 elle taşınan modül (ek pimleri ve bilezik pimleri sökülür):
    M1 köşe A dikmesi: alt dikme yerinde, üst dikme alt dikmenin cebine iç içe (11/11 mm kaydırma: kök radyüsü r10'u aşar),
       zemine iner (z −144); M2 köşe B dikmesi (ayna parça) aynı şekilde, 180° çevrilip M1'in alt dil ucuna (x > 380)
       ve uzun dil düzleminin dışına (topuk 400, −28,5) yerleşir; M3 demet (2 bilezik+ped, UB-01, 2 UB-02, UB-03, 2 kavrama,
       4 kısa + 4 uzun yarım lama, 2 düğüm plakası) M1 alt dilinin önündeki boş cepte (x 100…365, y 15…165).
    Uzun kenar X'i sette 2 takım → ünite başına 1 takım sayılır. Pimler ayrı torbada (kütle ünite toplamında)."""
    tx, ty = P.DD_TOPUK
    dz = P.DD_ZEMIN - P.DD_EK_Z0
    m1 = [("SD-DD-01-A alt dikme", "SD-DD-01-A", DD01.parca(), GALV),
          ("SD-DD-02-A üst dikme (iç içe)", "SD-DD-02-A", Pos(11.0, 11.0, dz) * DD02.parca(), GALV)]
    # M2: köşe B parçaları (y=400 aynası) → 180° → topuk (389, −29)
    X2, Y2 = 401.0, -28.5   # M3 demet cebi x 100…365 korunur (v0.1 değeri)   # iç içe üst dikme S-levhası x > 380 ve L-levhası y < −9 olmalı
    m2 = []
    for a, n, s_, r in m1:
        s2 = Rot(0, 0, 180) * ayna_y(s_)                  # topuk A (−11,−9) → B ayna (−11, 809) → 180° (11, −809)
        m2.append((a.replace("-A", "-B"), n.replace("-A", "-B"), Pos(X2 - 11.0, Y2 + 809.0, 0) * s2, r))
    # (topuk 180° sonrası (11, −809); hedef (X2, Y2): Δ = (X2 − 11, Y2 + 809))
    m3 = []; z0 = P.DD_ZEMIN; y0 = 15.0
    x = 100.0
    for taraf, no, (gen, t) in (("kisa", "SD-XL-01", P.DD_XL_KISA), ("uzun", "SD-XL-02", P.DD_XL_UZUN)):
        _, L = XL.yarim_lama(taraf, 0)
        for i in range(4):
            s_ = lama_duzlem((y0 + gen / 2, z0 + gen / 2), (y0 + gen / 2, z0 + gen / 2 + L), gen, t, "yz", (x, x + t),
                             delikler_s=(0.0, L))
            m3.append((f"{no} yarım lama", no, s_, LAMA)); x += t + 0.5
    x += 1.0
    for i in range(2):
        m3.append(("SD-XL-03 düğüm plakası", "SD-XL-03", _koy(Rot(0, 90, 0) * (Rot(0, 0, 90) * XL.plaka_yerel()[0]), (x, y0, 600.0)), GALV_KOYU))
        x += P.DD_XL03_T + 0.5
    x = 145.0
    s_ = _koy(UB01.parca(1000.0), (x, y0, z0), (-90, 0, 0)); m3.append(("SD-UB-01 kısa uç üst kirişi", "SD-UB-01", s_, GALV))
    x = s_.bounding_box().max.X + 2.0
    for i in range(2):
        s_ = _koy(UB02.parca(1000.0), (x, y0 + i * 45.0, z0), (0, 90, 0)); m3.append(("SD-UB-02 basma çubuğu yarımı", "SD-UB-02", s_, GALV))
    xb = max(e[2].bounding_box().max.X for e in m3[-2:]) + 2.0
    m3.append(("SD-UB-03 orta ek", "SD-UB-03", _koy(UB03.parca(1000.0), (xb - 6.0, y0 + 95.0, z0), (0, 90, 0)), GALV_KOYU))
    # v0.2: bilezik (ped kulaklı, 157 × 154) demetin içindeki boşluklara (12-10 ızgara araması, çakışmasız ilk konum)
    for p_ in ((89.0, -29.5, 756.0), (129.0, -29.5, 256.0)):
        m3.append(("SD-DD-04 bilezik+ped", "SD-DD-04", _koy(DD04.parca(1000.0), p_), PED))
    for i in range(2 if P.DD_KAVRAMA_VAR else 0):
        m3.append(("SD-DD-06 kavrama", "SD-DD-06", _koy(DD06.parca(), (145.0, 100.0, 620.0 + i * 45.0), (0, 0, 90)), KAVRAMA))
    out = []
    for mod, lst in (("M1", m1), ("M2", m2), ("M3", m3)):
        for a, n, s_, r in lst:
            out.append(Ogesi(f"{mod} {a}", n, s_, r, mod))
    return out


# ------------------------------------------------------------------------------------------------ ölçümler
def _bb(s):
    b = s.bounding_box(); return np.array([b.min.X, b.min.Y, b.min.Z]), np.array([b.max.X, b.max.Y, b.max.Z])


def _kesisir(a, b, tol=0.05):
    la, ha = a; lb, hb = b
    return np.all(la < hb - tol) and np.all(lb < ha - tol)


def cakisma(ogeler, esik=1.0):
    """Çift çift OCC kesişim hacmi (mm³); sınır kutusu süzgeci. Temas (0 hacim) çakışma sayılmaz."""
    bbs = [_bb(e.s) for e in ogeler]
    sonuc = []
    for i in range(len(ogeler)):
        for j in range(i + 1, len(ogeler)):
            if not _kesisir(bbs[i], bbs[j]):
                continue
            if ogeler[i].grup.startswith("palet") and ogeler[j].grup.startswith("palet"):
                continue
            try:
                v = (ogeler[i].s & ogeler[j].s).volume
            except Exception as ex:   # noqa
                v = -1
            if v > esik or v < 0:
                sonuc.append({"a": ogeler[i].ad, "b": ogeler[j].ad, "hacim_mm3": round(v, 1)})
    return sonuc


def zarf(ogeler):
    lo = np.min([_bb(e.s)[0] for e in ogeler], 0); hi = np.max([_bb(e.s)[1] for e in ogeler], 0)
    dx = max(-lo[0], hi[0] - P.PALET_L); dy = max(-lo[1], hi[1] - P.PALET_W)
    return {"min": [round(float(x), 1) for x in lo], "max": [round(float(x), 1) for x in hi],
            "uc_tasma_x_mm": round(float(dx), 1), "yan_tasma_y_mm": round(float(dy), 1),
            "dorse_boy_11_sira_mm": round(11 * (P.PALET_L + 2 * dx), 0), "dorse_boy_sinir_mm": 13620,
            "dorse_en_3_sira_mm": round(3 * (P.PALET_W + 2 * dy), 0), "dorse_en_sinir_mm": 2480,
            "x_tasarim_14": bool(dx <= 14.0), "y_tasarim_9": bool(dy <= 9.0), "x_tasarim_16": bool(dx <= 16.0), "y_tasarim_11": bool(dy <= 11.0), "x_mutlak_19": bool(dx <= 19.0),
            "y_mutlak_13": bool(dy <= 13.0)}


def yuk_zarfi(ogeler, H):
    """Palet ayak izi içinde z 0…H−20 boş mu (§21/§22): kesişen parça listesi."""
    kutu_ = kutu(0, P.PALET_L, 0, P.PALET_W, 0.0, H - 20.0)
    kb = _bb(kutu_)
    ihlal = []
    for e in ogeler:
        if e.grup.startswith("palet"):
            continue
        if not _kesisir(_bb(e.s), kb, 0.0):
            continue
        v = (e.s & kutu_).volume
        if v > 0.01:
            ihlal.append({"parca": e.ad, "hacim_mm3": round(v, 2)})
    return ihlal


def acik_kontrol(ogeler):
    """K-62: çatal açıklıklarının önü (palet dışı 40 mm derinlik + palet içi) boş mu; kısa uçlar x −40…+145 ve 1055…1240, uzun kenarlar y −40…+100 ve 700…840."""
    kutular = []
    z0, z1 = P.DD_ACIKLIK_Z_KISA
    for (a, b) in P.DD_ACIKLIK_KISA:
        kutular += [("kısa uç x=0", kutu(-40, 145, a, b, z0, z1)), ("kısa uç x=1200", kutu(1055, 1240, a, b, z0, z1))]
    z0, z1 = P.DD_ACIKLIK_Z_UZUN
    for (a, b) in P.DD_ACIKLIK_UZUN:
        kutular += [("uzun kenar y=0", kutu(a, b, -40, 100, z0, z1)), ("uzun kenar y=800", kutu(a, b, 700, 840, z0, z1))]
    ihlal = []
    for ad, K in kutular:
        kb = _bb(K)
        for e in ogeler:
            if e.grup.startswith("palet") or not _kesisir(_bb(e.s), kb, 0.0):
                continue
            v = (e.s & K).volume
            if v > 0.01:
                ihlal.append({"aciklik": ad, "parca": e.ad, "hacim_mm3": round(v, 1)})
    return ihlal


def kutle_tablosu(ogeler):
    t = {}
    for e in ogeler:
        t.setdefault(e.no, [0, 0.0]); t[e.no][0] += 1; t[e.no][1] += kutle(e.s)
    return {k: {"adet": v[0], "kg": round(v[1], 3)} for k, v in sorted(t.items())}


# ------------------------------------------------------------------------------------------------ dışa aktarım
def step_yaz(ogeler, yol):
    ch = []
    for e in ogeler:
        s = e.s
        try:
            s.label = e.ad
        except Exception:
            pass
        ch.append(s)
    export_step(Compound(children=ch), yol)


def ag(e, tol=0.4):
    import ag as AG
    V, T = e.s.tessellate(tol, 0.35)
    V = np.array([[v.X, v.Y, v.Z] for v in V]); T = np.array(T, int)
    return AG.Ag(V, T, e.ad, e.renk)


def web3d_gruplar(poz):
    """cad/web3d.py --varyant DD-L8 için: poz 'H1750' | 'H1000' | 'katlı' → ({grup: {ad: Ag}}, [palet Ag]).
    Z ekseni: §2 koordinatı (alt palet üst yüzü 0); web3d sahnesi aynı (paket B montajı da palet üstü 0)."""
    if poz == "katlı":
        og = katli(); pal = []
    else:
        H = float(poz[1:])
        u1, u2 = set_montaj(H)
        og = u1 + u2
        pal = palet(0.0, "alt") + palet(H + P.PALET_H, "üst")
    g = {}
    for e in og:
        d = g.setdefault(e.grup + (" (ü2)" if e.ad.endswith("(ü2)") else ""), {})
        ad, k = e.ad, 1
        while ad in d:
            k += 1; ad = f"{e.ad} #{k}"
        d[ad] = ag(e)
    return g, [ag(e) for e in pal]


def main(render=False):
    t0 = time.time()
    oz = {"tarih": datetime.date.today().isoformat(), "durum": DURUM, "koordinat": "§2: z=0 alt palet üst yüzü, zemin −144",
          "pozlar": {}}
    for H in (1750.0, 1000.0):
        u1, u2 = set_montaj(H)
        og = u1 + u2
        pal = palet(0.0, "alt") + palet(H + P.PALET_H, "üst")
        d = {"zarf": zarf(og), "yuk_zarfi_ihlal": yuk_zarfi(og, H), "catal_acikligi_ihlal_K62": acik_kontrol(og)}
        d["cakisma"] = cakisma(og + pal)
        oz["pozlar"][f"H{H:g}"] = d
        print(f"H{H:g}", json.dumps(d["zarf"], ensure_ascii=False), "yük zarfı ihlal", len(d["yuk_zarfi_ihlal"]),
              "çakışma", len(d["cakisma"]), f"{time.time() - t0:.0f}s")
        for c in d["cakisma"][:20]:
            print("   ", c)
        step_yaz(og + pal, os.path.join(CIKTI, "step", f"SD-DDL8-SET_H{H:g}.step"))
        if H == 1750.0:
            oz["kutle_unite_kg"] = kutle_tablosu(u1)
            oz["unite_toplam_kg"] = round(sum(kutle(e.s) for e in u1), 2)
    # yük zarfı ve dorse zarfı her H'de (yalnız H'ye bağlı parçalar değişir)
    oz["H_taramasi"] = {}
    for H in P.DD_H:
        u1, u2 = set_montaj(H)
        z = zarf(u1 + u2); yz = yuk_zarfi(u1 + u2, H)
        oz["H_taramasi"][f"H{H:g}"] = {"uc_x": z["uc_tasma_x_mm"], "yan_y": z["yan_tasma_y_mm"], "yuk_zarfi_ihlal": len(yz),
                                       "catal_acikligi_ihlal": len(acik_kontrol(u1 + u2))}
    # kurulum: H1750, kavrama geri, üst palet 300 mm yukarıda ve 0,5 mm (oturmadan hemen önce)
    oz["kurulum"] = {}
    for ek in (300.0, 0.5):
        u1, u2 = set_montaj(1750.0)
        pal = palet(1750.0 + P.PALET_H + ek, "üst")
        c = cakisma(u1 + u2 + pal)
        oz["kurulum"][f"üst palet +{ek:g}"] = c
        print("kurulum +", ek, len(c))
    # kavrama geri çekili (ünite palete indirilirken): sürgü palete girmemeli
    u1, _ = set_montaj(1750.0, "geri")
    oz["kurulum"]["ünite iniyor, kavrama geri"] = cakisma(u1 + palet(0.0, "alt"))
    # katlı
    k = katli()
    lo = np.min([_bb(e.s)[0] for e in k], 0); hi = np.max([_bb(e.s)[1] for e in k], 0); d3 = hi - lo
    mods = {}
    for e in k:
        mods.setdefault(e.grup, 0.0); mods[e.grup] += kutle(e.s)
    mz = {}
    for m in ("M1", "M2", "M3"):
        e_ = [e for e in k if e.grup == m]
        l_ = np.min([_bb(e.s)[0] for e in e_], 0); h_ = np.max([_bb(e.s)[1] for e in e_], 0)
        mz[m] = {"kg": round(mods[m], 2), "boyut_mm": [round(float(x), 1) for x in h_ - l_],
                 "en_uzun_mm": round(float((h_ - l_).max()), 1), "le_25kg": bool(mods[m] <= 25.0)}
    oz["katli"] = {"boyut_mm": [round(float(x), 1) for x in d3], "hacim_L": round(float(np.prod(d3)) / 1e6, 1),
                   "en_uzun_mm": round(float(d3.max()), 1), "moduller": mz, "cakisma": cakisma(k),
                   "toplam_kg": round(sum(mods.values()), 2)}
    print("katlı", json.dumps(oz["katli"], ensure_ascii=False))
    step_yaz(k, os.path.join(CIKTI, "step", "SD-DDL8-UNITE_katli.step"))
    # ana parçalar STEP + STL
    parcalar = {"SD-DD-01-A": DD01.parca(), "SD-DD-02-A": DD02.parca(), "SD-DD-04-A_H1750": DD04.parca(1750.0),
                "SD-UB-01_H1750": UB01.parca(1750.0), "SD-UB-02_H1750": UB02.parca(1750.0),
                "SD-UB-03_H1750": UB03.parca(1750.0), "SD-XL-01": XL.yarim_lama("kisa", 0)[0],
                "SD-XL-02": XL.yarim_lama("uzun", 0)[0], "SD-XL-03": XL.plaka_yerel()[0]}
    oz["X_takim_tablosu"] = XL.takim_tablosu()
    oz["parcalar"] = {}
    for n, s in parcalar.items():
        export_step(s, os.path.join(CIKTI, "step", n + ".step"))
        export_stl(s, os.path.join(CIKTI, "stl", n + ".stl"))
        lo_, hi_ = _bb(s)
        oz["parcalar"][n] = {"kg": round(kutle(s), 3), "hacim_cm3": round(s.volume / 1e3, 1),
                             "sinir_kutusu_mm": [round(float(x), 1) for x in hi_ - lo_], "gecerli": bool(s.is_valid)}
    json.dump(oz, open(os.path.join(CIKTI, "ozet_DDL8.json"), "w"), ensure_ascii=False, indent=1)
    print("ünite", oz["unite_toplam_kg"], "kg", f"{time.time() - t0:.0f}s")
    if render:
        renderler()
    return oz


# ------------------------------------------------------------------------------------------------ render
def renderler():
    import render as RN
    alt = "DD-L8 ince dış dikme · " + DURUM + " · ölçek çubuğu 500 mm"
    u1, u2 = set_montaj(1750.0)
    pal = palet(0.0, "alt") + palet(1750.0 + P.PALET_H, "üst")
    A = [ag(e) for e in u1 + u2]; Pp = [ag(e) for e in pal]
    RN.sahne(Pp + A, os.path.join(CIKTI, "SD-DDL8_H1750_izometrik.png"), elev=20, azim=-55,
             baslik="SmartDeck DD-L8 v0.2 — set açık en yüksek H1750 (iki ünite + EUR palet alt/üst) — TASLAK",
             alt_yazi=alt, dpi=150,
             etiketler=[("SD-DD-01/02 dikme kaynaklı L80×80×8 (K-59)", (-11, -10, 1300), (-20, 20)),
                        ("SD-DD-04 bilezik + ped + kulaklar (H1750, renk kodlu pim)", (-14, 40, 1650), (-20, 40)),
                        ("SD-XL-02 uzun kenar X (H1750 takımı: 4 yarım lama + SD-XL-03)", (600, -9, 852), (10, -60)),
                        ("SD-XL-01 kısa uç X", (-10, 400, 500), (-80, -20)),
                        ("SD-UB-02 basma çubuğu L60×40×4", (400, -5, 1700), (20, 40)),
                        ("orta ek z 680…800 (sökülür)", (-11, -10, 740), (-30, -10))],
             olcek=((0, -150, -144), 500.0, "x", "500 mm"))
    u1b, u2b = set_montaj(1000.0)
    pal = palet(0.0, "alt") + palet(1000.0 + P.PALET_H, "üst")
    RN.sahne([ag(e) for e in pal] + [ag(e) for e in u1b + u2b], os.path.join(CIKTI, "SD-DDL8_H1000.png"), elev=20, azim=-55,
             baslik="SmartDeck DD-L8 v0.2 — set açık en alçak H1000 (H1000 X takımı, bilezik + üst bağlar + X üst düğümleri aşağıda) — TASLAK",
             alt_yazi=alt, dpi=130, olcek=((0, -150, -144), 500.0, "x", "500 mm"))
    # yakın plan: parçalar kesit kutusuyla gerçekten kesilir (kesit yüzleri kapalı), köşe A dışından bakış
    from _dd import kutu as _kutu
    def _kes(ogeler, lo, hi, tol=0.15):
        K = _kutu(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2]); out = []
        for e in ogeler:
            b0, b1 = _bb(e.s)
            if np.any(b1 < np.array(lo)) or np.any(b0 > np.array(hi)):
                continue
            k_ = e.s & K
            if k_.volume > 1.0:
                out.append(ag(Ogesi(e.ad, e.no, k_, e.renk, e.grup), tol))
        return out
    u1, u2 = set_montaj(1750.0)
    yak = [e for e in u1]
    up = palet(1750.0 + P.PALET_H, "üst")
    lo, hi = (-40, -40, 1520), (230, 230, 1830)
    RN.sahne(_kes(yak, lo, hi) + _kes(up, (0, 0, 1750), (230, 230, 1800)), os.path.join(CIKTI, "SD-DDL8_detay_bilezik.png"),
             elev=22, azim=-135, sinir=(lo, hi),
             baslik="Detay: köşe A tepe (H1750) — bilezik SD-DD-04: kısa uç X dili (düğüm y 84) + uzun kenar ped kulağı (düğüm x 82), UB-01/02 yatay pimli kulak z H−29,5 — TASLAK",
             alt_yazi=alt.replace("500 mm", "50 mm") + " · kesit kutusu x,y ≤ 230, z 1520…1830",
             etiketler=[("üst palet köşesi pedin üstünde (z = H)", (100, 60, 1790), (40, 40)),
                        ("bilezik dış duvar t3, 2×Ø10 gömme pim adım 125", (-14.5, 40, 1590), (-60, 25)),
                        ("uzun kenar X üst düğümü ped kulağında (x 82, z H−45)", (82, -9, 1705), (40, -50)),
                        ("UB-02 bindirme t4 + yatay pim (x 128, z H−29,5)", (128, -10, 1720.5), (40, 10)),
                        ("kısa uç X üst düğümü bilezik dilinde (y 84, z H−45)", (-10, 84, 1705), (-40, -30)),
                        ("UB-01 bindirme t4 + yatay pim (y 130, z H−29,5)", (-11, 130, 1720.5), (-40, 40)),
                        ("gövde yarığı H−85 üstü (kısa uç lama geçişi)", (-8.5, 73, 1680), (-50, -70))],
             olcek=((60, -40, 1525), 50.0, "x", "50 mm"))
    lo, hi = (-40, -40, -150), (420, 200, 120)
    RN.sahne(_kes(yak, lo, hi) + _kes(palet(0.0, "alt"), (0, 0, -150), (420, 200, 0)), os.path.join(CIKTI, "SD-DDL8_detay_ayak.png"),
             elev=18, azim=-120, sinir=(lo, hi),
             baslik="Detay: köşe A ayak — alt X düğüm dilleri yalnız köşe takozu izinde (K-62), düğüm z −25 (kısa y 84, uzun x 82; K-63 rev 1), çatal açıklıkları açık — TASLAK",
             alt_yazi=alt.replace("500 mm", "100 mm") + " · palet kesitli (x ≤ 420, y ≤ 200) · kavrama/ankraj YOK (K-65, açık)",
             etiketler=[("uzun kenar alt dili t4 x 69…105 (takoz x ≤ 145)", (100, -4, -60), (40, -40)),
                        ("uzun kenar açıklığı x 145…527,5, z −122…−22 AÇIK", (330, 0, -80), (30, 110)),
                        ("alt X düğümü uzun (x 82, z −25)", (82, -8, -25), (60, 15)),
                        ("kısa uç alt dili t4 y 70…100 + düğüm (y 84, z −25)", (-10, 84, -25), (-30, 140)),
                        ("dikme L80×80×8 zemine basar (z −144)", (-11, -9, 60), (-60, 30))],
             olcek=((0, -40, -150), 100.0, "x", "100 mm"))
    k = katli()
    RN.sahne([ag(e) for e in k], os.path.join(CIKTI, "SD-DDL8_katli.png"), elev=22, azim=-50,
             baslik="DD-L8 v0.2 tek ünite katlı: M1/M2 dikme (alt + çevrilmiş üst), M3 demet — TASLAK", alt_yazi=alt.replace("500 mm", "200 mm"),
             olcek=((0, -80, P.DD_ZEMIN), 200.0, "x", "200 mm"))
    u1, u2 = set_montaj(1750.0)
    pal = palet(0.0, "alt") + palet(1750.0 + P.PALET_H + 300.0, "üst")
    RN.sahne([ag(e) for e in pal] + [ag(e) for e in u1 + u2], os.path.join(CIKTI, "SD-DDL8_kurulum.png"), elev=16, azim=-55,
             baslik="DD-L8 v0.2 kurulum anı: H1750, ikinci palet iniyor (ped üstünden 300 mm) — L tepeleri köşe kılavuzu — TASLAK",
             alt_yazi=alt, dpi=130, olcek=((0, -150, -144), 500.0, "x", "500 mm"))


if __name__ == "__main__":
    main("--render" in sys.argv)
