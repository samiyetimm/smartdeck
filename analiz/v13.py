"""SmartDeck — v1.3 yük durumları (docs/sartname.md §14) ve kontrolleri. Yöntem §13 (v1.2) aynen.

Yük durumları (TAHMİN kabulleri Kerem Yıldız ile ofiste kararlaştırıldı, 2026-12-01 00:3x, KARAR mesajı):
  olası (S_y ≥ 2,0; basınçlı üye α ≥ 3,0; λ_cr,sis ≥ 3,0; pim P1–P10):
    LC1, LC2, LC6 ×4, LC6D ×4, LC2u ×4 (değişmez, §5.4/§13.6)
    LC-F1   1,0 g + a_F (0,25 g) x/y ±, LC6 eksantriklikleri ×4, sway, z_G'de
    LC-F2   1,0 g + a_F2 (tepe ötelemesi 13 mm olana kadar, ≤ 0,8 g), merkezde, x/y ±
    LC-F3   1,0 g + F_D = 1,84 kN tek dikmede, z = 400 / H/2 / H, x/y ±
    LC-K1a  2,5 kN yatay, dikme z = 100 ve ≈400, x/y ±, boş ve yüklü
    LC-K1b  1,0 kN yatay, dikme tepesi ve kol ortası, x/y ±, boş ve yüklü
    LC-K2   1,5 × W tek kolda (3 takoz noktası; 1/3-1/3-1/3 ve 1/4-1/2-1/4 TAHMİN) + 0,1 g sürtünme (kol seviyesi)
    LC-K2c  1,5 × W tek ünitenin iki dikme tepesinde + W·sin3° (x) + W·sin1,5° (y)
    LC-K2b  0,6 × 1,5 × W tek dikme tepesinde
    LC-K3a  φ_K × W (φ_K = 1 + √(1 + 2h/δ_st), h = 15 mm; δ_st çelik (çerçeveden) + ahşap (el hesabı)), merkez + LC6 ×4
    LC-K4   3,7 kN tek köşe başlığında z = H + 60 (kuvvet + 60 mm kol momenti), x/y ±, boş ve yüklü (1,0 g)
    LC-K5   (= LC7b) boş, tam kurulu sistem: 1 kN kol ortası + 0,3 kN tepe; rijit cisim devrilmesi ayrıca (lc_k5)
  kaza (α ≥ 1,0, λ ≥ 1,0, pim oranı ≥ 0,5 = SF ≥ 1; W_el ile, plastik rezerv kullanılmadan — muhafazakâr):
    LC-K3b  tek kenar 50 mm düşme, kenar kütlesi m/2: elastik eşdeğer φ_b × (m/2)·g tek kenarda (uzun ya da kısa)
  bilgi (kapı değil): LC2s (2,75 g), LC-F1s (0,40 g)
Servis zarfı P8–P10 (katsayısız): LC1, LC6, LC-F1, LC-F2, LC-K1a, LC-K4 (Kerem 2026-12-01).
G-4 (c): X alt kulağı +x yüzünde → X alt ucu dikme ekseninden e_X (52 mm, Emre/Kerem) kaçık: X uç kuvvetinin
momenti dikme düğümüne eklenip yeniden çözülür (tek iterasyon, X kuvveti momentten pratikte etkilenmez).
"""
import os, sys, copy
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
import v12 as V12
from yukler import yuk_durumu, hG, kanca_kuvveti
from varyant_analiz import _uc_kuvvet, _uc_geo

# ------------------------------------------------------------------ kademe başına et kalınlığı (t_k)
# Kerem KARAR 2026-12-01: dış dikme borusu □60×2,0 sabit (SD-DK-01 çizildi); güçlendirme iç boruda (□55×t_iç).
# geometri.kesitler (cad/, Emre'nin alanı) değiştirilmeden, yalnız analiz sürecinde sarılır: tel["t_k"] = [t_dış, t_iç, ...].
# Pim kontrolleri tel["t"] (= en ince kademe) ile yapılır (muhafazakâr).
_kesitler_orj = GEO.kesitler


def _kesitler_tk(tel, pd=P.PERF_D, grup=None):
    if "t_k" not in tel:
        return _kesitler_orj(tel, pd, grup)
    out = []
    for k, tk in enumerate(tel["t_k"]):
        tt = {a: b for a, b in tel.items() if a != "t_k"}; tt["t"] = tk
        out.append(_kesitler_orj(tt, pd, grup)[k])
    return out


