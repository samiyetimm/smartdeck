"""Rev D: H1750 / 250 kg en hafif kombinasyon + H1000–H1625 izinli yük bisection'ı — Deniz Arslan, 2026-12-06.

Taban: analiz/revC_R15.py (gerçek pim geometrisi, t_cor §17.1, v13 tam LC kümesi, LC-K4 OLASI — Sami 2026-12-05).
Bu scriptte eklenenler:
  - X pim y kaçıklığı ÜST (DK-03A/B, z H−30) ve ALT (BK-05, z 50) ayrı: EY_UST, EY_ALT (mm). 0 → rijit bağ yok
    (revC_R15'te E_Y = 0 sıfır boylu eleman → tekil matris; burada düğüm doğrudan kullanılır).
  - X kol-2 x kaçıklığı EX2 (rev C 55) ayrı.
  - K-26: dikme iç borusu □64,5×2,5 (b_k = [70, 64,5], t_k = [2,0, 2,5]) — kesit b0 − 5k kuralı yerine b_k.
  - K-28: X ve bacak kademe pimi Ø12 (delik Ø12,5), delik adımı p1 = 28 (perforasyon iptal, §17.2), e1 32.
  - K-29: X alt burcu ortalı → ek kaçıklık 0 (revC modelinde zaten yok; kaçık burç el hesabıydı).
  - M_UST argümanla (v13.analiz m_ust) — parametreler.py değiştirilmez.
Kullanım:
  python3 analiz/revD_H1750.py kos <H> <M_kg> <EY_UST> <EY_ALT> [ic=1|0] [pk=12|10]   -> tek koşu, JSON
  python3 analiz/revD_H1750.py izin <H> <EY_UST> <EY_ALT> [ic] [pk]                  -> izinli yük bisection (25 kg)
Çıktı: analiz/sonuclar/revD/*.json
"""
import os, sys, json, copy
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "analiz"))
import revC_R15 as R
from revC_R15 import P, GEO, v13, V12, _ofset
from cerceve import kare_boru

SON = os.path.join(KOK, "analiz", "sonuclar", "revD")
os.makedirs(SON, exist_ok=True)
CFG = {"EY_UST": 57.0, "EY_ALT": 57.0, "EY_UST_B": None,  # None → B tepesi = EY_UST (D-2: B 25, A 51)
       "EX2": float(os.environ.get("SMARTDECK_EX2", 55.0)), "P1_X": 28.0}


