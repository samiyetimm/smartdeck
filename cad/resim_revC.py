"""Rev C resim seti (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP YOK). Kerem KARAR 2026-12-04 (kararlar.md),
denetim-2026-12-04 (K-1…K-4, D-1/D-2/D-3/D-5, Ç-1), Deniz revC_detay 2026-12-05.
Sayfa 1: SD-DK-02 rev C (iç boru □65×2 L997: 7 kademe Ø16,5 + başlık pimi 2× Ø10,5) — katı ağdan vektör görünüş.
Sayfa 2: SD-BK-03 rev C (manşonlu bacak kulağı: halka z 3–183, taban plakasına kaynak, sac t 3,0 −0/+0,2).
Çalıştır: python3 cad/resim_revC.py → cad/cikti/V2/revB/resim/SD-revC_teknik_resim.pdf (+ PNG)"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
assert P.SET_REV in ("C", "D") and P.DIKME_REV == "B"
REVD = P.SET_REV == "D"   # rev D (2026-12-06): yalnız SD-DK-02 sayfası (K-26 □64,5×2,5)
import ag as AG
from resim import Sayfa, donustur, PdfPages
from _ortak import yukle, RESIM
import resim_revB as RB
from resim_DK03 import Gor, ciz_gor, ciz_kesit, notlar as notlar2, fmt, gorsel_ekle, STEP_NOTU
from resim_KL import iso

TARIH = "2026-12-06" if REVD else "2026-12-05"
KONTROL = os.environ.get("SD_KONTROL_REVC", "(Kerem bekliyor)")
BS = fmt(P.DK2_B, 1) + " ±0,25"   # dış ölçü etiketi
REF = "V2 · şartname v1.7 · a2.0" if REVD else "V2 · şartname v1.6 · a1.9"
DK2 = yukle("SD-DK-02")


def antet(S, d, n, top, rev):
    S.tablo(230, 64 + 4.4 * (len(rev) + 2) + 0.5, [("Rev", 12), ("Tarih", 24), ("Değişiklik", 116), ("Yapan", 28)],
            [list(r) for r in rev], h=2.1, sh=4.4, baslik="Revizyonlar")
    a = {"rev": rev[-1][0], "tarih": TARIH, "kontrol": KONTROL, "onay": "— (Sami)", "durum": "denetim bekliyor",
         "ref": REF, "sayfa": f"{n}/{top}", "cizen": "E. Kaya"}
    a.update(d)
    RB._ANTET0(S, a)          # rev B yamasını (ref v1.4) atla


# 1. açı: tüp ekseni z yatay. ÖN = −x'ten (sağ +z, yukarı +y) → Ø16,5 delikler daire; ÜST = +y'den (önün altında,
# yukarı +x); SOL = −z'den (alt uç; önün sağında).
VF = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))
VT = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
VL = ((-1, 0, 0), (0, 1, 0), (0, 0, -1))


def sayfa_DK02(pdf, n, top):
    S = Sayfa(); S.cerceve()
    a = DK2.ag(renkli=False); b = P.DK2_B; L = P.DK2_L; c = b / 2
    kg = AG.hacim(a) * P.RHO
    s5 = 0.2
    GF = Gor(VF, (30, 258), s5); GT = Gor(VT, (30, 222), s5); GL = Gor(VL, (255, 258), s5)
    ciz_gor(S, [a], GF, VF, px=10.0); ciz_gor(S, [a], GT, VT, px=10.0); ciz_gor(S, [a], GL, VL, px=10.0)
    S.gorunus_adi((GF(0, c, L / 2)[0], 243), "Ön (−x'ten)  1:5", 3.2)
    S.gorunus_adi((GT(0, 0, L / 2)[0], 214), "Üst (+y'den)  1:5", 3.2)
    S.gorunus_adi((GL(c, c, 0)[0], 250), "Sol 1:5", 3.0)
    S.olcu(GF(0, 0, 0), GF(0, 0, L), -6, "997 ±1", "yatay", h=3.0)
    S.eksen(GF(0, c, -4), GF(0, c, L + 4))
    zs = DK2.delik_z()
    for k, z in enumerate(zs):
        S.eksen(GF(0, c - 9, z), GF(0, c + 9, z))
    S.olcu(GF(0, b, L), GF(0, b, zs[0]), 4, "92", "yatay", h=2.6)
    S.olcu(GF(0, b, zs[1]), GF(0, b, zs[0]), 4, "125", "yatay", h=2.6)
    S.olcu(GF(0, b, zs[-1]), GF(0, b, L), 10, "842 (= 92 + 6×125) ±0,3 birikimsiz", "yatay", h=2.6)
    zp = L + P.DK3_PIM_Z
    S.olcu(GT(0, 0, zp), GT(0, 0, L), -5, "21 ±0,3", "yatay", h=2.6)
    S.kesit_izi(GF(0, -10, zp), GF(0, b + 10, zp), "A", np.array([-1.0, 0]))
    S.kesit_izi(GF(0, -10, zs[0]), GF(0, b + 10, zs[0]), "B", np.array([-1.0, 0]))
    # Kesit A–A 1:1 (z = 976): başlık pimi delikleri ±y
    GA = Gor(VL, (60 + c, 165 - c), 1.0)
    ga = _kesit_parca(zp)[0]
    ciz_kesit(S, [ga], GA, VL, (0, 0, zp), (0, 0, -1), px=8.0)
    S.gorunus_adi((GA(c, c, zp)[0], 202), "Kesit A–A  1:1 (üstten 21)", 3.2)
    S.olcu(GA(0, 0, zp), GA(b, 0, zp), -5, BS, "yatay", h=2.8)
    S.olcu(GA(0, 0, zp), GA(0, b, zp), -5, BS, "dusey", h=2.8)
    S.kilavuz(GA(c, b, zp), GA(c, b, zp) + [8, 16], "2× Ø10,5 +0,2/0 (±y)", h=2.6)
    S.kilavuz(GA(b, 4, zp), GA(b, 4, zp) + [6, -18], "t" + fmt(P.DK2_T, 1) + "; R_dış " + fmt(P.DK2_RO, 0), h=2.6)
    # Kesit B–B 1:1 (H1000 deliği): Ø16,5 ±x
    GB = Gor(VL, (165 + c, 165 - c), 1.0)
    gb = _kesit_parca(zs[0])[0]
    ciz_kesit(S, [gb], GB, VL, (0, 0, zs[0]), (0, 0, -1), px=8.0)
    S.gorunus_adi((GB(c, c, zs[0])[0], 202), "Kesit B–B  1:1 (H1000 deliği)", 3.2)
    S.olcu(GB(0, 0, zs[0]), GB(b, 0, zs[0]), -5, BS, "yatay", h=2.8)
    S.kilavuz(GB(0, c - 12, zs[0]), GB(0, c - 12, zs[0]) + [10, -36], "2× Ø16,5 +0,2/0 (±x), eş eksen Ø0,2", h=2.6)
    # delik tablosu
    rows = [[f"D{k+1}", "16,5 +0,2/0", "±x", f"{P.DK2_DELIK_UST[k]:.0f} ±0,3", f"{z:.0f}", f"H{1000 + 125 * k}",
             P.RAL_NO[k]] for k, z in enumerate(zs)]
    rows.append(["D8", "10,5 +0,2/0", "±y", "21 ±0,3", f"{zp:.0f}", "başlık pimi (rev C)", "—"])
    S.tablo(25, 112, [("Delik", 12), ("Ø", 22), ("Yüz", 10), ("Üst uçtan", 22), ("z (alttan)", 18),
                      ("Kademe", 30), ("RAL bant", 16)], rows, h=2.2, sh=4.4,
            baslik="Delik tablosu (her satır 2 delik, eş eksen Ø0,2; 20 mm RAL bant)")
    S.tablo(232, 244, [("No", 8), ("Kalem", 78), ("Ad.", 8), ("Malzeme", 54), ("kg", 18)],
            [["1", "Boru □" + fmt(P.DK2_B, 1) + "×" + fmt(P.DK2_T, 1) + " L997, 8 çift delik", "1",
              "S350GD+Z275 EN 10346" if not REVD else "EN 10305-5 özel, S355 (TAHMİN)", fmt(kg)]],
            h=2.3, sh=5.0, baslik="Kalem listesi")
    if REVD:
        notlar2(S, 232, 223, [
            "1. Rev D (Kerem KARAR K-26, 2026-12-05): kesit □65×2 → □64,5×2,5 (EN 10305-5 özel ölçü,",
            "   ±0,25, R_dış 2t = 5); dikme S_b H1750 2,24 → ≈ 2,73 (Deniz, yeniden koşuluyor). Delik",
            "   konumları rev C ile aynı. Başlık iç tapası □60×3 → □55×3 (SD-DK-03A/B rev D).",
            "2. Kademe delikleri Ø16,5 +0,2/0 (pim SD-PM-01 Ø16 h11; boşluk 0,50…0,81), üst uçtan",
            "   92 + k·125, k = 0 (H1000, RAL 9016) … 6 (H1750, RAL 9005); konum ±0,3 birikimsiz.",
            "3. Teleskop: dış □70×2 iç 66 ↔ □64,5 → çap boşluğu nom. 1,5, min 0,52 (dış ±0,25, t ±%10,",
            "   Z275), maks 2,4; Elif R-11 (Zn–Zn ≥ 0,5) sağlanır. Doğrusallık ≤ 0,3/1000; kaynak",
            "   sonrası dış boruda □65,3 tam boy mastar geçmeli (SD-DA-00/DB-00 notu, Ç-1).",
            "4. Başlık pimi delikleri üst uçtan 21'de 2× Ø10,5 (±y), SD-PM-12 buton kilidi (rev C).",
            "5. Alt uç H1000'de taban plakasına oturur (z 3, sert dayama).",
            "6. Genel tolerans ISO 2768-mK; kenarlar ISO 13715 −0,3 (çapaksız).",
            "7. Ayşe B4 (2026-12-06): '9 çift delik' → 8 çift (7× Ø16,5 + 1× Ø10,5) düzeltildi.",
            *["8. " + w if k == 0 else "   " + w for k, w in enumerate(__import__("textwrap").wrap(STEP_NOTU, 80))],], h=2.1, baslik="Notlar", ara=3.3)
    else:
        notlar2(S, 232, 223, [
            "1. Rev C (Kerem KARAR a1.9-2c, 2026-12-04): üst uçtan 21'de 2× Ø10,5 (±y) — SD-DK-03",
            "   başlığı SD-PM-12 V-yaylı buton kilidiyle iç boruya bağlanır (başlık iç boruya kaynaklı DEĞİL).",
            "2. Kademe delikleri Ø16,5 +0,2/0 (pim SD-PM-01 Ø16 h11; boşluk 0,50…0,81), üst uçtan",
            "   92 + k·125, k = 0 (H1000, RAL 9016) … 6 (H1750, RAL 9005); konum ±0,3 birikimsiz.",
            "3. Teleskop (Ç-1, K-1 KARAR): dış □70×2 iç 66 ↔ □65 → 0,5/taraf nominal; boru dış ölçü",
            "   ±0,25 (EN 10305-5 özel, TAHMİN), doğrusallık ≤ 0,3/1000; 'min 0,02' notu yerine",
            "   kaynak sonrası dış boruda □65,3 tam boy mastar geçmeli (SD-DA-00/DB-00 notu).",
            "4. Alt uç H1000'de taban plakasına oturur (z 3, sert dayama).",
            "5. Genel tolerans ISO 2768-mK; kenarlar ISO 13715 −0,3 (çapaksız); delikler",
            "   delme/lazer sonrası çapak alınır, Z275 kesik kenarı rötuş gerekmez (TAHMİN).",
            "6. D-1: teknik referans v1.6 · a1.9 (rev B antetinde v1.4 · a1.7 idi).",
            "7. " + STEP_NOTU[:64], "   " + STEP_NOTU[64:],], h=2.1, baslik="Notlar", ara=3.3)
    gorsel_ekle(S, iso({"a": DK2.ag()}, "SD-DK-02_rev" + P.SET_REV, elev=26, azim=-55), 160, 14, 68, 50)
    S.yazi((160, 66), "Bilgi görünüşü (ölçeksiz)", 2.4)
    revs = [("A", "2026-11-30", "İlk yayın □55×2, Ø14,5", "E. Kaya"),
            ("B", "2026-12-02", "□65×2, Ø16,5 (v1.3 kararları)", "E. Kaya"),
            ("C", "2026-12-05", "Başlık pimi 2× Ø10,5 üstten 21; Ç-1 mastar/doğrusallık; ref v1.6·a1.9", "E. Kaya")]
    if REVD:
        revs.append(("D", TARIH, "K-26: □64,5×2,5 (EN 10305-5 özel); B4 metin; ref v1.7·a2.0", "E. Kaya"))
    antet(S, {"no": "SD-DK-02", "ad": "Dikme iç boru", "ek": "□" + fmt(P.DK2_B, 1) + "×" + fmt(P.DK2_T, 1) + " L997 · 7× Ø16,5 + 2× Ø10,5 · A/B ortak",
              "malzeme": "S355 EN 10305-5 özel (TAHMİN)" if REVD else "S350GD+Z275 (EN 10346)",
              "yuzey": "Zn kaplama (Ç-7 açık, TAHMİN)" if REVD else "Sendzimir Z275", "kutle": fmt(kg) + " kg",
              "olcek": "1:5 / 1:1", "tip": "Parça resmi"}, n, top, revs)
    S.kaydet(pdf, os.path.join(RESIM, "SD-DK-02_revD.png" if REVD else "SD-DK-02_revC.png"))
    return kg


def _kesit_parca(z):
    """z çevresinde ±20 mm boru dilimi (kesit için, delikli)."""
    b = P.DK2_B
    pr, Sx, sab, yuz = AG.kare_profil(b, P.DK_RO, b / 2, b / 2)
    dl = []
    for zz in DK2.delik_z():
        if abs(zz - z) < 25:
            dl += [(yuz["-x"], zz - (z - 20), P.DK1_DELIK_D, 10.0), (yuz["+x"], zz - (z - 20), P.DK1_DELIK_D, 10.0)]
    zp = P.DK2_L + P.DK3_PIM_Z
    if abs(zp - z) < 25:
        dl += [(yuz[f], zp - (z - 20), P.XC_DELIK_D, 8.0) for f in ("-y", "+y")]
    a = AG.kalin_sac(pr, Sx, sab, 0.0, 40.0, [], P.DK2_T, dl, True, hs=4.0, hz=5.0, ad="SD-DK-02")
    a = a.tasi((0, 0, z - 20))
    return (a,)


def sayfa_BK03(pdf, n, top):
    """RB.sayfa_BK03 kaynağı, rev C metinleriyle (her yama tam bir kez)."""
    import inspect
    src = inspect.getsource(RB.sayfa_BK03)
    zb = P.Z_KULAK_BACAK - P.BK3_Z0
    yama = [
        ('S.olcu(T(A, 0), T(A, zb), -10, "140 ±0,3", yon="dusey")', f'S.olcu(T(A, 0), T(A, zb), -10, "{zb:.0f} ±0,3", yon="dusey")'),
        ('"Kesit G–G 1:1 (z = 140)"', f'"Kesit G–G 1:1 (parça z = {zb:.0f})"'),
        ('"Yarım manşon L73×3, L180"', '"Yarım manşon L73×3 L180 (t3 −0/+0,2)"'),
        ('S.yazi((T2(0, 0)[0], T2(0, 0)[1] - 17), "Delik 2× Ø10,5 +0,1/0 eş eksen (bkz. SD-BK-03-2)", 2.4)',
         'S.yazi((T2(0, 0)[0], T2(0, 0)[1] - 17), "Delik 2× Ø10,5 +0,1/0 eş eksen (bkz. SD-BK-03-2)", 2.4)\n'
         '    kaynak_sembol(S, T2(10, 0), T2(10, 0) + [-34, -12], "a2", "halka alt ucu–taban plakası (rev C)")'),
        ('''        "1. Kerem Yıldız KARAR 2026-12-02 (M-1): 2 mm boru yüzü kulak kuvvetini taşımıyor (Deniz v1.3: X 0,94, bacak 1,33, kaynak 1,61).",
        "    Yarım manşon borunun iç yüzlerine (+x, +y) oturur; A'da L kılıf SD-DA-01, B'de SD-BK-04 ile kapalı halka (alın dikişi a2).",''',
         '''        "1. Kerem KARAR 2026-12-02 (M-1) + REV C 2026-12-04: yarım manşon iç yüzlere (+x, +y) oturur; A'da L kılıf SD-DA-01,",
        "    B'de dış yarım manşon SD-BK-03-1 (SD-BK-04 İPTAL, M-3b) ile kapalı halka (alın dikişi a2).",'''),
        ('"2. A ve B\'de ORTAK (B\'de y aynası konumunda). X alt çatalı: A\'da 2× SD-BK-03-2 (+y yüzü, z 50); B\'de SD-BK-05 kaçık kutu çatal."',
         '"2. A ve B\'de ORTAK (B\'de y aynası). X alt çatalı: A\'da 2× SD-BK-03-2 (+y, z 50); B\'de SD-BK-05 rev C (x 60–64 / 116–120, X-4)."'),
        ('"3. Montajda manşon z = 10…190, bacak pimi z = 150; delik boru yüzünden 22 (= 3 + 19), kenar 18 ≥ 1,2·d0 = 12,6."',
         f'"3. REV C: manşon z {P.BK3_Z0:.0f}…{P.BK3_Z0 + P.BK3_L:.0f}, alt ucu SD-AY-01 üstüne oturur + a2 kaynak (R-15);",\n        "    bacak pimi z 150 (parça z {zb:.0f}); kenar 18 ≥ 1,2 d0."'),
        ('"5. Dayanım el hesabı (Kerem, TAHMİN): boru yüzü X ≈ 2,7, bacak ≈ 3,9; kaynak ≈ 3,2 — Deniz doğrulaması bekliyor."',
         '"5. Deniz 2026-12-05 (revC_detay, t_cor): X kulak yüzü rev B 1,78 RED → rev C 2,08 (kaynaksız)",\n        "    / 2,87 (taban kaynaklı); bacak 3,11, kaynak 4,72."'),
        ('"olcek": "1:2 (1:1)", "tip": "Parça resmi (kaynaklı)", "rev": "A"}, sayfa_no, toplam)',
         '"olcek": "1:2 (1:1)", "tip": "Parça resmi (kaynaklı)", "rev": "C", "tarih": TARIH, "kontrol": KONTROL}, sayfa_no, toplam)'),
        ('S.kaydet(pdf, os.path.join(RESIM, "SD-BK-03.png"))', 'S.kaydet(pdf, os.path.join(RESIM, "SD-BK-03_revC.png"))'),
        ('    S = Sayfa(); S.cerceve()\n', '    S = Sayfa(); S.cerceve()\n    S.tablo(230, 64 + 4.4 * 4 + 0.5, [("Rev", 12), ("Tarih", 24), ("Değişiklik", 116), ("Yapan", 28)], REVS, h=2.1, sh=4.4, baslik="Revizyonlar")\n'),
    ]
    for a, b in yama:
        assert src.count(a) == 1, a
        src = src.replace(a, b)
    src = src.replace("def sayfa_BK03(", "def _bk03c(")
    g = dict(RB.__dict__)
    g["antet"] = lambda S, d, sn, tp: RB._ANTET0(S, {**{"rev": "C", "tarih": TARIH, "kontrol": KONTROL, "onay": "— (Sami)",
                                                        "durum": "denetim bekliyor", "ref": REF, "sayfa": f"{sn}/{tp}",
                                                        "cizen": "E. Kaya"}, **d})
    g["TARIH"] = TARIH; g["KONTROL"] = KONTROL
    g["REVS"] = [["A", "2026-12-02", "İlk yayın (M-1 manşonlu kulak)", "E. Kaya"],
                 ["C", TARIH, "Halka z 10 → 3 + taban a2; t3 −0/+0,2; D-1/D-2 metin; R-15 değerleri", "E. Kaya"]]
    exec(compile(src, "resim_revB.sayfa_BK03 (rev C yaması)", "exec"), g)
    g["_bk03c"](pdf, n, top)


def main():
    if REVD:
        yol = os.path.join(RESIM, "SD-DK-02_revD_teknik_resim.pdf")
        with PdfPages(yol) as pdf:
            kg = sayfa_DK02(pdf, 1, 1)
        print(yol, round(kg, 3))
        return
    yol = os.path.join(RESIM, "SD-revC_teknik_resim.pdf")
    with PdfPages(yol) as pdf:
        kg = sayfa_DK02(pdf, 1, 2)
        sayfa_BK03(pdf, 2, 2)
    print(yol, round(kg, 3))


if __name__ == "__main__":
    main()