GEO.kesitler = _kesitler_tk
_anahtar_orj = V12._anahtar
V12._anahtar = lambda v, g: _anahtar_orj(v, g) + (tuple(v[g].get("t_k", ())), v[g].get("pim_d"), v.get("pim_kademe_d"))

KAZA_EK = tuple(x for x in os.environ.get("SMARTDECK_KAZA", "").split(",") if x)   # ör. "LC-K1b,LC-K4"
A_F = 0.25              # g, LC-F1 aparat payı (TAHMİN, Kerem §14.1)
A_F_DUY = 0.40          # g, LC-F1s
BOSLUK_F2 = 13.0        # mm, LC-F2 (Zeynep 2026-11-30)
A_F2_MAX = 0.8
F_DIREK = 1840.0        # N, LC-F3
F_K1A = 2500.0; Z_K1A = (100.0, 400.0)
F_K1B = 1000.0
PHI_K2 = 1.5; MU_K2 = 0.1
SIN_K2C_X, SIN_K2C_Y = np.sin(np.radians(3.0)), np.sin(np.radians(1.5))
PAY_K2B = 0.6
H_K3A = 15.0            # mm, v = 0,45–0,55 m/s → v²/2g (TAHMİN)
H_K3B = 50.0            # mm, tek kenar düşmesi (TAHMİN, duyarlılık 100)
F_K4 = 3700.0; DZ_K4 = 60.0
# LC-K3a/K3b tasarım bazı (Kerem KARAR 2026-12-01, geçici, Sami'ye): eşdeğer toplam statik çökme δ_eş = 5 mm (TAHMİN;
# yük (koli) esnekliği + alt tahta yerel ezilmesi, hesapla alınamıyor) -> φ_K = 3,65 (h = 15). Hesaplanan çelik + ahşap
# δ_st ayrıca raporlanır (bilg). T-14.6 düşürme testi ile doğrulanmadan onay yok; aşılırsa elastomer ped (δ ≥ 5 mm).
# K3b (tek kenar, yarım kütle, yarım mesnet) aynı δ_eş. Duyarlılık: SMARTDECK_DES = 1.107 (φ 6,3), 0.351 (φ 10,3).
DELTA_ES = float(os.environ.get("SMARTDECK_DES", 5.0))
E90_AHSAP = 300.0       # MPa, palet ahşabı lif dik E (C16–C24 arası, EN 338 E90,mean 270–370; TAHMİN)
E0_AHSAP = 11000.0      # MPa, lif yönü (C24 E0,mean; TAHMİN)


# ------------------------------------------------------------------ yardımcılar
def _ekle(F, d, vec):
    F.setdefault(d, np.zeros(6))
    vec = np.asarray(vec, float)
    F[d][:len(vec)] += vec


def tepeler(lab):
    return [lab["A1_H"], lab["B1_H"], lab["A2_H"], lab["B2_H"]]


def dikme_dugumu(m, lab, d, z):
    """d ('A1', 'B1', ...) dikmesinde z'ye en yakın düğüm (dikme elemanlarının düğümleri)."""
    x0 = m.dugum[lab[f"{d}_0"]]
    adaylar = set()
    for e in m.eleman:
        if e["ad"] == f"Dikme {d}":
            adaylar.update((e["i"], e["j"]))
    return min(adaylar, key=lambda k: abs(m.dugum[k][2] - z) + 1e3 * np.linalg.norm(m.dugum[k][:2] - x0[:2]))


def kenar_noktalari(lab, taraf):
    """Uzun kenar (taraf 0: y = c, kol1; 1: y = 800 − c, kol2) üç takoz noktası (uç, orta, uç)."""
    return ((lab["A1_H"], lab["kol1_orta"], lab["B2_H"]) if taraf == 0 else
            (lab["B1_H"], lab["kol2_orta"], lab["A2_H"]))


def unite_tepeleri(lab, u):
    return (lab[f"A{u}_H"], lab[f"B{u}_H"])