def cerceve_revD(v, H):
    """revC_R15.cerceve_gercek ile aynı; X pim y kaçıklığı üst/alt ayrı, 0 ise rijit bağ yok."""
    tb = GEO.teleskop_bilgi(v)
    c = GEO.ic_mesafe(v)
    m = GEO.Model(E=P.E_MOD, Gm=P.G_MOD, k_mentese=P.K_MENTESE)
    zxa, dzx, zd = GEO.zx(v)
    zx1, zx2 = zxa, H - dzx
    xy = {(1, "A"): (c, c), (1, "B"): (c, P.PALET_W - c),
          (2, "A"): (P.PALET_L - c, P.PALET_W - c), (2, "B"): (P.PALET_L - c, c)}
    lab = {}
    for (u, d), (x, y) in xy.items():
        alt = m.dugum_ekle([x, y, 0.0], f"{d}{u}_0")
        ust = m.dugum_ekle([x, y, H], f"{d}{u}_H")
        nd = GEO._tel_uye(m, alt, ust, tb["dikme"], ara_s=[zx1, zx2, zd], ad=f"Dikme {d}{u}", grup="dikme")
        lab[f"{d}{u}_0"], lab[f"{d}{u}_H"] = alt, ust
        lab[f"{d}{u}_x1"], lab[f"{d}{u}_x2"], lab[f"{d}{u}_d"] = nd[zx1], nd[zx2], nd[zd]
        m.sabitle(alt, (0, 1, 2, 5))
    sy = lambda n: np.sign(P.PALET_W / 2 - m.dugum[lab[n]][1])
    sx = lambda n: np.sign(P.PALET_L / 2 - m.dugum[lab[n]][0])

    def of(n, d, ad):
        return _ofset(m, lab[n], d, ad) if np.linalg.norm(d) > 1e-9 else lab[n]
    for u in (1, 2):
        for (p, q, t, ex) in ((f"A{u}_x1", f"B{u}_x2", "a", 0.0), (f"B{u}_x1", f"A{u}_x2", "b", CFG["EX2"])):
            ip = of(p, [sx(p) * ex, sy(p) * CFG["EY_ALT"], 0], f"rijit X{u}{t} alt")
            eyu = CFG["EY_UST_B"] if (q.startswith("B") and CFG["EY_UST_B"] is not None) else CFG["EY_UST"]
            iq = of(q, [sx(q) * ex, sy(q) * eyu, 0], f"rijit X{u}{t} üst")
            GEO._tel_uye(m, ip, iq, tb["x_capraz"], maf_i=True, maf_j=True, ad=f"X çapraz {u}{t}", grup="x_capraz")
    for u in (1, 2):
        karsi = 2 if u == 1 else 1
        pa, pb = f"A{u}_H", f"B{karsi}_H"
        ia = _ofset(m, lab[pa], [sx(pa) * R.E_KX, 0, 0], f"rijit kol{u} A")
        ib = _ofset(m, lab[pb], [sx(pb) * R.E_KX, 0, 0], f"rijit kol{u} B")
        Lk = float(np.linalg.norm(m.dugum[ib] - m.dugum[ia]))
        nd = GEO._tel_uye(m, ia, ib, tb["yatay_kol"], ara_s=[Lk / 2], maf_i=True, maf_j=True,
                          ad=f"Yatay kol {u}", grup="yatay_kol")
        lab[f"kol{u}_orta"] = nd[Lk / 2]
        lab[f"kol{u}_dug"] = nd[Lk / 2]
    for u in (1, 2):
        karsi = 2 if u == 1 else 1
        for d, kol in (("A", u), ("B", karsi)):
            n = f"{d}{u}_d"
            ib = _ofset(m, lab[n], [sx(n) * R.E_BX, 0, 0], f"rijit bacak {u}{d}")
            GEO._tel_uye(m, ib, lab[f"kol{kol}_dug"], tb["diyag_kol"], maf_i=True, maf_j=True,
                         ad=f"Diyagonal kol {u}{d}", grup="diyag_kol")
    return m, lab


# --- K-26: kademe başına dış ölçü (b_k). v13 t_k sarmalayıcısının üstüne: b0 − 5k = b_k[k] olacak b0 verilir.
_kes_tk = GEO.kesitler


def _kesitler_bk(tel, pd=P.PERF_D, grup=None):
    if "b_k" not in tel:
        return _kes_tk(tel, pd, grup)
    out = []
    for k, b in enumerate(tel["b_k"]):
        tt = {a: x for a, x in tel.items() if a != "b_k"}
        tt["b0"] = b + 5 * k
        out.append(_kes_tk(tt, pd, grup)[k])
    return out


GEO.kesitler = _kesitler_bk
_an = V12._anahtar
V12._anahtar = lambda v, g: _an(v, g) + (tuple(v[g].get("b_k", ())),)

# --- K-28: X/bacak kademe pimi p1 = 28 (H'ye özgü delik, perforasyon iptal); dikme aynı
_pg = V12.pim_grup


def _pim_grup(v, g, F, F_ser):
    if g == "dikme":
        return _pg(v, g, F, F_ser)
    tel = v[g]
    d = tel.get("pim_d", v.get("pim_kademe_d", 10.0))
    t = P.t_tasarim(tel["t"])
    b_ic = tel.get("b_k", [tel["b0"] - 5 * k for k in range(tel["n"])])[-1]
    return V12.pim_v12(F, F_ser, d, t, t, b_ic, P.E1_D10, CFG["P1_X"], tel["t"])


V12.pim_grup = _pim_grup


# --- basınç sınıfı göreli eşik (Ayşe 2026-12-06 bulgusu; 12-03'ten bilinen hata): v13.kontrol "N < −1 N" mutlak
# eşiği yatay kolu (N ≈ −50 N, M 259 N·m) basınç üyesi sayıp 3,0'a bölüyordu. |N| < %1 N_pl ise N = 0 (eğilme üyesi, hedef 2,0).
def _grup_Npl(v, g):
    tel = v[g]
    b = tel.get("b_k", [tel["b0"] - 5 * k for k in range(tel["n"])])[-1]
    return kare_boru(b, P.t_tasarim(tel["t"]))["A"] * P.FY_BORU


