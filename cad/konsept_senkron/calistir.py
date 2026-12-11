"""Senkron teleskop konseptleri — model, kontrol, STEP, render (KONSEPT/TASLAK; çizim standardı iddiası yok).
Çalıştır (repo kökünden):  python3 cad/konsept_senkron/calistir.py [SK-a SK-b SK-c] [--yer A|B|AB] [--render] [--step]
Çıktı: cad/cikti/<SK-x>/<yer>/ozet.json, step/*.step, *.png ; karşılaştırma: python3 cad/konsept_senkron/karsilastir.py
E. Kaya 2026-12-11."""
import os, sys, json, time, datetime
import numpy as np

KS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KS)
sys.path.insert(0, os.path.dirname(KS))
import _ks as K  # noqa: E402
from _ks import P, kutu, Oge  # noqa: E402
import SK_a, SK_b, SK_c  # noqa: E402

KONSEPT = {"SK-a": SK_a, "SK-b": SK_b, "SK-c": SK_c}
DURUM = "KONSEPT/TASLAK R4 · build123d · E. Kaya 2026-12-12 · kontrol eden: — · denetim bekliyor"


def _bb(s):
    b = s.bounding_box(); return np.array([b.min.X, b.min.Y, b.min.Z]), np.array([b.max.X, b.max.Y, b.max.Z])


def _kes(a, b, tol=0.05):
    return np.all(a[0] < b[1] - tol) and np.all(b[0] < a[1] - tol)


def cakisma(ogeler, esik=1.0):
    bbs = [_bb(e.s) for e in ogeler]
    gercek, pim = [], 0
    for i in range(len(ogeler)):
        for j in range(i + 1, len(ogeler)):
            if not _kes(bbs[i], bbs[j]):
                continue
            try:
                v = (ogeler[i].s & ogeler[j].s).volume
            except Exception:
                v = -1
            if v > esik or v < 0:
                if any(o.no in ("SK-PM-10", "SK-PM-11", "SK-MN-02", "SK-SN-06", "SD-SK-MN-02", "SD-SK-MN-08") for o in (ogeler[i], ogeler[j])):
                    pim += 1          # pim/mil ↔ delik (konsept modelinde delik açılmadı)
                else:
                    gercek.append({"a": ogeler[i].ad, "b": ogeler[j].ad, "hacim_mm3": round(v, 1)})
    return gercek, pim