# ------------------------------------------------------------------ δ_st ve φ_K
def ahsap_delta(m_ust=P.M_UST):
    """İki palet ahşabının yük noktası doğrultusunda statik çökmesi (mm), el hesabı, TAHMİN.
    1) üst palet üst tahtaları (5 tahta, Σb = 635, t = 22) iki açıklıklı sürekli kiriş, açıklık ≈ 527 (enine tahta eksenleri):
       δ_max = wL⁴/(185EI); iş-eşdeğer ortalama ≈ 0,5·δ_max
    2) üst palet takoz + tahtalar lif dik basınç (9 takoz 145×100, toplam lif dik kalınlık 144)
    3) üst palet alt tahtası–yatay kol teması (2 × 30 × 1140, t = 22)
    4) alt palet: ayak plakası 100×80 altında üst + enine tahta (44 mm), takoz + alt tahta (100 mm) takoz alanında."""
    W = m_ust * P.G
    I = 635.0 * 22.0 ** 3 / 12
    w = W / P.PALET_L
    d1 = 0.5 * w * 527.0 ** 4 / (185 * E0_AHSAP * I)
    d2 = W / (9 * 145.0 * 100.0) * 144.0 / E90_AHSAP
    d3 = W / (2 * 30.0 * 1140.0) * 22.0 / E90_AHSAP
    d4 = (W / 4) / (100.0 * 80.0) * 44.0 / E90_AHSAP + (W / 4) / (145.0 * 100.0) * 100.0 / E90_AHSAP
    return {"ust_tahta_egilme": d1, "ust_palet_basinc": d2, "kol_temas": d3, "alt_palet_ayak": d4,
            "toplam": d1 + d2 + d3 + d4}


def delta_st_celik(m, lab, c, m_ust=P.M_UST):
    """Çelik δ_st: merkezi 1,0 g (sway yok) altında yük noktalarının iş-eşdeğer düşey çökmesi Σ F·u / Σ F (mm)."""
    F = yuk_durumu(lab, c, m=m_ust, kanca=False)
    r = m.coz(F)
    num = sum(-f[2] * -m.oteleme(r["u"], d)[2] for d, f in F.items())
    den = sum(-f[2] for f in F.values())
    return num / den


def phi_K(delta, h=H_K3A):
    return 1.0 + np.sqrt(1.0 + 2.0 * h / max(delta, 1e-6))


# ------------------------------------------------------------------ LC-F2 ivmesi
def a_F2(m, lab, c, H, m_ust=P.M_UST, yon="x"):
    """Tepe ötelemesi (yön bileşeni, en büyük tepe) BOSLUK_F2'ye ulaşana kadarki yatay ivme, ≤ 0,8 g. Doğrusal."""
    k = 0 if yon == "x" else 1
    hg = hG(H)
    r0 = m.coz(yuk_durumu(lab, c, m=m_ust, h_g=hg))
    r1 = m.coz(yuk_durumu(lab, c, m=m_ust, h_g=hg, gz=0.0, ah=1.0, yon=yon))
    u0 = max(abs(m.oteleme(r0["u"], t)[k]) for t in tepeler(lab))
    u1 = max(abs(m.oteleme(r1["u"], t)[k]) for t in tepeler(lab))
    return float(min(A_F2_MAX, max(BOSLUK_F2 - u0, 0.0) / max(u1, 1e-9))), u1