def _ek_goreli(v, m, r, H, lam):
    out = R._ek(v, m, r, H, lam)
    for x in out.values():
        if x["grup"] in GEO.ELEMANLAR and -0.01 * _grup_Npl(v, x["grup"]) < x["N"] < 0:
            x["N_orj"] = x["N"]; x["N"] = 0.0
    return out


def varyant(ic=True, pk=12.0):
    with open(os.path.join(KOK, "analiz", "sonuclar", "tarama_V2_v13_D70.json")) as f:
        v = copy.deepcopy(json.load(f)["v"])
    v["dikme"]["pim_d"] = 16
    if ic:   # K-26
        v["dikme"]["t_k"] = [2.0, 2.5]
        v["dikme"]["b_k"] = [70.0, 64.5]
        v["dikme"]["t"] = 2.0      # pim kontrolleri en ince kademe (muhafazakâr, revC ile aynı kural)
        dk = os.environ.get("SMARTDECK_DK")   # ör. "70,63.5:2.5,2.5" (dış □70×2,5 + iç □63,5×2,5)
        if dk:
            b, t = dk.split(":")
            v["dikme"]["b_k"] = [float(x) for x in b.split(",")]
            v["dikme"]["t_k"] = [float(x) for x in t.split(",")]
            v["dikme"]["t"] = min(v["dikme"]["t_k"])
    # Gerçek X/bacak kademeleri □50/44/38 (adım 6, a1.9 S-1). v13/revC modeli b0 − 5k → 50/45/40 kullanıyordu
    # (iç kademe I %15 fazla, GÜVENSİZ TARAF; 2026-12-06 bulgu). SMARTDECK_XBK=0 → eski model (karşılaştırma).
    xbk = os.environ.get("SMARTDECK_XBK", "50,44,38")
    xtk = os.environ.get("SMARTDECK_XTK", "")
    for g in ("x_capraz", "diyag_kol"):
        if xbk != "0":
            v[g]["b_k"] = [float(x) for x in xbk.split(",")]
        if xtk and g == "x_capraz":
            v[g]["t_k"] = [float(x) for x in xtk.split(",")]
    v["pim_kademe_d"] = pk
    for g in ("x_capraz", "diyag_kol"):
        v[g]["pim_d"] = pk
    return v


def kos(H, M, ey_ust, ey_alt, ic=True, pk=12.0, ey_ust_b=None):
    CFG["EY_UST"], CFG["EY_ALT"] = float(ey_ust), float(ey_alt)
    CFG["EY_UST_B"] = None if ey_ust_b is None else float(ey_ust_b)
    R.kur("gercek", True)
    V12.eleman_kontrol = _ek_goreli
    GEO.cerceve_modeli = cerceve_revD
    v13.GEO.cerceve_modeli = cerceve_revD
    v = varyant(ic, pk)
    sat, _ = v13.analiz(v, H, m_ust=float(M), e_x=0.0, bilgi=False)
    ol = [(a, k) for a, k in sat if k["sinif"] == "olasi"]
    kz = [(a, k) for a, k in sat if k["sinif"] == "kaza"]

    def mn(s, key):
        a, k = min(s, key=lambda x: x[1][key]); return [float(k[key]), a]
    out = {"H": H, "M_UST": M, "EY_UST": ey_ust, "EY_UST_B": CFG["EY_UST_B"], "EY_ALT": ey_alt, "EX2": CFG["EX2"], "ic_64.5x2.5": ic, "pim_X": pk,
           "S_b": mn(ol, "S_b"), "alfa_min": mn(ol, "alfa_min"), "lam": mn(ol, "lam"),
           "oran_guv": mn(ol, "oran_guv"), "oran_tum": mn(ol, "oran"), "kaza": mn(kz, "oran"), "Rz_min": mn(ol, "Rz_min")}
    for g in ("dikme", "x_capraz", "yatay_kol", "diyag_kol"):
        a, k = min(ol, key=lambda x: x[1]["det_g"][g][0])
        o_, u, al, N, M_, bas = k["det_g"][g]
        out[f"uye_{g}"] = {"oran": o_, "uye": u, "alfa": al, "N_N": N, "M_Nmm": M_, "basinc": bas, "LC": a}
    for g in ("dikme", "x_capraz", "diyag_kol"):
        a, k = min(ol, key=lambda x: x[1]["pimK"].get(g, (9, "", 9))[0])
        out[f"pim_{g}"] = [float(k["pimK"][g][0]), k["pimK"][g][1], a]
    a, k = min(ol, key=lambda x: x[1]["pimU"]["x_capraz"][0])
    out["pim_uc_x"] = [float(k["pimU"]["x_capraz"][0]), k["pimU"]["x_capraz"][1], float(k["pimU"]["x_capraz"][2]), a]
    return out


