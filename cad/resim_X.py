"""X çaprazı teknik resim seti (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP YOK). Vektör görünüş: cad/teknik.py.
Sayfa 1: SD-XC-01 dış kademe (kaynaklı alt grup) — 1:5 ön/üst/sol + Kesit A–A 1:1 (alt uç, kaçık burç, R17) + Kesit B–B 1:1
         (boru kesiti, kademe deliği) + kademe delik tablosu (7 H + katlı, RAL) + kalem listesi.
Sayfa 2: SD-XC-00 X kolu alt montajı (H1000 pozunda) — 1:5 ön/üst, balon, parça listesi, her H için ölçü zinciri tablosu.
Kol yerel çerçevesi: a = pim ekseni (x), n = kol düzleminde dik (alt dikmeden uzaklaşan), s = boru ekseni.
Çalıştır: python3 cad/resim_X.py → cad/cikti/V2/revB/resim/SD-XC_teknik_resim.pdf (+ PNG)"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
import teknik as TK
from resim import Sayfa, PdfPages
from _ortak import RESIM, yukle
import _teleskop as TL
from resim_DK03 import Gor, ciz_gor, ciz_kesit, notlar, fmt, gorsel_ekle, STEP_NOTU, kaynak_sembol

TARIH = "2026-12-04"
KONTROL = os.environ.get("SD_KONTROL_X", "K. Yıldız")   # Kerem X 2. tur KARAR 2026-12-04: ÇİZİM
DURUM = os.environ.get("SD_DURUM_X", "denetim bekliyor")
REF = "V2 · şartname v1.6 · a1.9"
XC1, XC2, XC3, XC0 = (yukle(n) for n in ("SD-XC-01", "SD-XC-02", "SD-XC-03", "SD-XC-00"))

VF = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))     # ön: −a'dan, sağ = +s, yukarı = +n
VT = ((0, 0, 1), (1, 0, 0), (0, 1, 0))      # üst: +n'den (önün altında), yukarı = +a
VL = ((-1, 0, 0), (0, 1, 0), (0, 0, -1))    # sol: −s'den (önün sağında)


def antet(S, d, n, top):
    a = {"rev": "A", "tarih": TARIH, "kontrol": KONTROL, "onay": "— (Sami)", "durum": DURUM, "ref": REF,
         "sayfa": f"{n}/{top}", "cizen": "E. Kaya"}
    a.update(d); S.antet(a)


def kg_(p, *on):
    return sum(AG.hacim(v) for k, v in p.items() if (not on or any(k.startswith(e) for e in on))) * P.RHO


def sayfa_xc01(pdf, n, top):
    S = Sayfa(); S.cerceve()
    p = XC1.kur(); ag_ = list(p.values())
    (b, t), L1 = TL.x_kademeler()[0], P.XC_L[0]
    R1 = b / 2 - P.BK1_KACIK; kc = P.BK1_KACIK
    s5 = 0.2
    GF = Gor(VF, (48 + R1 * s5, 252), s5); GT = Gor(VT, (48 + R1 * s5, 222), s5); GL = Gor(VL, (215, 252), s5)
    ciz_gor(S, ag_, GF, VF, px=4.0); ciz_gor(S, ag_, GT, VT, px=4.0); ciz_gor(S, ag_, GL, VL, px=6.0)
    S.gorunus_adi((GF(0, 0, 350)[0], 266), "Ön (−a'dan)  1:5", 3.6)
    S.gorunus_adi((GT(0, 0, 350)[0], 207), "Üst (+n'den)  1:5", 3.6)
    S.gorunus_adi((GL(0, 0, 0)[0], 266), "Sol  1:5", 3.6)
    S.olcu(GF(0, -25, -R1), GF(0, -25, L1 - R1), -8, "720 ±1", "yatay")
    S.olcu(GF(0, 25, -R1), GF(0, 25, 0), 5, f"{R1:.0f}", "yatay")
    S.eksen(GF(0, -kc, -6), GF(0, -kc, 6)); S.eksen(GF(0, -kc - 6, 0), GF(0, -kc + 6, 0))
    S.eksen(GF(0, 0, -R1 - 4), GF(0, 0, L1 - R1 + 4))
    # üst görünüşte kademe delikleri ve renk bantları (konum tablodan)
    d = TL.x_delikler()
    S.olcu(GT(25, 25, -R1), GT(25, 25, d["H1000"]["k1_delik"] - R1), 6, "k1 (tablo)", "yatay")
    # Kesit A–A 1:1 (a = 0, −a'dan bakış, a < 0 kaldırılır), alt uç bölgesi
    uc = {k: v for k, v in p.items() if "alt uç" in k or "burç" in k}
    kisa = TL.boru(b, t, R1, 85.0, ad="SD-XC-01", renk=XC1.RENK)
    agA = list(uc.values()) + [kisa]
    GA = Gor(VF, (70, 160), 1.0)
    ciz_kesit(S, agA, GA, VF, (0, 0, 0), (-1, 0, 0), px=8.0)
    S.gorunus_adi((GA(0, 0, 30)[0], 196), "Kesit A–A  1:1 (a = 0)", 3.6)
    # kırık çizgisi s = 85
    z = [GA(0, -30, 85) + [0, 0], GA(0, -8, 85) + [2, 0], GA(0, 0, 85) + [-2, 2], GA(0, 8, 85) + [2, 0], GA(0, 30, 85)]
    S.cizgi(z, "ince")
    S.olcu(GA(0, 25, -R1), GA(0, 25, 0), 6, f"{R1:.0f}", "yatay")
    S.olcu(GA(0, -25, 0), GA(0, -kc, 0), 6, f"{R1:.0f}", "dusey") if False else None
    S.olcu(GA(0, -kc, 40), GA(0, 0, 40), 0, "", "dusey") if False else None
    S.olcu(GA(0, -25, 60), GA(0, 25, 60), -14, "□50×2,5", "dusey")
    S.olcu(GA(0, -kc, -R1), GA(0, 0, -R1), 10, f"{kc:.0f} (kaçıklık)", "dusey")
    S.olcu(GA(0, -25, 30), GA(0, -kc, 30), -0, "", None) if False else None
    S.olcu(GA(0, -25, -R1), GA(0, -kc, -R1), 18, f"{R1:.0f}", "dusey")
    S.cap(GA(0, -kc, 0), R1, f"R{R1:.0f}", aci=225, uzun=10)
    S.kilavuz(GA(0, -kc + 5, 5), GA(0, -kc, 0) + [44, -34], "SD-BK-01-1 burç Ø16×2,75\n(Ø10,5 +0,2/0), L50")
    S.kilavuz(GA(0, 10, -R1 + 1), GA(0, 10, -R1) + [4, -52], "uç plakası t2,5")
    kaynak_sembol(S, GA(0, -kc, 8), GA(0, -kc, 8) + [60, 40], "a1,7", "burç çevresi, 2 yüz")
    # Kesit B–B 1:1 (s = k1 H1000 deliği, −s'den)
    sB = d["H1000"]["k1_delik"] - R1
    GB = Gor(VL, (200, 160), 1.0)
    govde = TL.boru(b, t, sB - 30, sB + 30, delik_n=[sB], ad="SD-XC-01", renk=XC1.RENK)
    ciz_kesit(S, [govde], GB, VL, (0, 0, sB), (0, 0, -1), px=8.0)
    S.gorunus_adi((GB(0, 0, 0)[0], 196), "Kesit B–B  1:1", 3.6)
    S.olcu(GB(-25, 25, sB), GB(25, 25, sB), 6, "50 ±0,25", "yatay")
    S.olcu(GB(25, -25, sB), GB(25, 25, sB), -8, "50 ±0,25", "dusey")
    S.kilavuz(GB(0, 25, sB), GB(0, 25, sB) + [30, 4], "2× Ø10,5 +0,2/0 (±n)\neş eksen Ø0,2")
    S.kilavuz(GB(20, -25, sB), GB(20, -25, sB) + [6, -14], "t 2,5; R_dış 5")
    S.kesit_izi(GF(0, -40, sB), GF(0, 40, sB), "B", np.array([-1.0, 0]))
    # delik tablosu
    rows = []
    for k, v in d.items():
        rows.append([k, v["ral"], fmt(v["k1_delik"], 1) + " ±0,3", fmt(v["L"], 1), fmt(v["bindirme12"], 0)])
    S.tablo(25, 112, [("Kademe", 18), ("RAL bant", 20), ("Delik, alt uçtan (s)", 40), ("L_X pim–pim", 28),
                      ("Bindirme 1–2", 30)], rows, h=2.3, sh=4.7,
            baslik="Kademe delikleri (pim 1, ±n yüzleri, Ø10,5 +0,2/0, birikimsiz)")
    # kalem listesi
    m = lambda *e: fmt(kg_(p, *e))
    S.tablo(230, 136, [("No", 8), ("Kalem", 70), ("Ad.", 8), ("Malzeme", 64), ("kg", 16)],
            [["1", "Boru □50×2,5 L686 (s 17…703)", "1", "EN 10305-5 S355 (TAHMİN)", m("SD-XC-01 boru")],
             ["2", "x-duvar R17 (lazer, boru ucu)", "2", "boru ile tek parça*", m("SD-XC-01 alt uç x-duvar")],
             ["3", "n+ / n− duvar ucu", "2", "boru ile tek parça*", m("SD-XC-01 alt uç n")],
             ["4", "Uç plakası t2,5", "1", "S355MC", m("SD-XC-01 alt uç uç plakası")],
             ["5", "SD-BK-01-1 burç Ø16×2,75 L50", "1", "E355 EN 10305-1", m("SD-BK-01-1")],
             ["", "SD-XC-01 kaynaklı (toplam)", "", "", fmt(kg_(p))]], h=2.3, sh=5.0, baslik="Kalem listesi")
    notlar(S, 232, 268, [
        "1. Kesitler P.XC_B0/XC_T/XC_L (Kerem KARAR a1.9-1: □50/44/38×2,5, adım 6).",
        "2. Alt uç (a1.9-3): burç boru ekseninden 8 dikme tarafına kaçık; dikme",
        "   tarafında uç R17 (pim merkezli) → katlıda boru iç yüzü y ≥ 75.",
        "   *Uç profili lazer boru kesimi; modelde ayrı kalem olarak ölçüldü.",
        "3. Kademe delikleri H'ye göre hesaplıdır (a1.9-4, 25 mm perforasyon İPTAL):",
        "   alt uçtan s = L_X/2 − 280; her deliğin çevresinde 20 mm RAL bant",
        "   (dikme kademe rengi), katlı taşıma deliği RAL 7004 (gri).",
        "4. Pim 1: SD-XC-02 alt deliği (uçtan 40) ↔ bu delik; orada 3. kademe yok.",
        "5. Kaynak ISO 2553: burç–boru a1,7 (2 yüz), uç plakası a1,7 çevre (≤ 0,7·t = 1,75);",
        "   burç Ø10,5 kaynak sonrası raybalanır.",
        "6. Genel tolerans ISO 2768-mK; boru dış ölçü ±0,25, doğrusallık 1/1000",
        "   (EN 10305-5 TAHMİN); teleskop boşluğu 0,5/taraf (□45 iç ↔ □44).",
        "7. Yüzey: Zn-zengin boya rötuşu (TAHMİN, Ç-7 açık).",
        "8. B altında SD-BK-05 rev C (sırtsız) ile çalışır (Kerem KARAR 2026-12-04).",
        "8a. X-4 (Kerem KARAR): kol-1 × kol-2 aralığı 2 → 5 mm, kol-2 +3 mm (x 65–115) — rev C setinde.",
        "9. Dayanım: kaçıklık momenti 11,3 kN × 8 ≈ 90 N·m (R-15 dahil) — Deniz doğrulaması bekliyor.",
        "10. " + STEP_NOTU[:60], "    " + STEP_NOTU[60:],
    ], h=2.15, baslik="Notlar", ara=3.5)
    antet(S, {"no": "SD-XC-01", "ad": "X çaprazı dış kademe", "ek": "□50×2,5 L720, kaçık burçlu alt uç, H delikleri (8)",
              "malzeme": "S355 (EN 10305-5) + S355MC", "yuzey": "Zn-boya rötuşu (TAHMİN, Ç-7)",
              "kutle": fmt(kg_(p)) + " kg", "olcek": "1:5 / 1:1", "tip": "Parça resmi (kaynaklı)"}, n, top)
    S.kaydet(pdf, os.path.join(RESIM, "SD-XC-01.png"))
    return kg_(p)


def sayfa_xc00(pdf, n, top):
    S = Sayfa(); S.cerceve()
    p = XC0.kur_yerel("H1000"); ag_ = list(p.values())
    d = TL.x_delikler(); dd = d["H1000"]; L = dd["L"]
    s5 = 0.2
    GF = Gor(VF, (40, 228), s5); GT = Gor(VT, (40, 196), s5)
    ciz_gor(S, ag_, GF, VF, px=4.0); ciz_gor(S, ag_, GT, VT, px=4.0)
    S.gorunus_adi((GF(0, 0, L / 2)[0], 270), "Ön (−a'dan)  1:5 — H1000 pozu", 3.6)
    S.gorunus_adi((GT(0, 0, L / 2)[0], 180), "Üst (+n'den)  1:5", 3.6)
    S.olcu(GF(0, -40, 0), GF(0, -40, L), -6, f"L_X = {fmt(L, 1)} (pim–pim, H1000)", "yatay")
    e = P.XC_E_SABIT; b2 = dd["b2"]
    S.olcu(GF(0, 30, 0), GF(0, 30, b2 + e), 4, f"pim 1: {fmt(b2 + e, 1)}", "yatay")
    S.olcu(GF(0, 30, 0), GF(0, 30, b2 + P.XC_L[1] - e), 12, f"pim 2: {fmt(b2 + P.XC_L[1] - e, 1)}", "yatay")
    bal = [("1", "SD-XC-01 boru", 250, (0, 16)), ("2", "SD-XC-02", None, (0, 16)), ("3", "SD-XC-03 boru", None, (0, 16)),
           ("4", "SD-BK-01-1 burç (alt)", None, (-8, -16)), ("5", "SD-BK-01-1 burç (üst)", None, (8, -16)),
           ("6", "SD-PM-10 kademe 1", None, (0, -18)), ("7", "SD-PM-10 uç alt", None, (-14, 14))]
    for no, k, s_, dlt in bal:
        c = p[k].V.mean(0) if s_ is None else np.array([0, 0, s_])
        q = GF(*c); S.balon(q, q + np.array(dlt, float), no)
    # parça listesi
    m = lambda *e_: fmt(kg_(p, *e_))
    S.tablo(230, 136, [("No", 8), ("Parça no", 22), ("Ad", 66), ("Ad.", 8), ("Malzeme", 34), ("kg", 14)],
            [["1", "SD-XC-01", "Dış kademe □50×2,5 + burç", "1", "S355 / S355MC",
              m("SD-XC-01", "SD-BK-01-1 burç (alt)")],
             ["2", "SD-XC-02", "Orta kademe □44×2,5 L700", "1", "S355 (EN 10305-5)", m("SD-XC-02")],
             ["3", "SD-XC-03", "İç kademe □38×2,5 + burç", "1", "S355 / S355MC",
              m("SD-XC-03", "SD-BK-01-1 burç (üst)")],
             ["4/5", "SD-BK-01-1", "Burç Ø16×2,75 (1 ve 3 içinde)", "(2)", "E355", "—"],
             ["6", "SD-PM-10", "Bilyeli tutsak pim Ø10 (kademe)", "2", "C45 + ip", m("SD-PM-10 kademe")],
             ["7", "SD-PM-10", "Bilyeli tutsak pim Ø10 (uç)", "2", "C45 + ip", m("SD-PM-10 uç")],
             ["", "SD-XC-00", "X kolu alt montajı (ünitede ×2)", "", "", fmt(kg_(p))]], h=2.3, sh=5.0)
    # ölçü zinciri tablosu
    rows = [[k, v["ral"], fmt(v["L"], 1), fmt(v["b2"], 1), fmt(v["k1_delik"], 1), fmt(v["k3_delik"], 1),
             fmt(v["bindirme12"], 0), fmt(v["k3_alt_ust_pim1"], 0)] for k, v in d.items()]
    S.tablo(25, 170, [("Poz", 14), ("RAL", 12), ("L_X", 18), ("XC-02 alt (s)", 25), ("XC-01 deliği", 25),
                      ("XC-03 deliği", 25), ("Bindirme", 19), ("XC-03 alt − pim 1", 34)], rows, h=2.3, sh=4.8,
            baslik="Ölçü zinciri (a1.9-4): pimler y 92/708, alt z 50, üst z H − 30; delik alt uçtan ±0,3")
    # B-2: Kesit C–C 1:1, pim 1 bölgesi (a = 0 düzlemi, −a'dan): iki boru + pim + boşluk
    sp = b2 + e
    (b1_, t1_), (b2_, t2_) = TL.x_kademeler()[0], TL.x_kademeler()[1]
    kC = [TL.boru(b1_, t1_, sp - 40, sp + 40, delik_n=[sp], ad="SD-XC-01", renk=XC1.RENK),
          TL.boru(b2_, t2_, sp - 40, sp + 40, delik_n=[sp], ad="SD-XC-02", renk=XC2.RENK)]
    kC += [mm.dondur(AG.Rx(np.pi)).tasi((0, 0, sp)) for mm in TL.pim(b1_ + 6.0, "SD-PM-10")]
    GC = Gor(VF, (330 - sp, 215), 1.0)
    ciz_kesit(S, kC, GC, VF, (0, 0, 0), (-1, 0, 0), px=8.0)
    S.gorunus_adi((GC(0, 0, sp)[0], 262), "Kesit C–C  1:1 (pim 1, H1000)", 3.6)
    S.olcu(GC(0, 25, sp - 40), GC(0, 25, sp + 40), 8, "", "yatay") if False else None
    S.kilavuz(GC(0, -22, sp + 30), GC(0, -22, sp + 30) + [6, -46], "boşluk 0,5/taraf\n(□45 iç ↔ □44)")
    S.kilavuz(GC(0, -10, sp), GC(0, -10, sp) + [-30, -36], "SD-PM-10 Ø10 bilyeli\n(baş −n tarafında)")
    S.olcu(GC(0, -25, sp + 40), GC(0, 25, sp + 40), -8, "□50×2,5", "dusey")
    S.olcu(GC(0, -22, sp - 40), GC(0, 22, sp - 40), 8, "□44×2,5", "dusey")
    S.kesit_izi(GF(0, -30, sp), GF(0, 30, sp), "C", np.array([-1.0, 0]))
    notlar(S, 25, 112, [
        "1. Kol-1 (x 10–60): A altı → B üstü; kol-2 (x 62–112): B altı → A üstü; aynı alt montaj, z ekseni etrafında 180°.",
        "   Kesişimde 2 mm aralık, orta pim YOK (a1.9-5).",
        "2. Pim 1 = SD-XC-02 alt deliği ↔ SD-XC-01 H deliği; pim 2 = SD-XC-02 üst deliği ↔ SD-XC-03 H deliği. Her pim",
        "   yalnız iki borudan geçer (üçüncü kademe o kesitte yok: 'XC-03 alt − pim 1' > 0). Pim başları −n (alt dikme)",
        "   tarafında, halkalar düz → katlıda B dikmesine çarpmaz (cakisma_X.json: 3 poz, girişim 0).",
        "3. Uç pimleri SD-PM-10 Ø10, eksen a (x): alt uç SD-BK-03-2 (A) / SD-BK-05 rev C (B) çatalına (iç 52),",
        "   üst uç SD-DK-03-8 çatalına (iç 40). SD-BK-05 rev C: sırt kaldırıldı (X alt ucu y_l 75'e iner).",
        "4. Kütle modelden (pimler dahil); BOM (bom_V2_v13_D70, 3 kademe □50/45/40×2,46 L708) 6,71 kg → fark +%2.",
        "5. X-4 (Kerem KARAR 2026-12-04): kesişim aralığı 2 → 5 mm, kol-2 düzlemi +3 (x 65–115; BK-05 ve DK-03A çatalı) — rev C; R-8 ≥ 128.",
        "6. Genel tolerans ISO 2768-mK. " + STEP_NOTU,
    ], h=2.2, baslik="Notlar", ara=3.7)
    antet(S, {"no": "SD-XC-00", "ad": "X çaprazı kolu — alt montaj", "ek": "3 kademe □50/44/38×2,5, 4 pim; H1000 pozu",
              "malzeme": "parça listesi", "yuzey": "Zn-boya rötuşu (TAHMİN, Ç-7)",
              "kutle": fmt(kg_(p)) + " kg", "olcek": "1:5", "tip": "Alt montaj resmi"}, n, top)
    S.kaydet(pdf, os.path.join(RESIM, "SD-XC-00.png"))
    return kg_(p)


def sayfa_xc0203(pdf, n, top):
    """SD-XC-02 (orta) + SD-XC-03 (iç) parça resimleri — Kerem B-3."""
    S = Sayfa(); S.cerceve()
    s5 = 0.2; e = P.XC_E_SABIT
    p2 = XC2.kur(); p3 = XC3.kur(); d = TL.x_delikler()
    (b2_, t2_), L2 = TL.x_kademeler()[1], P.XC_L[1]
    (b3_, t3_), L3 = TL.x_kademeler()[2], P.XC_L[2]
    # --- XC-02
    F2 = Gor(VF, (40, 258), s5); T2 = Gor(VT, (40, 232), s5)
    ciz_gor(S, list(p2.values()), F2, VF, px=4.0); ciz_gor(S, list(p2.values()), T2, VT, px=4.0)
    S.gorunus_adi((F2(0, 0, 350)[0], 270), "SD-XC-02 — Ön 1:5", 3.4)
    S.gorunus_adi((T2(0, 0, 350)[0], 219), "Üst (+n'den) 1:5", 3.2)
    S.olcu(F2(0, -22, 0), F2(0, -22, L2), -9, "700 ±1", "yatay")
    S.olcu(T2(-22, 22, 0), T2(-22, 22, e), -10, "40 ±0,3", "yatay")
    S.olcu(T2(-22, 22, L2), T2(-22, 22, L2 - e), -10, "40 ±0,3", "yatay")
    E2 = Gor(VL, (215, 228), 1.0)
    g2 = TL.boru(b2_, t2_, e - 25, e + 25, delik_n=[e], ad="SD-XC-02", renk=XC2.RENK)
    ciz_kesit(S, [g2], E2, VL, (0, 0, e), (0, 0, -1), px=8.0)
    S.gorunus_adi((E2(0, 0, 0)[0], 262), "Kesit E–E 1:1", 3.4)
    S.olcu(E2(-22, 22, e), E2(22, 22, e), 5, "44 ±0,25", "yatay")
    S.olcu(E2(22, -22, e), E2(22, 22, e), -7, "44 ±0,25", "dusey")
    S.kilavuz(E2(0, 22, e), E2(0, 22, e) + [36, 2], "2× Ø10,5 +0,2/0\n(±n) eş eksen Ø0,2")
    S.kesit_izi(F2(0, -28, e), F2(0, 28, e), "E", np.array([-1.0, 0]))
    # --- XC-03
    F3 = Gor(VF, (40, 182), s5); T3 = Gor(VT, (40, 156), s5)
    ciz_gor(S, list(p3.values()), F3, VF, px=4.0); ciz_gor(S, list(p3.values()), T3, VT, px=4.0)
    S.gorunus_adi((F3(0, 0, 350)[0], 194), "SD-XC-03 — Ön 1:5", 3.4)
    S.gorunus_adi((T3(0, 0, 350)[0], 137), "Üst (+n'den) 1:5", 3.2)
    S.olcu(F3(0, -19, 0), F3(0, -19, L3), -9, "677 ±1 (pime)", "yatay")
    S.olcu(T3(-19, 19, 0), T3(-19, 19, d["H1000"]["k3_delik"]), -10, "k3 (tablo)", "yatay")
    # Kesit D–D üst uç 1:1 (a = 0)
    uc = {k: v for k, v in p3.items() if "üst uç" in k or "burç" in k}
    kisa = TL.boru(b3_, t3_, L3 - 19 - 55, L3 - 19, ad="SD-XC-03", renk=XC3.RENK)
    D3 = Gor(VF, (300 - L3, 168), 1.0)
    ciz_kesit(S, list(uc.values()) + [kisa], D3, VF, (0, 0, 0), (-1, 0, 0), px=8.0)
    S.gorunus_adi((D3(0, 0, L3 - 20)[0], 198), "Kesit D–D 1:1 (üst uç, a = 0)", 3.4)
    S.cap(D3(0, 0, L3), 19, "R19", aci=40, uzun=8)
    S.olcu(D3(0, -19, L3 - 74), D3(0, 19, L3 - 74), 8, "□38×2,5", "dusey")
    S.kilavuz(D3(0, 4, L3 + 4), D3(0, 0, L3) + [24, 30], "SD-BK-01-1 burç Ø16×2,75\nL38, eksende (kaçıklık 0);\nçatal SD-DK-03-8 iç 40")
    S.olcu(D3(0, -19, L3), D3(0, -19, L3 + 19), -7, "19", "yatay")
    # tablolar
    rows = [[k, v["ral"], fmt(v["k3_delik"], 1) + " ±0,3", fmt(v["bindirme23"], 0)] for k, v in d.items()]
    S.tablo(25, 132, [("Kademe", 18), ("RAL bant", 20), ("XC-03 deliği, alt uçtan", 44), ("Bindirme 2–3", 30)],
            rows, h=2.3, sh=4.7, baslik="SD-XC-03 kademe delikleri (pim 2, ±n, Ø10,5 +0,2/0)")
    S.tablo(232, 136, [("Parça", 22), ("Ad", 62), ("Malzeme", 52), ("kg", 16)],
            [["SD-XC-02", "Orta kademe □44×2,5 L700, 2 delik", "S355 EN 10305-5 (özel)", fmt(kg_(p2))],
             ["SD-XC-03", "İç kademe □38×2,5 + üst uç + burç", "S355 / S355MC / E355", fmt(kg_(p3))]],
            h=2.3, sh=5.0, baslik="Parça listesi (bu sayfa)")
    notlar(S, 25, 78, [
        "1. Kesitler a1.9-1: □44 ve □38 EN 10305-5 özel ölçü (üretilebilirlik riski Burak), t 2,5, adım 6 → 0,5/taraf.",
        "2. SD-XC-02 delikleri sabit (uçlardan 40): renk bandı YOK; alt delik pim 1, üst delik pim 2.",
        "3. SD-XC-03 delikleri H'ye göre (1000 − L_X/2), 20 mm RAL bandı; katlı taşıma deliği RAL 7004.",
        "4. Üst uç: x-duvarları R19 lazer kesim, n duvarları pim hizasında biter; burç a1,7 (2 yüz), kaynak sonrası rayba.",
        "5. Boru doğrusallığı 1/1000, dış ölçü ±0,25 (TAHMİN); delik konumu ±0,3 uçtan, birikimsiz.",
        "6. Genel tolerans ISO 2768-mK. Yüzey: Zn-zengin boya rötuşu (TAHMİN, Ç-7 açık).",
        "7. " + STEP_NOTU,
    ], h=2.2, baslik="Notlar", ara=3.6)
    antet(S, {"no": "SD-XC-02 / -03", "ad": "X çaprazı orta ve iç kademe", "ek": "□44×2,5 L700 · □38×2,5 L677 + üst uç",
              "malzeme": "S355 (EN 10305-5)", "yuzey": "Zn-boya rötuşu (TAHMİN, Ç-7)",
              "kutle": fmt(kg_(p2)) + " / " + fmt(kg_(p3)) + " kg", "olcek": "1:5 / 1:1", "tip": "Parça resmi"}, n, top)
    S.kaydet(pdf, os.path.join(RESIM, "SD-XC-02_03.png"))


def main():
    yol = os.path.join(RESIM, "SD-XC_teknik_resim.pdf")
    with PdfPages(yol) as pdf:
        m1 = sayfa_xc01(pdf, 1, 3)
        m0 = sayfa_xc00(pdf, 2, 3)
        sayfa_xc0203(pdf, 3, 3)
    print(yol, round(m1, 3), round(m0, 3))


if __name__ == "__main__":
    assert P.SET_REV == "B", "Bu rev B/2026-12-04 resim seti: rev C geometrisiyle karışmasın → SD_SET_REV=B ile çalıştır (Emre 2026-12-05)"
    main()