# ------------------------------------------------------------------ yük durumu listesi
def lc_listesi(m, lab, c, H, m_ust=None, aF=A_F, kapsam="tam", bilgi=True):
    """Dönüş: [(ad, F, sınıf)] ; sınıf ∈ {'olasi', 'kaza', 'bilgi'}. kapsam='tarama': azaltılmış küme."""
    mu = P.M_UST if m_ust is None else m_ust
    W = mu * P.G
    hg = hG(H); phi = V12.sway_phi(H)
    kw = {"m": mu, "h_g": hg}
    L = []
    T = True          # tam küme kurulur; kapsam='tarama' sonda TARAMA_SEC ile süzülür

    def ad(s, F, sinif="olasi"):
        L.append((s, F, sinif))
    sgn = (1, -1)
    ecc = [(sx, sy) for sx in sgn for sy in sgn] if T else [(1, 1), (-1, -1), (1, -1)]
    tag = lambda sx, sy: f"ex{'+' if sx > 0 else '-'}ey{'+' if sy > 0 else '-'}"
    # --- değişmeyenler
    ad("LC1 statik 1,0g", yuk_durumu(lab, c, sway=(phi, 1, 1), **kw))
    ad(f"LC2 dinamik {P.PHI_DIN}g", yuk_durumu(lab, c, gz=P.PHI_DIN, sway=(phi, 1, 1), **kw))
    if bilgi and T:
        ad(f"LC2s duyarlılık {P.PHI_DIN_DUYARLILIK}g",
           yuk_durumu(lab, c, gz=P.PHI_DIN_DUYARLILIK, sway=(phi, 1, 1), **kw), "bilgi")
    for sx, sy in ecc:
        if T:
            ad(f"LC6 eksantrik {tag(sx, sy)}", yuk_durumu(lab, c, ex=sx * P.E_X, ey=sy * P.E_Y, sway=(phi, sx, sy), **kw))
        ad(f"LC6D eksantrik+{P.PHI_DIN}g {tag(sx, sy)}",
           yuk_durumu(lab, c, gz=P.PHI_DIN, ex=sx * P.E_X, ey=sy * P.E_Y, sway=(phi, sx, sy), **kw))
    for yon in ("x", "y"):
        for s in (sgn if T else (1,)):
            ad(f"LC2u 0g + {yon}{'+' if s > 0 else '-'}0.5g", yuk_durumu(lab, c, gz=0.0, ah=s * 0.5, yon=yon, **kw))
    # --- LC-F1 (+ F1s bilgi)
    for sx, sy in ecc:
        for yon in ("x", "y"):
            for s in sgn:
                ad(f"LC-F1 {tag(sx, sy)} {yon}{'+' if s > 0 else '-'}{aF}g",
                   yuk_durumu(lab, c, ex=sx * P.E_X, ey=sy * P.E_Y, ah=s * aF, yon=yon, sway=(phi, sx, sy), **kw))
                if bilgi and T and (sx, sy) in ((1, 1), (-1, -1)):
                    ad(f"LC-F1s {tag(sx, sy)} {yon}{'+' if s > 0 else '-'}{A_F_DUY}g",
                       yuk_durumu(lab, c, ex=sx * P.E_X, ey=sy * P.E_Y, ah=s * A_F_DUY, yon=yon,
                                  sway=(phi, sx, sy), **kw), "bilgi")
    # --- LC-F2
    for yon in ("x", "y"):
        a2, _ = a_F2(m, lab, c, H, mu, yon)
        for s in sgn:
            ad(f"LC-F2 {yon}{'+' if s > 0 else '-'}{a2:.3f}g (u=13mm)",
               yuk_durumu(lab, c, ah=s * a2, yon=yon, sway=(phi, 1, 1), **kw))
    # --- LC-F3 direk teması
    for d in ("A1", "B1"):
        for z in ((400.0, H / 2, H) if T else (400.0, H / 2)):
            nd = dikme_dugumu(m, lab, d, z)
            for vec, t in (([F_DIREK, 0, 0], "x+"), ([-F_DIREK, 0, 0], "x-"), ([0, F_DIREK, 0], "y+"),
                           ([0, -F_DIREK, 0], "y-")):
                if not T and t.endswith("-"):
                    continue
                F = yuk_durumu(lab, c, sway=(phi, 1, 1), **kw)
                _ekle(F, nd, vec)
                ad(f"LC-F3 direk 1.84kN {d} z={m.dugum[nd][2]:.0f} {t}", F)
    # --- LC-K1a / K1b (boş ve yüklü)
    yonler = (([1, 0, 0], "x+"), ([-1, 0, 0], "x-"), ([0, 1, 0], "y+"), ([0, -1, 0], "y-"))
    for dolu in ((False, True) if T else (True,)):
        for d in ("A1", "B1"):
            for z in Z_K1A:
                nd = dikme_dugumu(m, lab, d, z)
                for vec, t in yonler:
                    F = yuk_durumu(lab, c, sway=(phi, 1, 1), **kw) if dolu else {}
                    _ekle(F, nd, np.array(vec) * F_K1A)
                    ad(f"LC-K1a 2.5kN {d} z={m.dugum[nd][2]:.0f} {t} {'yüklü' if dolu else 'boş'}", F)
        for nd_ad in ("A1_H", "B1_H", "kol1_orta"):
            for vec, t in yonler:
                if not T and t.endswith("-"):
                    continue
                F = yuk_durumu(lab, c, sway=(phi, 1, 1), **kw) if dolu else {}
                _ekle(F, lab[nd_ad], np.array(vec) * F_K1B)
                ad(f"LC-K1b 1kN {nd_ad} {t} {'yüklü' if dolu else 'boş'}", F)
    # --- LC-K2 tek kol
    for taraf in (0, 1):
        for dag, w3 in (("1/3", (1 / 3, 1 / 3, 1 / 3)), ("1/4-1/2", (0.25, 0.5, 0.25))):
            for fv, t in (([1, 0], "x+"), ([-1, 0], "x-"), ([0, 1], "y+"), ([0, -1], "y-")):
                if not T and (t.endswith("-") or taraf == 1):
                    continue
                F = {}
                for nd, wi in zip(kenar_noktalari(lab, taraf), w3):
                    _ekle(F, nd, [MU_K2 * W * wi * fv[0], MU_K2 * W * wi * fv[1], -PHI_K2 * W * wi])
                ad(f"LC-K2 tek kol{taraf + 1} {dag} 1.5W+0.1g {t}", F)
    # --- LC-K2c tek ünite
    for u in (1, 2):
        for sx in sgn:
            for sy in sgn:
                F = {}
                for nd in unite_tepeleri(lab, u):
                    _ekle(F, nd, [sx * W * SIN_K2C_X / 2, sy * W * SIN_K2C_Y / 2, -PHI_K2 * W / 2])
                ad(f"LC-K2c tek ünite{u} 1.5W x{'+' if sx > 0 else '-'}y{'+' if sy > 0 else '-'}", F)
    # --- LC-K2b köşe
    for k in ("A1_H", "B1_H", "A2_H", "B2_H"):
        F = {}
        _ekle(F, lab[k], [0, 0, -PAY_K2B * PHI_K2 * W])
        ad(f"LC-K2b köşe {k} 0.6·1.5W", F)
    # --- LC-K3a
    pk = phi_K(DELTA_ES)
    ad(f"LC-K3a oturtma φK={pk:.2f} merkez", yuk_durumu(lab, c, gz=pk, sway=(phi, 1, 1), **kw))
    for sx, sy in ecc:
        ad(f"LC-K3a oturtma φK={pk:.2f} {tag(sx, sy)}",
           yuk_durumu(lab, c, gz=pk, ex=sx * P.E_X, ey=sy * P.E_Y, sway=(phi, sx, sy), **kw))
    # --- LC-K3b (kaza) tek kenar düşmesi, kenar kütlesi m/2
    for taraf in (0, 1):
        Fu = {}
        for nd in kenar_noktalari(lab, taraf):
            _ekle(Fu, nd, [0, 0, -W / 2 / 3])
        pb = phi_K(DELTA_ES, H_K3B)
        ad(f"LC-K3b uzun kenar{taraf + 1} düşme 50mm φ={pb:.2f}", {d: f * pb for d, f in Fu.items()}, "kaza")
    for u in (1, 2):
        Fu = {}
        for nd in unite_tepeleri(lab, u):
            _ekle(Fu, nd, [0, 0, -W / 2 / 2])
        pb = phi_K(DELTA_ES, H_K3B)
        ad(f"LC-K3b kısa kenar ünite{u} düşme 50mm φ={pb:.2f}", {d: f * pb for d, f in Fu.items()}, "kaza")
    # --- LC-K4 köşe başlığı sürtme
    for dolu in ((False, True) if T else (False, True)):
        for k in (("A1_H", "B1_H", "A2_H", "B2_H") if T else ("A1_H", "B1_H")):
            for vec, t in yonler:
                if not T and t.endswith("-"):
                    continue
                F = yuk_durumu(lab, c, sway=(phi, 1, 1), **kw) if dolu else {}
                f = np.array(vec, float) * F_K4
                Mv = np.cross([0, 0, DZ_K4], f)
                _ekle(F, lab[k], np.r_[f, Mv])
                ad(f"LC-K4 sürtme 3.7kN {k} {t} {'yüklü' if dolu else 'boş'}", F)
    # --- LC-K5 (= LC7b) çerçeve satırı (rijit cisim devrilmesi lc_k5'te)
    for vec, t in (([300.0, 0, 0], "x"), ([0, 300.0, 0], "y")):
        F = {}
        _ekle(F, lab["kol1_orta"], [0, 0, -1000.0]); _ekle(F, lab["A1_H"], vec)
        ad(f"LC-K5 kurulum 1kN+0.3kN {t} (pençeli)", F)
    if KAZA_EK:   # duyarlılık: seçilen LC'ler kaza sınıfında (S ≥ 1,0) — Sami "forklift hata sınıfı" kararının bedeli
        L = [(a, F, "kaza" if s == "olasi" and a.startswith(KAZA_EK) else s) for a, F, s in L]
    if kapsam == "tarama":
        L = [x for x in L if any(x[0].startswith(k) for k in TARAMA_SEC)]
    return L