def sb_yeter(o):
    """Etiket şartı: olası LC'lerde oran_guv ≥ 1 (güvenlik; P8–P10 hariç), kaza ≥ 1 VE kademe pimleri (X, dikme)
    servis P8–P10 ≥ 1 (Ayşe 2026-12-06: ayrı şart). X UÇ pimi P8 (Ø10, model boru duvarı t 2,5 sayıyor) ayrı
    raporlanır: gerçek uç dil t8 / □38×3 / burç → el hesabı (revD_H1750.md §3)."""
    return (o["oran_guv"][0] >= 1.0 and o["kaza"][0] >= 1.0
            and o["pim_x_capraz"][0] >= 1.0 and o["pim_dikme"][0] >= 1.0)


def izinli(H, ey_ust, ey_alt, ic=True, pk=12.0, ust=750, adim=25, ey_ust_b=None):
    """25 kg ızgarasında en büyük geçen M (oran_guv ≥ 1, kaza ≥ 1). Monoton varsayımı (yük ↑ → oran ↓)."""
    kayit = {}

    def dene(M):
        if M not in kayit:
            kayit[M] = kos(H, M, ey_ust, ey_alt, ic, pk, ey_ust_b)
        return sb_yeter(kayit[M])
    if dene(ust):
        return ust, kayit
    lo, hi = 0, ust // adim
    while hi - lo > 1:
        md = (lo + hi) // 2
        if dene(md * adim):
            lo = md
        else:
            hi = md
    return lo * adim, kayit


def _ad(*a):
    return "_".join(str(int(x)) if isinstance(x, (int, float)) else str(x) for x in a) + ".json"


if __name__ == "__main__":
    kip = sys.argv[1]
    ic = (sys.argv[6 if kip == "kos" else 5] != "0") if len(sys.argv) > (6 if kip == "kos" else 5) else True
    pk = float(sys.argv[7 if kip == "kos" else 6]) if len(sys.argv) > (7 if kip == "kos" else 6) else 12.0
    eb = os.environ.get("SMARTDECK_EYB")          # D-2: B tepesi üst e_y (A tepesi = EY_UST)
    eb = float(eb) if eb else None
    ek = (f"B{int(eb)}" if eb is not None else "") + \
        (f"_xtk{os.environ['SMARTDECK_XTK'].replace(',', '-')}" if os.environ.get("SMARTDECK_XTK") else "") + \
        ("_xbk0" if os.environ.get("SMARTDECK_XBK") == "0" else "") + \
        (f"_dk{os.environ['SMARTDECK_DK'].replace(',', '-').replace(':', '_')}" if os.environ.get("SMARTDECK_DK") else "")
    if kip == "kos":
        H, M, eu, ea = map(float, sys.argv[2:6])
        o = kos(H, M, eu, ea, ic, pk, eb)
        fn = _ad("kos", H, M, eu, ea, int(ic), pk, int(CFG["EX2"])).replace(".json", ek + ".json")
    else:
        H, eu, ea = map(float, sys.argv[2:5])
        Mi, kay = izinli(H, eu, ea, ic, pk, ey_ust_b=eb)
        o = {"H": H, "EY_UST": eu, "EY_UST_B": eb, "EY_ALT": ea, "EX2": CFG["EX2"], "ic": ic, "pk": pk, "izinli_kg": Mi,
             "denemeler": {str(k): {"S_b": x["S_b"], "oran_guv": x["oran_guv"], "oran_tum": x["oran_tum"],
                                     "kaza": x["kaza"], "pim_x": x["pim_x_capraz"], "pim_dikme": x["pim_dikme"],
                                     "lam": x["lam"], "uye_dikme": x["uye_dikme"]} for k, x in kay.items()}}
        fn = _ad("izin", H, eu, ea, int(ic), pk, int(CFG["EX2"])).replace(".json", ek + ".json")
    with open(os.path.join(SON, fn), "w") as f:
        json.dump(o, f, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(o, ensure_ascii=False, indent=1, default=float))