def zarf(ogeler):
    lo = np.min([_bb(e.s)[0] for e in ogeler], 0); hi = np.max([_bb(e.s)[1] for e in ogeler], 0)
    dx = max(-lo[0], hi[0] - P.PALET_L); dy = max(-lo[1], hi[1] - P.PALET_W)
    sira = int(13620 // (P.PALET_L + 2 * dx))
    return {"uc_mm": round(float(dx), 1), "yan_mm": round(float(dy), 1), "uc_16": bool(dx <= 16), "yan_11": bool(dy <= 11),
            "dorse_palet": 2 * (3 * sira if 3 * (P.PALET_W + 2 * dy) <= 2480 else 2 * sira)}   # çift katlı dorse (13 620 × 2 480)


def yuk_zarfi(ogeler, H):
    K_ = kutu(0, P.PALET_L, 0, P.PALET_W, 0.0, H - 20.0); kb = _bb(K_)
    ihlal, v_top, x_uc = [], 0.0, 0.0
    for e in ogeler:
        if e.grup.startswith("palet") or not _kes(_bb(e.s), kb, 0.0):
            continue
        r = e.s & K_
        v = r.volume
        if v > 0.01:
            b = _bb(r); v_top += v
            x_uc = max(x_uc, min(b[1][0], P.PALET_L - b[0][0]) if b[0][0] < P.PALET_L / 2 else P.PALET_L - b[0][0])
            ihlal.append(e.ad)
    return {"ihlal_parca": len(ihlal), "ornek": sorted(set(a.split(" y")[0].split(" (")[0] for a in ihlal))[:8],
            "ihlal_L": round(v_top / 1e6, 2), "uc_derinlik_mm": round(float(x_uc), 1)}


def acik_kontrol(ogeler):
    kutular = []
    z0, z1 = P.DD_ACIKLIK_Z_KISA
    for (a, b) in P.DD_ACIKLIK_KISA:
        kutular += [("kısa uç x=0", kutu(-80, 145, a, b, z0, z1)), ("kısa uç x=1200", kutu(1055, 1280, a, b, z0, z1))]
    z0, z1 = P.DD_ACIKLIK_Z_UZUN
    for (a, b) in P.DD_ACIKLIK_UZUN:
        kutular += [("uzun kenar y=0", kutu(a, b, -40, 100, z0, z1)), ("uzun kenar y=800", kutu(a, b, 700, 840, z0, z1))]
    ihlal = []
    for ad, Kb in kutular:
        kb = _bb(Kb)
        for e in ogeler:
            if e.grup.startswith("palet") or not _kes(_bb(e.s), kb, 0.0):
                continue
            v = (e.s & Kb).volume
            if v > 0.01:
                ihlal.append({"aciklik": ad, "parca": e.ad, "mm3": round(v, 1)})
    return ihlal


def kutle(ogeler):
    t = {}
    for e in ogeler:
        k = t.setdefault(e.no, {"adet": 0, "kg": 0.0, "malz": e.malz}); k["adet"] += 1; k["kg"] += e.s.volume * K.RHO[e.malz]
    top = sum(v["kg"] for v in t.values())
    al = sum(v["kg"] for v in t.values() if v["malz"] == "Al")
    return round(top, 2), round(al, 2), {k: {"adet": v["adet"], "kg": round(v["kg"], 3), "malz": v["malz"]} for k, v in sorted(t.items())}


def katli_olcu(ogeler):
    lo = np.min([_bb(e.s)[0] for e in ogeler], 0); hi = np.max([_bb(e.s)[1] for e in ogeler], 0)
    d = hi - lo
    return {"boyut_mm": [round(float(x), 1) for x in d], "en_uzun_mm": round(float(d.max()), 1),
            "hacim_L": round(float(np.prod(d)) / 1e6, 1)}


def set_(M, H, yer):
    a, b = M.unite(H, yer)
    return a + K.unite_B(a), b


def step_yaz(ogeler, yol):
    from build123d import Compound, export_step
    ch = []
    for e in ogeler:
        s = e.s.moved(K.Location((0, 0, 0)))
        s.label = e.ad
        ch.append(s)
    export_step(Compound(children=ch), yol)


def ag(e, tol=0.5):
    import ag as AG
    V, T = e.s.tessellate(tol, 0.4)
    return AG.Ag(np.array([[v.X, v.Y, v.Z] for v in V]), np.array(T, int), e.ad, e.renk)


def renderler(ad, M, yer, out, ozet):
    import render as RN
    H = 1750.0
    s, _ = set_(M, H, yer)
    pal = K.palet(0.0, "alt") + K.palet(H + P.PALET_H, "üst")
    _, d = K.dikmeler(H, yer); px = d["px"]
    xc = px + K.D_DIS / 2
    et = [("SD-SK-DK-02 iç □68×4 (Al)", (xc, 0, 1400), (-60, 10)),
          ("SD-SK-DK-01 dış □75×3 (Al)", (px, 0, 500), (-70, -20)),
          ("SD-SK-DK-03 bilezik t4 + 4 sürgü (MN-00)", (xc, 0, d["dis_ust"] - 30), (-80, 25)),
          ("SK-KL-01 yatay kol ▭100×20×2,5", (600, 20, H), (10, 30)),
          ("SK-KL-03/04 çapraz kol (yan bant)", (600, 805, 900), (40, -10))]
    if ad == "SK-a":
        et.append(("SK-TR-01 üst travers + kaldırma kolu", (-10, 400, H - 30), (-60, 30)))
    if ad == "SK-b":
        et.append(("SK-MK-01 makas lama 40×5 (3 kat)", (-10, 300, 900), (-80, -30)))
    if ad == "SK-c":
        et.append(("SK-SN-06 senkron mil + kremayer", (-5, 400, 905), (-80, -30)))
    if ad != "SK-b":
        et.append(("X teleskop (kilitli)", (-10, 300, 700), (-70, -40)))
    aglar = [ag(e) for e in s] + [ag(e) for e in pal]
    yol = os.path.join(out, f"{ad}_{yer}_H1750_izo.png")
    RN.sahne(aglar, yol, elev=20, azim=-125, baslik=f"{M.BASLIK} — yerleşim {yer} — set H1750 (2 ünite + 2 EUR palet) · KONSEPT/TASLAK",
             alt_yazi=f"Ünite {ozet['kutle_kg']} kg (Al {ozet['kutle_Al_kg']}) · zarf uç {ozet['zarf']['uc_mm']} / yan {ozet['zarf']['yan_mm']} mm · "
                      f"katlı {ozet['katli']['hacim_L']} L, en uzun {ozet['katli']['en_uzun_mm']} mm · kademe 20 mm (2 sıra × 40) · {DURUM}",
             etiketler=et, olcek=((0, -150, -144), 500.0, "x", "500 mm"), dpi=160)
    # katlı ünite
    k, _ = M.unite(K.H_ALT, yer, katli=True)
    yol2 = os.path.join(out, f"{ad}_{yer}_katli_izo.png")
    lo = np.min([_bb(e.s)[0] for e in k], 0)
    RN.sahne([ag(e) for e in k], yol2, elev=22, azim=-125,
             baslik=f"{M.BASLIK} — yerleşim {yer} — tek ünite katlı (H1010, kollar katlı) · KONSEPT/TASLAK",
             alt_yazi=f"Katlı kutu {' × '.join(str(round(x)) for x in ozet['katli']['boyut_mm'])} mm = {ozet['katli']['hacim_L']} L · {DURUM}",
             etiketler=[("çapraz kol (dikine katlı)", (lo[0] + 30, 805, 900), (40, 0)), ("yatay kol (aşağı katlı)", (px + 75, 20, 600), (40, 10))],
             olcek=((lo[0], -60, lo[2]), 200.0, "y", "200 mm"), dpi=160)
    # mandal yakın plan: dikme y0 üst bölgesi, sıra A sürgü sütunu düzleminde kesit (burun pencerede)
    g = K.YER[yer]; py = g["py"]; yc = py + K.D_DIS / 2; zt = d["dis_ust"]
    if g["dis_yuz"] == "x":
        kes = kutu(px - 40, px + K.D_DIS + 40, py - 20, yc - K.SUTUN_T, zt - 120, zt + 40); azim = 70
        o3 = ((px - 30, yc - K.SUTUN_T, zt - 118), 50.0, "x", "50 mm")
        et3 = [(f"SD-SK-MN-01 sürgü sıra A, −x kısa kılavuz 12 ({'taşıyor' if d.get('sira_tasiyan') == 'A' else '5 mm geride; bu kademede sıra B taşır'})", (px - 10, yc - K.SUTUN_T, zt - 32), (-60, 30)),
               ("SD-SK-MN-01L karşı yüz (+x) uzun sürgü, kılavuz 33", (px + K.D_DIS + 20, yc - K.SUTUN_T, zt - 32), (40, 30)),
               ("MN-07 yay (bağımsız) + MN-02 tapa pimi Ø3", (px + K.D_DIS + 20, yc - K.SUTUN_T, zt - 30), (50, -10)),
               ("iç □68×4, pencere 24×11,5, adım 40", (px + 9, yc - K.SUTUN_T, zt - 90), (-70, -20)),
               ("bilezik t4 (yük yatağı) + flanş t5", (px - 4, yc - K.SUTUN_T, zt - 60), (-70, -40)),
               ("dış □75×3 (pencere +1/taraf)", (px + K.D_DIS, yc - K.SUTUN_T, zt - 110), (50, -15))]
    else:
        kes = kutu(px - 20, xc - K.SUTUN_T, py - 40, py + K.D_DIS + 40, zt - 120, zt + 40); azim = 18
        o3 = ((xc - K.SUTUN_T, py - 30, zt - 118), 50.0, "y", "50 mm")
        et3 = [(f"sürgü diş sıra A C45 QT ({'taşıyor' if d.get('sira_tasiyan') == 'A' else '5 mm geride; bu kademede sıra B taşır'})", (xc - K.SUTUN_T, py - 8, zt - 20), (-60, 30)),
               ("karşı yüz sürgü diş A", (xc - K.SUTUN_T, py + K.D_DIS + 8, zt - 20), (40, 30)),
               ("iç □68×4, pencere 24×11,5, adım 40", (xc - K.SUTUN_T, py + 6, zt - 80), (-70, -20)),
               ("bilezik t4 (yük yatağı) + kılavuz üst t12", (xc - K.SUTUN_T, py - 3, zt - 60), (-70, -40)),
               ("dış □75×3 (pencere +1/taraf)", (xc - K.SUTUN_T, py + K.D_DIS, zt - 110), (50, -15))]
    yak = []
    for e in M.unite(H, yer)[0]:
        if not _kes(_bb(e.s), _bb(kes), 0.0):
            continue
        r = e.s & kes
        if r.volume > 0.1:
            yak.append(Oge(e.ad, e.no, r, e.renk, e.grup, e.malz))
    yol3 = os.path.join(out, f"{ad}_{yer}_mandal_yakin.png")
    RN.sahne([ag(e, 0.1) for e in yak], yol3, elev=14, azim=azim,
             baslik=f"{ad} R4 mandal yakın plan (kesit: sıra A sütunu, t −15): bilezik t4, köşe başına 4 bağımsız yaylı sürgü 22×16 (C45 QT), "
                    f"iç □68×4 pencere 24×11,5, iki sıra × adım 40 = 20 mm kademe · H1750'de taşıyan sıra: {d.get('sira_tasiyan', '?')} · KONSEPT/TASLAK",
             alt_yazi="Sürgü burnunun üst yüzü düz: pencere üst kenarı yükü oturtur; yük kayma yönüne dik → yük altında açılmaz. Alt yüz pahlı: iç boru "
                      "kalkarken pencere kenarı sürgüyü iter, sonraki pencerede yay 'tık'. Taşımayan sıranın sürgüleri iç boru cidarına yaslanıp 5 mm geride "
                      "bekler. Yük: burun üstü → bilezik pencere alt kenarı (Al'a temas yok). Bas-tut: bilezikteki tetik (MN-08) bowdenle sürgüleri çeker. " + DURUM,
             etiketler=et3, olcek=o3, dpi=200)
    return [yol, yol2, yol3]


def kos(ad, yer, render=False, step=False):
    M = KONSEPT[ad]
    out = os.path.join(K.CIKTI, ad, yer); os.makedirs(os.path.join(out, "step"), exist_ok=True)
    t0 = time.time()
    oz = {"konsept": ad, "yerlesim": yer, "tarih": datetime.date.today().isoformat(), "durum": DURUM, "poz": {}}
    u, bilgi = M.unite(1750.0, yer)
    oz["kutle_kg"], oz["kutle_Al_kg"], oz["kutle_tablo"] = kutle(u)
    oz["parca_sayisi"] = len(u); oz["parca_cesidi"] = len({e.no for e in u})
    oz["bilgi"] = {k: (float(v) if isinstance(v, (np.floating,)) else v) for k, v in bilgi.items() if not isinstance(v, dict)}
    if "makas" in bilgi:
        oz["bilgi"]["makas"] = {k: float(v) for k, v in bilgi["makas"].items()}
    for H in (K.H_UST, K.H_ALT):
        s, _ = set_(M, H, yer)
        u_ = s[:len(s) // 2]
        ck, pim = cakisma(u_)
        oz["poz"][f"H{int(H)}"] = {"zarf": zarf(s), "yuk_zarfi": yuk_zarfi(s, H), "catal_acikligi_ihlal": acik_kontrol(s),
                                   "cakisma": ck, "pim_delik_temasi": pim}
        if step:
            step_yaz(s, os.path.join(out, "step", f"{ad}_{yer}_set_H{int(H)}.step"))
    oz["zarf"] = oz["poz"]["H1750"]["zarf"]
    oz["eksik_kalemler"] = ("R4: modelde kaba blok VAR: taban pençesi DK-06, üst başlık pençesi DK-07, bowden statik yolu MN-06 + terazi + tetik MN-08, uç tapaları TP-01/02, yaylar MN-07. HÂLÂ YOK: tetik iç mekanizması, cıvata/somun, kaynak dikişi, X/kol kilitleri, yatay kol orta eki KL-02 (TAHMİN +0,8–1,2 kg)" if yer == "A" else "CAD kütlesinde yok: bowden, yay, cıvata, pençe, kaynak (İ-59)")
    oz["yuk_zarfi_notu"] = "A yerleşiminde köşe kolonu (≈ 70×70, bilezikte ≈ 80) yük zarfına girer: ihlal değil, Sami seçeneği 2'nin bedeli (İ-60)" if yer == "A" else "B: yük zarfı serbest (yük kenara kadar)"
    k, _ = M.unite(K.H_ALT, yer, katli=True)
    ck, pim = cakisma(k)
    oz["katli"] = katli_olcu(k); oz["katli"]["cakisma"] = ck
    if step:
        step_yaz(k, os.path.join(out, "step", f"{ad}_{yer}_unite_katli.step"))
    if render:
        oz["render"] = [os.path.relpath(p, os.path.dirname(K.CAD)) for p in renderler(ad, M, yer, out, oz)]
    oz["sure_s"] = round(time.time() - t0, 1)
    json.dump(oz, open(os.path.join(out, "ozet.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: oz[k] for k in ("konsept", "yerlesim", "kutle_kg", "kutle_Al_kg", "parca_sayisi", "parca_cesidi", "zarf", "katli")}, ensure_ascii=False))
    for p_, v in oz["poz"].items():
        print("  ", p_, "yük zarfı", v["yuk_zarfi"], "| çatal", len(v["catal_acikligi_ihlal"]), "| çakışma", v["cakisma"][:4], "pim", v["pim_delik_temasi"])
    print("   katlı çakışma", oz["katli"]["cakisma"][:4], "süre", oz["sure_s"])
    return oz


if __name__ == "__main__":
    adlar = [a for a in sys.argv[1:] if a.startswith("SK-")] or list(KONSEPT)
    yer = sys.argv[sys.argv.index("--yer") + 1] if "--yer" in sys.argv else "A"
    for a in adlar:
        for y in yer:
            kos(a, y, render="--render" in sys.argv, step="--step" in sys.argv)