# Tarama (H = 1750) için azaltılmış küme: tam koşuda her eleman grubunda belirleyici çıkan LC'ler + temsilciler.
TARAMA_SEC = {
    "LC6D eksantrik+2.0g ex+ey+", "LC2u 0g + x+0.5g", "LC2u 0g + y+0.5g",
    "LC-F1 ex+ey+ x+", "LC-F1 ex+ey+ y+", "LC-F1 ex-ey- x-", "LC-F1 ex-ey- y-",
    "LC-K3a oturtma", "LC-F3 direk 1.84kN A1 z=400 y+",
    "LC-K1a 2.5kN A1 z=400 x+ yüklü", "LC-K1a 2.5kN A1 z=400 y+ yüklü", "LC-K1a 2.5kN B1 z=400 y- boş",
    "LC-K1b 1kN kol1_orta y+ yüklü", "LC-K1b 1kN A1_H x+ yüklü", "LC-K1b 1kN A1_H y+ boş",
    "LC-K2 tek kol1 1/4-1/2 1.5W+0.1g y+", "LC-K2 tek kol1 1/4-1/2 1.5W+0.1g x+", "LC-K2 tek kol1 1/3 1.5W+0.1g y+",
    "LC-K2c tek ünite1 1.5W x+y+", "LC-K2b köşe A1_H 0.6·1.5W", "LC-K2b köşe B1_H 0.6·1.5W",
    "LC-K3b uzun kenar1 düşme 50mm", "LC-K3b kısa kenar ünite1 düşme 50mm",
    "LC-K4 sürtme 3.7kN A1_H y+ boş", "LC-K4 sürtme 3.7kN A1_H x+ boş", "LC-K4 sürtme 3.7kN B1_H y- boş",
    "LC-K4 sürtme 3.7kN A1_H y+ yüklü", "LC-K4 sürtme 3.7kN A1_H x- yüklü",
}


def _delta_yuk(m, F):
    r = m.coz(F)
    num = sum(-f[2] * -m.oteleme(r["u"], d)[2] for d, f in F.items())
    return num / sum(-f[2] for f in F.values())


def servis_lc(m, lab, c, H, m_ust=None):
    """P8–P10 servis zarfı LC'leri (katsayısız): LC1, LC6, LC-F1, LC-F2, LC-K1a, LC-K4."""
    L = lc_listesi(m, lab, c, H, m_ust, kapsam="tam", bilgi=False)
    on = tuple(x for x in ("LC1 ", "LC6 ", "LC-F1 ", "LC-F2", "LC-K1a", "LC-K4") if x not in KAZA_EK)
    return [(a, F) for a, F, s in L if a.startswith(on)]


# ------------------------------------------------------------------ G-4 (c): X alt kulağı kaçıklığı
def x_kacik_momentleri(m, lab, r, e_x):
    """X alt ucu (dikme x1 düğümü) kuvvetinin e_x (dikme ekseninden x yönünde) kaçıklık momenti.
    Dönüş {dikme düğümü: [0,0,0,Mx,My,Mz]}."""
    out = {}
    if not e_x:
        return out
    hedef = {}
    for u in (1, 2):
        for p in (f"A{u}_x1", f"B{u}_x1"):
            hedef[tuple(np.round(m.dugum[lab[p]], 3))] = lab[p]
    goruldu = set()
    for n, e in enumerate(m.eleman):
        if e["grup"] != "x_capraz" or e["ad"] in goruldu:
            continue
        goruldu.add(e["ad"])               # üyenin ilk elemanı: i ucu = alt (dış kademe) uç
        key = tuple(np.round(m.dugum[e["i"]], 3))
        if key not in hedef:
            continue
        Tm, _ = m._T(e)
        fg = Tm.T @ r["uc"][n]
        Mv = np.cross([e_x, 0.0, 0.0], -fg[0:3])   # eleman i ucundaki kuvvetin düğüme tepkisi, e_x kolunda
        out.setdefault(hedef[key], np.zeros(6))
        out[hedef[key]][3:] += Mv
    return out


def coz_x_kacik(m, lab, F, e_x):
    r = m.coz(F)
    if not e_x:
        return r
    Mk = x_kacik_momentleri(m, lab, r, e_x)
    F2 = {d: np.r_[np.asarray(f, float), np.zeros(6 - len(f))].copy() for d, f in F.items()}
    for d, mv in Mk.items():
        F2.setdefault(d, np.zeros(6)); F2[d] = F2[d] + mv
    return m.coz(F2)


# ------------------------------------------------------------------ tek LC kontrolü
HEDEF = {"olasi": (P.SF_STATIK, P.SF_BURKULMA, 1.0), "kaza": (1.0, 1.0, 0.5), "bilgi": (P.SF_STATIK, P.SF_BURKULMA, 1.0)}


def kontrol(v, m, lab, H, F, sinif, F_ser_g, F_ser_uc, e_x=0.0):
    hy, hb, hp = HEDEF[sinif]
    gr = np.array([e["grup"] for e in m.eleman])
    r = coz_x_kacik(m, lab, F, e_x)
    lv = m.burkulma(r["N"], 1)[0]
    lam = float(lv[0]) if len(lv) else np.inf
    ek = V12.eleman_kontrol(v, m, r, H, lam)
    grp = GEO.ELEMANLAR + (["ust_baslik"] if v.get("ust_baslik") else [])
    oran_g = {g: np.inf for g in grp}; kr_g = {g: "" for g in grp}
    a_min, a_kr, sb_min, sb_kr = np.inf, "", np.inf, ""
    for u, x in ek.items():
        bas = x["N"] < -1.0
        o = x["alfa"] / (hb if bas else hy)
        if o < oran_g[x["grup"]]:
            oran_g[x["grup"]], kr_g[x["grup"]] = o, u
        if x["alfa"] < a_min:
            a_min, a_kr = x["alfa"], u
        if bas and x["alfa"] < sb_min:
            sb_min, sb_kr = x["alfa"], u
    pk_g = {}
    for g in GEO.ELEMANLAR:
        if (g == "x_capraz" and GEO.gergili(v)) or v[g].get("n", 1) < 2:
            continue
        Nmax = np.abs(r["N"][gr == g]).max()
        od = V12.pim_grup(v, g, Nmax, F_ser_g.get(g, Nmax))
        o, Pn = V12.pim_oran(od)
        pk_g[g] = (o / hp, Pn, _pim_guv(od) / hp)
    pu_g = {}
    for g, Fuc in _uc_kuvvet(m, r).items():
        tu, bu = _uc_geo(v, g)
        od = V12.pim_uc(v, Fuc, F_ser_uc.get(g, Fuc), tu, bu)
        o, Pn = V12.pim_oran(od)
        pu_g[g] = (o / hp, Pn, Fuc, _pim_guv(od) / hp)
    ay = [lab[k] for k in ("A1_0", "B1_0", "A2_0", "B2_0")]
    Rz = [r["R"][m.dof[a][2]] for a in ay]
    Rh = [np.hypot(r["R"][m.dof[a][0]], r["R"][m.dof[a][1]]) for a in ay]
    utop = max(np.linalg.norm(m.oteleme(r["u"], t)) for t in tepeler(lab))
    ukol = max(-m.oteleme(r["u"], lab[k])[2] for k in ("kol1_orta", "kol2_orta"))
    oran_lam = lam / hb
    tum = min([oran_lam] + list(oran_g.values()) + [x[0] for x in pk_g.values()] + [x[0] for x in pu_g.values()])
    # güvenlik oranı: P8–P10 (servis: pim sökülebilirliği, kilit) hariç. İzinli yük bununla aranır; P8–P10 K1a/K4
    # (kütleden bağımsız forklift kuvvetleri) ile belirlendiği için etiket kütlesiyle düzelmez, ayrı raporlanır.
    guv = min([oran_lam] + list(oran_g.values()) + [x[2] for x in pk_g.values()] + [x[3] for x in pu_g.values()])
    return {"sinif": sinif, "alfa_min": a_min, "kritik": a_kr, "S_b": sb_min, "kritik_b": sb_kr, "lam": lam,
            "oran_lam": oran_lam, "oran_guv": guv, "oran_g": oran_g, "kritik_g": kr_g, "pimK": pk_g, "pimU": pu_g, "oran": tum,
            "Rz_min": min(Rz), "Rh_max": max(Rh), "kanca": kanca_kuvveti(F, lab), "u_tepe": utop, "kol_sehim": ukol,
            "r": r}


def servis_zarf(v, m, lab, H, m_ust=None, e_x=0.0):
    c = GEO.ic_mesafe(v)
    gr = np.array([e["grup"] for e in m.eleman])
    Fg, Fu = {}, {}
    for _, F in servis_lc(m, lab, c, H, m_ust):
        r = coz_x_kacik(m, lab, F, e_x)
        for g in GEO.ELEMANLAR:
            Fg[g] = max(Fg.get(g, 0.0), np.abs(r["N"][gr == g]).max())
        for g, f in _uc_kuvvet(m, r).items():
            Fu[g] = max(Fu.get(g, 0.0), f)
    return Fg, Fu


def analiz(v, H, m_ust=None, aF=A_F, kapsam="tam", e_x=0.0, bilgi=True):
    """Tüm v1.3 LC'leri. Dönüş [(ad, sonuç dict)] ve δ_st bilgisi."""
    m, lab = GEO.cerceve_modeli(v, H)
    c = GEO.ic_mesafe(v)
    Fg, Fu = servis_zarf(v, m, lab, H, m_ust, e_x)
    out = []
    for ad, F, sinif in lc_listesi(m, lab, c, H, m_ust, aF, kapsam, bilgi):
        k = kontrol(v, m, lab, H, F, sinif, Fg, Fu, e_x)
        k.pop("r")
        out.append((ad, k))
    mu = P.M_UST if m_ust is None else m_ust
    ds = delta_st_celik(m, lab, c, mu)
    da = ahsap_delta(mu)
    bilg = {"delta_celik": ds, "delta_ahsap": da["toplam"], "ahsap": da,
            "phi_K_celik": phi_K(ds), "phi_K_celik_ahsap": phi_K(ds + da["toplam"]), "delta_es": DELTA_ES,
            "phi_K_tasarim": phi_K(DELTA_ES), "phi_K3b_tasarim": phi_K(DELTA_ES, H_K3B),
            "a_F2_x": a_F2(m, lab, c, H, mu, "x")[0], "a_F2_y": a_F2(m, lab, c, H, mu, "y")[0]}
    return out, bilg


def gecer(sat, anahtar="oran"):
    return all(k[anahtar] >= 1.0 for _, k in sat if k["sinif"] != "bilgi")


def _pim_guv(o):
    """P1–P7 (P5 hariç, pim_oran kuralı) en kötü oranı."""
    return min(o[k] / V12.HEDEF_PIM[k] for k in ("P1", "P2", "P3", "P4", "P6", "P7"))


def en_kotu(sat, siniflar=("olasi", "kaza")):
    s = [(a, k) for a, k in sat if k["sinif"] in siniflar]
    return min(s, key=lambda x: x[1]["oran"])


# ------------------------------------------------------------------ LC-K5 rijit cisim (D akışı)
def lc_k5(v, H, kg_unite, F_pence_kap=17000.0):
    """Kurulum devrilmesi (D akışı = rampada, §3.1 adım 3–15; sonra dorseye taşınır).
    Ara konumlar (TAHMİN geometri):
      a) Tam kurulu boş sistem, pençesiz (v1.2 LC7b): M_stab/M_dev
      b) Tek ünite açık, kollar bağlı değil (adım 5–13), pençesiz: düzlem dışı (x) devrilme, taban = plaka 100 mm
      c) Aynı, pençeli: pençe başına çekme T = (M_dev − M_stab) / (2 · kol), kol = plaka kenarından pençe hattına 50 mm (TAHMİN)
      d) Katlı ünite köşeye konmuş, pençe kapanmadan (adım 3–4): taban katlı kesit 150 mm (TAHMİN)
    Kabul (§14.4): pençesiz M_stab/M_dev ≥ 1,5 ya da sıra kilidi (T-14.1); pençeli: kapasite ≥ 2 × talep."""
    c = GEO.ic_mesafe(v)
    Wu = kg_unite * P.G
    Fh, Fv = 300.0, 1000.0
    by = P.PALET_W - 2 * c
    out = {}
    Ws = 2 * Wu
    out["a_sistem_pencesiz"] = (Ws * by / 2) / (Fh * H)
    # b) tek ünite, x yönünde: ağırlık dikme ekseninde (x = c = 30) — dış kenar x = 0 etrafında kol 30, iç kenar x = 100 etrafında 70
    out["b_tek_unite_pencesiz_disa"] = Wu * c / (Fh * H)
    out["b_tek_unite_pencesiz_ice"] = Wu * (100.0 - c) / (Fh * H)
    kol = 50.0
    T = max(Fh * H - Wu * c, 0.0) / (2 * kol)
    out["c_pence_cekme_N"] = T
    out["c_pence_kapasite_orani"] = F_pence_kap / T if T > 0 else np.inf
    out["d_katli_pencesiz"] = Wu * 75.0 / (Fh * 1010.0)
    # y yönü (ünite düzleminde), tek ünite, pençesiz: taban by
    out["b_tek_unite_pencesiz_y"] = Wu * by / 2 / (Fh * H)
    return out
