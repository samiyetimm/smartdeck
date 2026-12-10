"""SmartDeck — tüm ölçüler ve tasarım katsayıları (tek kaynak).

Birimler: mm, N, MPa, kg.  Kaynaklar ve TAHMİN etiketleri: docs/sartname.md
Bu dosya hem cad/geometri.py hem analiz/ scriptleri tarafından kullanılır.
"""

import os as _os

# --- Palet (EUR, EPAL) ---------------------------------------------------
PALET_L = 1200.0      # x, uzun kenar
PALET_W = 800.0       # y, kısa kenar
PALET_H = 144.0       # yükseklik

# --- Yük ve ivmeler (sartname §5) ------------------------------------------
G = 9.81
M_UST = 750.0         # kg, üst palet + yük (TAHMİN: palet dahil — SAMİ KARARI)
C_ILERI = 0.8         # EN 12195-1, karayolu
C_GERI = 0.5
C_YANAL = 0.5
C_YANAL_DEVRILME = 0.6
# y yönünde (palet kısa kenarına dik) tasarım ivmesi. Varsayılan: palet her iki yönde
# yüklenebilir -> 0,8 g. Senaryo: yön etiketle sabitlenirse 0,5 g (SMARTDECK_CY=0.5).
C_Y_TASARIM = float(_os.environ.get("SMARTDECK_CY", 0.8))
C_DUSEY = 1.0
PHI_DIN = 2.0         # düşey dinamik katsayı (Ahlbeck 1971, hava süsp.)
PHI_DIN_DUYARLILIK = 2.75  # yaprak yay
E_X = 200.0           # eksantriklik, mm (TAHMİN, kenar/6)
E_Y = 133.0
H_G_MIN = 500.0       # üst yük ağırlık merkezi, üst palet tahtası üstünden (TAHMİN)
MU_SURTUNME = 0.20    # ahşap–galvanizli çelik (TAHMİN)
F_FORKLIFT = 2000.0   # N, LC7a (TAHMİN)

# --- Emniyet hedefleri (CLAUDE.md) -----------------------------------------
SF_STATIK = 2.0
SF_BURKULMA = 3.0
UNITE_MAKS_KG = 12.0

# --- Malzeme ---------------------------------------------------------------
E_MOD = 210000.0      # MPa
NU = 0.3
G_MOD = E_MOD / (2 * (1 + NU))
RHO = 7.85e-6         # kg/mm3
FY_BORU = float(_os.environ.get("SMARTDECK_FY", 350.0))  # S350GD+Z275 (EN 10346); duyarlılık: S550GD -> 550
FY_PIM = 340.0        # C45+N pim (TAHMİN, malzeme sertifikasıyla doğrulanacak)

# --- Yükseklik kademeleri (sartname §3.3) ----------------------------------
H_KADEMELER = [1000, 1125, 1250, 1375, 1500, 1625, 1750]
RENKLER = ["beyaz", "sarı", "turuncu", "kırmızı", "mavi", "yeşil", "siyah"]

# --- Perforasyon -----------------------------------------------------------
PERF_D = 10.5         # mm delik çapı (Ø10 pim + 0,5)
PERF_ADIM = 25.0      # mm delik adımı (dört yüzde aynı seviyede)

# --- Analiz yöntemi v1.2 (docs/sartname.md §13) -------------------------------
# YONTEM = "v1.1": eski kontroller (L/1000 + tek kırık, 1,5·fy·d·t, nominal t) — yalnız karşılaştırma için.
YONTEM = _os.environ.get("SMARTDECK_YONTEM", "v1.2")
T_KAPLAMA = 0.04      # mm, Z275 kaplama payı: tasarım t = t_nom − 0,04 (G4)
FU_BORU = 420.0       # MPa, S350GD f_u (EN 1993-1-3 Tablo 3.1a, doğrulanmalı)
FU_PIM = 600.0        # MPa, C45 pim f_up (TAHMİN, §13.3 P1)
GAMMA_FU = 1.25       # f_u tabanlı modlarda dayanım azaltması (G2)
DIKME_KADEME_ADIM = 125.0   # mm, dikme iç borusunda yalnız H kademe delikleri (§13.3)
E1_DIKME = 45.0       # mm, uç mesafesi dikme (d0 = 14,5)
E1_D10 = 32.0         # mm, uç mesafesi Ø10 grupları
DELTA_TOL_DB = 0.25   # mm, dış ölçü toleransı (EN 10305-5, TAHMİN)


def t_tasarim(t_nom):
    """G4: kesit/delik/pim hesaplarında kullanılan et kalınlığı."""
    return t_nom - T_KAPLAMA if YONTEM == "v1.2" else t_nom


def delta_max(t_nom, adim=5.0):
    """§13.8: tolerans dahil en büyük teleskop çap boşluğu (kusur ve pim eğilmesi)."""
    if YONTEM != "v1.2":
        return adim - 2 * t_nom
    return adim + 2 * DELTA_TOL_DB - 2 * 0.9 * t_nom


def sinif_siniri(fy=None):
    """G5: kare boru basınç iç parça sınıf 3 sınırı c/t ≤ 42ε, c = b − 3t."""
    fy = FY_BORU if fy is None else fy
    return 42.0 * (235.0 / fy) ** 0.5

# --- Bağlantı detay sabitleri (V1 geometrisi) -------------------------------
Z_X_ALT = 100.0       # X çaprazın dikmeye alt bağlantı yüksekliği
DZ_X_UST = 60.0       # X çapraz üst bağlantısı tepe altından
Z_DIYAG_ALT = 150.0   # uzun kenar diyagonal kolun A dikmesine alt bağlantısı
K_MENTESE = 1.0e3     # Nmm/rad, pim mafsalı yay sabiti (sayısal, ~serbest)

# --- Sabit parça kütleleri (TAHMİN; BOM'da kesinleşecek) --------------------
EK_KUTLE_UNITE = {
    "L köşe pabucu 50x50x3, 300 mm (A dikmesi)": 0.70,
    "ayak taban plakaları 2x (100x80x3)": 0.38,
    "ayak pençesi AK1 2x (alt palete ankraj, sartname §6A)": 1.50,
    "pimler + klipsler (~12 adet)": 0.60,
    "kol mafsal braketleri / kulaklar": 0.50,
    "durdurucu takozlar (üst palet tutma)": 0.30,
}


def teleskop(b, t, kademe, bindirme=150.0):
    """Teleskopik eleman tanımı: dış borudan içe doğru kesitler."""
    return {"b0": b, "t": t, "n": kademe, "bindirme": bindirme}


# --- Varyantlar --------------------------------------------------------------
# Her teleskopta kesitler dış boru b0'dan başlayıp her kademede 5 mm küçülür
# (ör. 40/35/30). t sabit. Böylece ortak boru ailesi kullanılır.
VARYANTLAR = {
    "V1": {
        "aciklama": "Şartname v1 başlangıç kesitleri: 2 kademeli dikme ve yatay kol, "
                    "3 kademeli X çapraz ve diyagonal kol. Tüm çubuklar boru (basınç alır).",
        "dikme": teleskop(40, 2.0, 2),
        "x_capraz": teleskop(30, 1.5, 3),
        "yatay_kol": teleskop(40, 2.0, 2),
        "diyag_kol": teleskop(35, 1.5, 3),
        "pim_kademe_d": 10.0,
        "pim_kol_d": 12.0,
    },
}

# Zincir gergi (kısa uç X yerine, yalnız çekme). G80 Ø6 kaldırma zinciri.
# Tüm değerler TAHMİN (tipik katalog değerleri; tedarikçi sertifikasıyla doğrulanacak).
ZINCIR_G80_6 = {"ad": "G80 Ø6 zincir", "A": 2 * 3.1416 * 3.0 ** 2, "E_oran": 0.5,
                "WLL": 11200.0, "kg_m": 0.80, "uc_kg": 0.25,
                "T0": 1000.0}  # ön gerilme N (zincir gerdirici ile, TAHMİN)

# Tarama tabanları (kesitler tarama ile seçilir; burada yalnız topoloji ve kademe sayıları)
TABANLAR = {
    "T-V1": {**VARYANTLAR["V1"], "aciklama": "V1 topolojisi, kesit optimizasyonu"},
    "T-K2": {"aciklama": "K-kafes: diyagonal kol kendi yatay kolunun ortasına; 2 kademeli dikme; X boru",
             "topoloji": "K", "dikme": teleskop(40, 2.0, 2), "x_capraz": teleskop(30, 1.5, 3),
             "yatay_kol": teleskop(40, 2.0, 2), "diyag_kol": teleskop(35, 1.5, 3),
             "pim_kademe_d": 10.0, "pim_kol_d": 12.0},
    "T-K3": {"aciklama": "Ters V (chevron) + 3 kademeli dikme, 4 kademeli X ve diyagonal: katlanmış ≤ 800 mm hedefi (seçenek B)",
             "topoloji": "K", "z_x_alt": 50.0, "dz_x_ust": 30.0,
             "dikme": teleskop(40, 2.0, 3), "x_capraz": teleskop(35, 1.5, 4),
             "yatay_kol": teleskop(40, 2.0, 2), "diyag_kol": teleskop(35, 1.5, 4),
             "pim_kademe_d": 10.0, "pim_kol_d": 12.0},
    "T-K3G": {"aciklama": "NOT: zincir gergi X kısa uçta üst başlık olmadan mekanizma -> şimdilik taranmıyor (V4 fikri)",
              "topoloji": "K", "kisa_uc": "x_gergi", "gergi": ZINCIR_G80_6,
              "dikme": teleskop(40, 2.0, 3), "x_capraz": teleskop(30, 1.5, 1),
              "yatay_kol": teleskop(40, 2.0, 2), "diyag_kol": teleskop(35, 1.5, 4),
              "pim_kademe_d": 10.0, "pim_kol_d": 12.0},
}
VARYANTLAR.update(TABANLAR)


def _tp(b, t, n, pim, ov=150.0):
    d = teleskop(b, t, n, ov); d["pim_d"] = pim
    return d


# --- 2. vardiya tarama sonuçlarından sabitlenen varyantlar (v1.1 kesitleri; v1.2 kesitleri dosya sonunda) (analiz/sonuclar/tarama_*.json) ---
# Yatay kol taramada 25x1,0 çıktı; üstüne forkliftle palet konduğu için yerel ezilme/darbe
# riskine karşı pratik alt sınır 30x1,5 uygulandı (TAHMİN, kalite denetçi değerlendirecek).
VARYANTLAR["V2"] = {
    "aciklama": "Ters V (chevron) uzun kenar, 2 kademeli dikme, 3 kademeli X ve bacak. Katlanmış ≈ 1000 mm (seçenek A)",
    "topoloji": "K",
    "dikme": _tp(45, 2.0, 2, 14), "x_capraz": _tp(35, 1.25, 3, 8),
    "yatay_kol": _tp(30, 1.5, 2, 8), "diyag_kol": _tp(40, 1.25, 3, 10),
    "pim_kademe_d": 10.0, "pim_kol_d": 12.0,
}
VARYANTLAR["V3"] = {
    "aciklama": "Ters V (chevron), 3 kademeli dikme, 4 kademeli X ve bacak, alçak X bağlantıları. Katlanmış ≈ 730 mm (seçenek B)",
    "topoloji": "K", "z_x_alt": 50.0, "dz_x_ust": 30.0,
    "dikme": _tp(45, 2.0, 3, 14), "x_capraz": _tp(40, 1.25, 4, 8),
    "yatay_kol": _tp(30, 1.5, 2, 8), "diyag_kol": _tp(45, 1.25, 4, 10),
    "pim_kademe_d": 10.0, "pim_kol_d": 12.0,
}


def _ot(d):
    d = dict(d); d["kademe_tip"] = "oturma"; return d


# Tapa pimli (oturmalı) kademe tabanları: iç borunun alt ucuna kaynaklı kalın tapa (≈ 6 mm),
# pim dış borunun iki yüzündeki delikten ve tapadan geçer. İç boru deliksiz.
# Tapa kütlesi ek parçalara kademe başına ≈ 0,05 kg olarak eklenmeli (TAHMİN, BOM'da).
TABANLAR["T-K2O"] = {**TABANLAR["T-K2"], "aciklama": "T-K2 + tapa pimli kademeler",
                     **{g: _ot(TABANLAR["T-K2"][g]) for g in ("dikme", "x_capraz", "yatay_kol", "diyag_kol")}}
TABANLAR["T-K3O"] = {**TABANLAR["T-K3"], "aciklama": "T-K3 + tapa pimli kademeler",
                     **{g: _ot(TABANLAR["T-K3"][g]) for g in ("dikme", "x_capraz", "yatay_kol", "diyag_kol")}}
VARYANTLAR.update({k: TABANLAR[k] for k in ("T-K2O", "T-K3O")})

# V4 tabanı: kısa uçta ön gerilmeli zincir X (yalnız çekme) + A tepe–B tepe arası diz mafsallı
# katlanır üst başlık (sartname §11). Üst başlık kesiti elle seçildi (taranmıyor); tam analizde kontrol edilir.
TABANLAR["T-K2G"] = {"aciklama": "Chevron + zincir gergi X + diz mafsallı üst başlık (V4 fikri)",
                     "topoloji": "K", "kisa_uc": "x_gergi", "gergi": ZINCIR_G80_6,
                     "ust_baslik": {"b": 30, "t": 1.5, "mafsal_kg": 0.3},
                     "dikme": teleskop(40, 2.0, 2), "x_capraz": teleskop(30, 1.5, 1),
                     "yatay_kol": teleskop(40, 2.0, 2), "diyag_kol": teleskop(35, 1.5, 3),
                     "pim_kademe_d": 10.0, "pim_kol_d": 12.0}
VARYANTLAR["T-K2G"] = TABANLAR["T-K2G"]

# Çelik tel halat Ø8 (6x36, 1960 N/mm²), uç halkaları + boy ayarlı kanca/gerdirici. TÜM değerler TAHMİN.
# MBL ≈ 45 kN, WLL = MBL/5 ≈ 9 kN; metalik kesit ≈ 26 mm², halat E ≈ 100 GPa -> E_oran 0,5.
HALAT_8 = {"ad": "Ø8 çelik halat", "A": 26.0, "E_oran": 0.5, "WLL": 9000.0, "kg_m": 0.26,
           "uc_kg": 0.35, "T0": 1000.0}
TABANLAR["T-K2H"] = {**TABANLAR["T-K2G"], "aciklama": "Chevron + halat X + diz mafsallı üst başlık (V4)",
                     "gergi": HALAT_8}
VARYANTLAR["T-K2H"] = TABANLAR["T-K2H"]


# --- 3. vardiya: V4 sabitlendi (analiz/sonuclar/tarama_T-K2H_ov150_p10.json; S350GD, varsayılan yükler) ---
# Kısa uçta ön gerilmeli Ø8 çelik halat X (yalnız çekme) + A tepe–B tepe diz mafsallı üst başlık 30x1,5.
# Halat değerleri (MBL, WLL, A, E_oran, kg/m, uç kütlesi, T0) HALAT_8'den: TÜMÜ TAHMİN, tedarikçi sertifikasıyla doğrulanacak.
# Yatay kol: tarama 25x1,0 buldu -> V2/V3 ile aynı pratik alt sınır 30x1,5 uygulandı (TAHMİN).
# Uç pimi: tarama Ø14 buldu (en ince uç cidarı 1,0 mm, 25x1,0 kol). 30x1,5 kolla en ince uç cidarı 1,25 mm
# (bacak) olur; Ø12 ile SF_pim_uc = 2,40 (H1750, LC6H, ön kontrol) -> V2/V3 ile aynı Ø12 seçildi.
# Halat boyunun H'ye göre ayarı: docs/v4-halat-ayar.md (henüz modelde/BOM'da TAHMİN ek parça olarak).
VARYANTLAR["V4"] = {
    "aciklama": "Ters V (chevron), 2 kademeli dikme, kısa uçta Ø8 halat X (ön gerilmeli) + diz mafsallı "
                "üst başlık 30x1,5, 3 kademeli bacak. Katlanmış ≈ 1000 mm (seçenek A)",
    "topoloji": "K", "kisa_uc": "x_gergi", "gergi": HALAT_8,
    "ust_baslik": {"b": 30, "t": 1.5, "mafsal_kg": 0.3},
    "dikme": _tp(45, 2.0, 2, 14), "x_capraz": teleskop(30, 1.5, 1),   # x_capraz: halat kullanılıyor, boru yok
    "yatay_kol": _tp(30, 1.5, 2, 8), "diyag_kol": _tp(40, 1.25, 3, 10),
    "pim_kademe_d": 10.0, "pim_kol_d": 12.0,
}


# --- v1.2 (2026-11-29 gece): şartname §13 yöntemiyle yeniden boyutlandırma (analiz/tarama.py v12) ---------
# S6 pim seti: dikme kademe Ø14 (125 mm adım, e1 ≥ 45), diğer tüm kademe ve uç pimleri Ø10; X = bacak boru seti.
# Kaynak: analiz/sonuclar/tarama_<V>_v12.json (H = 1750, azaltılmış LC) + analiz/tam_analiz.py (tüm LC, tüm H).
# v1.1 kesitleri (karşılaştırma için, artık geçersiz):
#   V2: dikme 45x2,0/2 Ø14, X 35x1,25/3 Ø8, yatay kol 30x1,5/2 Ø8, bacak 40x1,25/3 Ø10, uç Ø12
#   V3: dikme 45x2,0/3 Ø14, X 40x1,25/4 Ø8, yatay kol 30x1,5/2 Ø8, bacak 45x1,25/4 Ø10, uç Ø12 (z_diyag_alt 150)
#   V4: dikme 45x2,0/2 Ø14, X Ø8 halat, yatay kol 30x1,5/2 Ø8, bacak 40x1,25/3 Ø10, uç Ø12
VARYANTLAR_V11 = {k: VARYANTLAR[k] for k in ("V2", "V3", "V4")}
if YONTEM == "v1.2":
    VARYANTLAR["V2"] = {
        **VARYANTLAR_V11["V2"],
        "aciklama": "v1.2: chevron, 2 kademeli dikme, 3 kademeli X ve bacak (aynı boru seti), S6 pim (Ø14 + Ø10). Katlanmış ≈ 1010 mm",
        "dikme": _tp(60, 2.0, 2, 14), "x_capraz": _tp(50, 1.5, 3, 10),
        "yatay_kol": _tp(30, 1.5, 2, 10), "diyag_kol": _tp(50, 1.5, 3, 10),
        "pim_kademe_d": 10.0, "pim_kol_d": 10.0,
    }
    VARYANTLAR["V4"] = {
        **VARYANTLAR_V11["V4"],
        "aciklama": "v1.2: chevron, 2 kademeli dikme, kısa uçta Ø8 halat X + diz mafsallı üst başlık 30x1,5, "
                    "3 kademeli bacak, S6 pim (Ø14 + Ø10). Katlanmış ≈ 1010 mm",
        "dikme": _tp(60, 2.0, 2, 14),
        "yatay_kol": _tp(30, 1.5, 2, 10), "diyag_kol": _tp(50, 1.5, 3, 10),
        "pim_kademe_d": 10.0, "pim_kol_d": 10.0,
    }
    # V3: z_diyag_alt 150 -> 140 (bacak kapalıyken dikmeden 5 mm taşıyordu, denetim S5). Kesitler tarama ile.
    VARYANTLAR["V3"] = {
        **VARYANTLAR_V11["V3"], "z_diyag_alt": 140.0,
        "aciklama": "v1.2: chevron, 3 kademeli dikme, 4 kademeli X ve bacak (aynı boru seti), alçak X bağlantıları, "
                    "S6 pim (Ø14 + Ø10). Katlanmış ≈ 745 mm",
        "dikme": _tp(60, 2.0, 3, 14), "x_capraz": _tp(50, 2.0, 4, 10),
        "yatay_kol": _tp(30, 1.5, 2, 10), "diyag_kol": _tp(50, 2.0, 4, 10),
        "pim_kademe_d": 10.0, "pim_kol_d": 10.0,
    }


# --- Parça geometrisi (çizim) — Kerem Yıldız KARAR 2026-11-30 00:3x (ofis mesajı; docs/arayuzler.md) ----------
# Referans varyant V2 (dikme V2 ve V4'te aynı). Koordinat: ünite 1, A köşesi (x=0, y=0), z=0 alt palet üst tahta yüzü.
# Numara şeması SD-<altmontaj>-<no>, kaynaklı grup = 00.
PARCA = {
    "SD-DA-00": "A dikmesi kaynaklı grup",
    "SD-DB-00": "B dikmesi kaynaklı grup",
    "SD-DK-01": "Dikme dış boru",
    "SD-DK-02": "Dikme iç boru",
    "SD-DA-01": "L kılıf (köşe pabucu)",
    "SD-AY-01": "Taban plakası",
    "SD-BK-02": "Dikme çatal kulak plakası",
    "SD-PM-01": "Tutsak dikme pimi Ø14",
    "SD-PM-02": "Pim kılavuz burcu",
    "SD-PM-03": "Pim yayı",
}
# Dış boru SD-DK-01 (A ve B ortak): □60×60×2,0, L 950, S350GD+Z275 (Sendzimir), EN 10305-5 tolerans.
DK1_B, DK1_T, DK1_L = 60.0, 2.0, 950.0
DK_RO = 2.0 * DK1_T          # dış köşe radyüsü 2t (EN 10219-2 aralığı 1,6t–2,4t, DOĞRULANMADI)
DK1_Z0 = 3.0                 # montajda alt uç z (taban plakası 0–3 üstünde)
DK1_DELIK_D = 14.5           # kademe yuvası Ø14,5 +0,2/0, iki karşı x-yüzünde (pim ekseni x)
DK1_DELIK_Z = 905.0          # parça: alt uçtan (üst uçtan e1 = 45); montaj z = 908
# İç boru SD-DK-02: □55×55×2,0, L 997 (alt uç mesafesi 155); 7 delik Ø14,5 +0,2/0 üst uçtan 92 + k·125 (k=0..6) ±0,2, adım 125 ±0,1.
DK2_B, DK2_T, DK2_L = 55.0, 2.0, 997.0   # Kerem KARAR 01:xx: 950 -> 997, H1000'de alt uç z=3 taban plakasına oturur (sert dayama)
DK2_DELIK_UST = [92.0 + 125.0 * k for k in range(7)]   # k=0 -> H1000 (beyaz) ... k=6 -> H1750 (siyah)
# H = iç boru üst ucu z (tepe detayı gelince düzeltilir): H = DK1_Z0 + DK1_DELIK_Z + DK2_DELIK_UST[k]
# Teleskop: dış iç ölçü 56,0 nominal, iç dış 55,0 -> 0,5/taraf; δ_max 1,9 (şartname §13.8); dış ölçü ±0,25 (TAHMİN).
# L kılıf SD-DA-01: L65×65×3, L 300, iç yüzleri borunun x=0 ve y=0 dış yüzlerine kaynaklı, alt ucu z=0.
DA1_A, DA1_T, DA1_L = 65.0, 3.0, 300.0
DA1_RI = DK_RO               # iç köşe radyüsü = boru dış radyüsü (eş merkezli oturma) — TAHMİN, EN 10162 ri ≥ t
# Taban plakası SD-AY-01: 100(x)×80(y)×3, köşesi palet köşesinde, alt yüz z=0. Drenaj deliği Ø8 boru ekseninde (TAHMİN).
AY1_X, AY1_Y, AY1_T = 100.0, 80.0, 3.0
AY1_DRENAJ_D = 8.0
# Çatal kulak SD-BK-02: 40 (çıkıntı) × 40 (z) × 4, S355MC; Ø10,5 +0,1/0; delik merkezi boru yüzünden 22, kenar 18;
# çift plaka iç açıklık 52. A'da X kulağı +y yüzünde z=100, bacak kulağı +x yüzünde z=150 (montaj z).
BK2_C, BK2_H, BK2_T, BK2_D, BK2_E = 40.0, 40.0, 4.0, 10.5, 22.0
Z_KULAK_X, Z_KULAK_BACAK = 100.0, 150.0
# Tutsak pim SD-PM-01 (Ø14 h11, C45+N) ve yay gövdesi SD-PM-02: TAHMİN ölçüler (Kerem onayı bekliyor).
# Düzen (2026-11-30): pim ucu x=0 dış yüzüne gömme (çıkıntı 0; şartname v1.3 §14.3-7 ≤ 8 mm), yay gövdesi +x iç yüzünde
# (uzun kenar çerçeve bandı y 0–60 içinde), halka gövde ucunda; çekme yönü +x, strok 62.
PM1_D, PM1_L = 14.0, 160.0            # gövde x ∈ [0, 160] (takılı)
PM1_BAS_D, PM1_BAS_L = 20.0, 5.0      # baş, x ∈ [160, 165]
PM1_YAKA_D, PM1_YAKA_L, PM1_YAKA_X = 22.0, 6.0, 64.0   # yay dayama yakası (gövde içinde)
PM1_STROK = 62.0
PM2_DD, PM2_ID, PM2_L = 28.0, 23.0, 87.0   # yay gövdesi borusu, x ∈ [60, 147]
PM2_KAPAK_T, PM2_KAPAK_ID = 3.0, 14.6      # kapak x ∈ [147, 150]
HALKA_IC_D, HALKA_TEL_D = 30.0, 4.0
# EUR palet (EN 13698-1; şartname §2, İKİNCİL KAYNAK / kısmen DOĞRULANMADI)
EP_UST_T = 22.0; EP_ENINE_T = 22.0; EP_TAKOZ_H = 78.0; EP_ALT_T = 22.0
EP_UST_GEN = [145.0, 100.0, 145.0, 100.0, 145.0]        # y boyunca, 1200 uzunluk
EP_ENINE_GEN = 145.0                                     # 3 adet, x = 0 / orta / 1200 uçta, 800 uzunluk
EP_TAKOZ_X, EP_TAKOZ_Y = 145.0, 100.0                    # 9 adet
EP_ALT_GEN = [100.0, 145.0, 100.0]                       # TAHMİN (genişlik DOĞRULANMADI)
# RAL renkleri (şartname §3.3; sRGB yaklaşık, Zeynep Çelik 2026-11-30, TAHMİN)
RAL_HEX = ["#F1F0EA", "#F7B500", "#E25303", "#C1121C", "#2271B3", "#308446", "#0A0A0A"]
RAL_NO = ["9016", "1023", "2004", "3020", "5015", "6024", "9005"]
PM2_X0 = DK1_B                       # yay gövdesi başlangıcı = dış boru +x dış yüzü
DZ_X_UST_PARCA = 60.0                # X üst bağlantısı tepe altından (parça çizimi; rev A)
MANSON = False                       # manşonlu X kulağı (SD-BK-03) yok (rev A)

# --- Dikme rev B (2026-12-02, E. Kaya) — kaynak: docs/kararlar.md 2026-12-01 + arayuzler a1.5/a1.6 -------------
# Dikme v1.3 bazı □70×2,0 dış / □65×2,0 iç (Deniz v1.3: LC-F3 1,155, LC-K4 1,270), boşluk 0,5/taraf (I-01) korunur.
# X alt kulağı z 100 → 50 (plaka z 30–70), X üst bağlantı tepe − 60 → − 30. Delik düzeni, Ø14 pim, adım 125, boylar aynı.
# L kılıf 73×73×3 (a1.6 TAHMİN 75×75×3; 75'te kanat boru yüzünü 2 mm aşar — Kerem'e soruldu).
# Pim/yay gövdesi boru +x yüzüne göre ötelenir (pim 160 → 170, strok 62 → 72; TAHMİN, A ile aynı mantık).
# Rev A ile çalıştırmak için: SD_DIKME_REV=A python3 ...  (çıktı cad/cikti/V2/), rev B çıktı cad/cikti/V2/revB/.
DIKME_REV = _os.environ.get("SD_DIKME_REV", "B")
if DIKME_REV == "B":
    DK1_B = 70.0
    DK2_B = 65.0
    Z_KULAK_X = 50.0
    DZ_X_UST_PARCA = 30.0
    DA1_A = 73.0                     # = DK1_B + DA1_T: kanat ucu boru yüzüyle aynı hizada
    PM2_X0 = DK1_B
    PM1_L = DK1_B + 100.0            # 170: gövde x ∈ [0,170], baş [170,175]
    PM1_YAKA_X = DK1_B + 4.0         # 74
    PM1_STROK = DK1_B + 2.0          # 72 (iç boru +x duvarı x 67,5'i boşaltır)
    # Manşonlu kulak SD-BK-03 (Kerem KARAR 2026-12-02, M-1): yarım manşon L 73×73×3, ri 4, boy 180, z 10–190,
    # boru +x/+y iç yüzlerinde; A'da L kılıfla, B'de SD-BK-04 düz yarım manşonla kapalı halka. X kulağı (pim z 50,
    # plaka z 20–80) ve bacak kulağı (pim z 150, plaka z 120–180) halkanın üstünde; plaka 37 (çıkıntı) × 60 (z) × 4.
    MANSON = True
    BK3_A, BK3_T, BK3_L, BK3_Z0 = DK1_B + 3.0, 3.0, 180.0, 10.0
    BK3_KULAK_C = BK2_C - BK3_T      # 37: delik boru yüzünden yine 22 (X pivotu değişmez), kenar 18
    BK3_KULAK_H = 60.0
    # Kaçık kutu çatal SD-BK-05 (B alt, X kol-2; Kerem KARAR): plakalar x 57–61 ve 113–117 (iç 52), z 20–80, t 4.
    BK5_X = [(57.0, 61.0), (113.0, 117.0)]
    BK5_KANAT_Y0 = 17.0              # kanat ve dış plaka y 17'den başlar (köşeyi saran kutu)
    BK5_KAPAK_T = 4.0
    # Dikme pimi Ø14 → Ø16 (Kerem KARAR 2026-12-02, P8 0,998 → ≈ 1,14 TAHMİN); delikler Ø16,5 +0,2/0, konumlar aynı.
    PM1_D = 16.0
    DK1_DELIK_D = 16.5
    PM1_BAS_D, PM1_YAKA_D = 22.0, 24.0
    PM2_DD, PM2_ID, PM2_KAPAK_ID = 32.0, 27.0, 16.6   # yay gövdesi Ø32×2,5 (TAHMİN)
    # Yay SD-PM-03 (Ayşe denetimi A2: modelde görünür olmalı): tel Ø2, ort. çap Ø21 (iç 19 > pim 16, dış 23 < gövde 27),
    # 9 sarım, takılı boy 90 (yaka x 80 → kapak x 170), strok 70'te 20 ≥ blok boyu ≈ 18 (TAHMİN). Bu yüzden gövde 87 → 100,
    # pim 170 → 185, strok 72 → 70 (pim ucu x 70'e çekilir: iç boru +x duvarı x 67,5 + 2,5 pay).
    PM2_L = 100.0
    PM1_L = DK1_B + 115.0
    PM1_STROK = 70.0
    PM3_TEL_D, PM3_ORT_D, PM3_SARIM = 2.0, 21.0, 9

# --- Köşe başlığı SD-DK-03A/B + X + kollar (2026-12-04, E. Kaya) — kaynak: arayuzler §5.2 C-1…C-9, §5.4 K-1/K-3, a1.8;
# Sami talimatı 2026-12-03 (kesitler parametrik). TAHMİN etiketliler Kerem KARAR'ı bekliyor.
# Başlık yerel z' = z − H_nom (H_nom = iç boru tepesi, ör. 1000). Kapak üstü z' = +3 → H_gerçek = H + 3 (C-4).
DK3_KOVAN_L = 42.0          # kovan = SD-DK-01 stoğu □70×2 (iç 66 → iç boruya 0,5/taraf, I-01 ile aynı), z' −42…0
DK3_KAPAK_T = 3.0           # C-4
DK3_DUVAR_T = 3.0           # Kerem KARAR a1.9 2a (C-7 3,7 kN kök momenti → Deniz kontrolü)
DK3_DUVAR_BOSLUK = 5.0      # a1.9 2a: iç ölçü 1210 (şartname 6.3.3), dış yüz −8 (§14.3-7)
DK3_DUVAR_UST = 60.0        # C-2: kapak üstünden
DK3_DUVAR_PAH = 2.0         # ağız: iç üst kenar 2×45° (t3; C-2 'ağız 45°' TAHMİN yorumu)
DK3_DUVAR_BOY_X = 117.0     # −y duvarı x −4…117 (X kutusu boyunca)
DK3_DUVAR_BOY_Y = 112.0     # −x duvarı y −8…112 (kapak y 112'ye, a1.9 2b)
DK2_REV_C = True            # SD-DK-02 rev C: başlık pim delikleri (a1.9-2c)
DK3_PIM_Z = -21.0           # SD-PM-10 Ø10 başlık pimi z' (y ekseni), SD-DK-02 rev C: üst uçtan 21'de 2 × Ø10,5 (±y yüzleri)
DK3_X_PIM_Z = -30.0   # X üst pimi tepe − 30 (DZ_X_UST_PARCA, rev B)
DK3_X_PIM_Y = 92.0          # = 70 + 22 (BK-05 ile aynı)
DK3_KOL_KULAK = (37.0, 47.0, 4.0)   # yatay kol çatal plakası (çıkıntı × z × t), delik kovan yüzünden 22 (x 92), z' −17
DK3_KOL_PIM_Z = -17.0       # yatay kol □40 ekseni (üst yüzü z' +3 = kapak üstü)
DK3_KOL_KESIK = (13.0, 57.0)   # kapakta kol bandı kesiği y (x ≥ 70), Kerem İ-1
DK3_KOL_ACIKLIK = 44.0      # a1.9 6: kol □40 ucu çatala doğrudan girer (iç 44)
DK3_SIRT_H = 8.0            # sırt yalnız kapak altında z' −8…0: X □38 ucu (R19, pim y 92) ile 1 mm girişim vardı (Emre 2026-12-04)
DK3_X_ACIKLIK = 40.0        # a1.9 3: X üst ucu □38, çatal iç 40 (kaçıklık yok)
DK3_XCAT = (40.0, 60.0, 4.0)  # X üst çatal plakası (y çıkıntı kovan yüzünden × z × t), delik 22 / 30
DK3_TAPA_B, DK3_TAPA_T, DK3_TAPA_L = 60.0, 3.0, 70.0   # a1.9 2b: iç tapa □60×3 (iç boru içi 61), L ≤ 78
# X çapraz (SD-XC-01/02/03): görev metni + arayüzler §2/I-09 → □50/45/40 × 1,5, adım 5 (1 mm/taraf).
# Kerem KARAR a1.9 (2026-12-04): v13 D70 analiz bazı t 2,5, adım 6 (EN 10305-5 özel ölçü 44/38).
XC_B0, XC_T, XC_ADIM, XC_N = 50.0, 2.5, 6.0, 3   # Kerem KARAR a1.9-1: □50/44/38 × 2,5, 0,5/taraf
XC_RO_K = 2.0               # dış köşe radyüsü = 2t
XC_BINDIRME_MIN = 150.0     # bindirme (şartname 3.5)
XC_DELIK_D = 10.5           # I-09/I-10
# Uç bağlantısı SD-BK-01 (dil + burç; Emre 2026-12-04, TAHMİN): pivottan boru ucuna 120 (katlı konumda boru yanı
# dikme yüzünden ≥ 2 mm; θ_katlı ≈ 3,8°), burç Ø25 × Ø10,5 L50 (çatal 52'ye 1/taraf), dil lama 8 × 25.
BK1_BURC_D, BK1_BURC_L = 25.0, 50.0
BK1_DIL_T, BK1_DIL_B = 8.0, 25.0
BK1_PIVOT_UC = 120.0        # pivot → boru ucu (uç plakası dış yüzü)
BK1_PLAKA_T = 4.0
BK1_DIL_ICERI = 30.0        # dil boru içine
# Yatay kol SD-KL-01/02 (v13 D70: □40×1,5 n2 — TAHMİN, arayüzler §2'de □30/25), bacak SD-KL-11/12/13 = X kesiti.
KL_B0, KL_T, KL_N, KL_ADIM = 40.0, 1.5, 2, 5.0   # a1.9-1: □40/35 × 1,5
KL_PIM_ARA = 1016.0         # a1.9-6: kol pimleri x 92 ve 1108 (sabit)
BK1_KACIK = 8.0             # a1.9-3: alt uç (□50) burcu boru ekseninden dikme tarafına 8 mm kaçık, R ≤ 17
BK1_BURC_D2, BK1_BURC_T2 = 16.0, 2.75   # a1.9-3: çapraz burç Ø16×2,75 (Ø10,5)
BC_B0, BC_T, BC_N = XC_B0, XC_T, 3
# Pim SD-PM-10 (bilyeli tutsak pim Ø10, TAHMİN: ISO 8735 değil, ticari "ball lock pin" + çelik ip)
PM10_D, PM10_BAS_D, PM10_BAS_L, PM10_HALKA_D = 10.0, 18.0, 6.0, 28.0
PM11_D, PM11_ID, PM11_T = 20.0, 10.5, 2.0   # X orta pulu (K-3)
# X kademe boyları (Emre 2026-12-04): Σ = L_X(H1750) + 2·150 + R1 = 1780 + 300 + 17 → 720 / 700 / 677 (kademe 3: pimden alt uca)
XC_L = (720.0, 700.0, 677.0)
XC_E_SABIT = 40.0           # kademe 2 sabit delikleri uçlardan 40 (e1 ≥ 32)
X_PIM_Y0, X_PIM_Z0 = 92.0, 50.0   # X alt pimi (A: y 92; B: y 708), üst pim z H − 30
B_KATLI_Y = 210.0           # katlı: B ekseni y 210 (yüzler arası 105)

BK5_REV = _os.environ.get("SD_BK5_REV", "C")   # SD-BK-05 rev C: sırt kaldırıldı (X arayüzü, Kerem KARAR 2026-12-04)
# Yatay kol SD-KL-01/02 (a1.9-6: iki ucu pimli, sökülebilir; pimler x 92 / 1108) ve bacak SD-KL-11/12/13 (a1.9-7) — Emre 2026-12-04 TAHMİN
KL_L = (590.0, 576.0)       # dış kademe pimden açık uca, iç kademe pimden iç uca (bindirme 150 açıkta)
KL_KATLI = 645.0            # katlı pim–pim. 2026-12-05 Emre: 620'de SD-KL-02 uç kovanı (s 570–600) dış boru ucuyla (s 590) 20 mm girişim → 645 (5 mm boşluk)
KL_KILIT_E = 40.0           # kilit pimi dış kademenin açık ucundan 40 (eksen y)
KL_DUGUM_X = 600.0          # düğüm braketi x (dış kademede, kol altında); düğüm pimi z H − 57
KL_DUGUM_ACIKLIK = 18.0     # bacak dilleri için çatal iç açıklığı (a1.9-7)
KL_DUGUM_N = -(57.0 + DK3_KOL_PIM_Z)   # −40: düğüm pimi kol ekseninin 40 altında (z H − 57 ↔ kol ekseni z H − 17)
KL_DUGUM_R, KL_DUGUM_T = 20.0, 4.0     # düğüm plakası: 40 geniş, alt ucu R20 (delik merkezli), t4 — 2026-12-05 delik modellendi
KL_UC_PIM_L = DK3_KOL_ACIKLIK + 2 * DK3_KOL_KULAK[2] + 6.0   # 58: kol uç pimi (başlık kol kulağı iç 44 + 2×4 + 6)
KL_DUGUM_PIM_L = KL_DUGUM_ACIKLIK + 2 * KL_DUGUM_T + 6.0     # 32
BC_L = (660.0, 645.0, 637.0)   # bacak kademeleri: Σ = L_B(H1750) 1624,5 + 300 + 17
BC_KATLI = 700.0            # katlı bacak pim–dil deliği (tepe 150 + 700 + 12,5 = 862,5 ≤ 880)
BC_DIL_T, BC_DIL_B, BC_DIL_KACIK = 8.0, 28.0, 5.0   # 2026-12-05 Deniz (revC_detay.json): b25/e1 12,5 RED (EN 1993-1-8 e ≥ 1,2 d0, Tablo 3.9 a 0,77) → b28
BC_DIL_E1 = 16.0           # delik merkezi → dil ucu (uç yayı R14, merkezi pimden 2 mm ileride); e2 = 14
BC_DIL_BOY = 72.0          # pim → bacak borusu ucu: H1750'de iki bacak (yarı açı 18°) uç plakaları çakışmasın (19/sin18° + pay)

# --- Rev C seti (2026-12-05, E. Kaya) — Kerem KARAR 2026-12-04 (kararlar.md; denetim-2026-12-04 K-1…K-4, R-15, X-4) -------------
# SD_SET_REV=B ile rev B geometrisi yeniden üretilir. Rev C: (1) manşon halkası SD-BK-03-1 alt ucu z 10 → z 3, taban plakası
# SD-AY-01 üst yüzüne (z 3) oturur ve kaynaklanır; boy 180 (z 3–183; bacak kulağı plakası z 120–180 içinde), sac t 3,0 −0/+0,2.
# (2) X-4: kol-1 × kol-2 kesişim aralığı 2 → 5 mm: kol-2 düzlemi +3 (eksen x 87 → 90, x 65–115); SD-BK-05 plakaları
# x 60–64 / 116–120 (iç 52), SD-DK-03A kol-2 çatalı x 66–70 / 110–114 (iç 40). R-8: x_max 117 → 120 (alt yük ≥ 128 geri).
SET_REV = _os.environ.get("SD_SET_REV", "D")
X_KOL2_X = 87.0
if SET_REV in ("C", "D") and DIKME_REV == "B":
    BK3_Z0 = 3.0
    X_KOL2_X = 90.0
    BK5_X = [(60.0, 64.0), (116.0, 120.0)]

# --- Rev D seti (2026-12-06, E. Kaya) — Kerem KARAR K-26/K-28/K-29 (kararlar.md 2026-12-05) ----------------------------
# SD_SET_REV=C ile rev C geometrisi yeniden üretilir. Rev D: (1) K-26 SD-DK-02 iç boru □64,5×2,5 (EN 10305-5 özel, ±0,25),
# R_dış 2t = 5; başlık iç tapası □60×3 → □55×3 (iç boru içi 59,5 → 2,25/taraf). (2) K-28 X ve bacak kademe pimi Ø12
# (SD-PM-13, delik Ø12,5 +0,2/0, adım ≥ 28, e1 ≥ 15); kol, düğüm, başlık, uç pimleri Ø10 (Ø10,5) kalır. (3) K-29 X alt ucu
# burcu ortalı (XC_KACIK 0); bacak (SD-KL-11) kaçık 8 kalır (İ-7: K-29 bacakta koşullu; bacak oranı 1,71).
XC_KACIK = BK1_KACIK          # X alt uç burç kaçıklığı (rev ≤ C: 8)
XC_KADEME_D = XC_DELIK_D      # X/bacak kademe deliği (rev ≤ C: Ø10,5)
PM13_D, PM13_BAS_D = PM10_D, PM10_BAS_D   # kademe pimi (rev ≤ C: SD-PM-10 Ø10)
DK2_T_REV = DK2_T
DK2_RO = DK_RO
if SET_REV == "D" and DIKME_REV == "B":
    BK3_Z0 = 3.0
    X_KOL2_X = 90.0
    BK5_X = [(60.0, 64.0), (116.0, 120.0)]
    DK2_B, DK2_T = 64.5, 2.5
    DK2_RO = 2.0 * DK2_T
    DK3_TAPA_B = 55.0
    XC_KACIK = 0.0
    XC_KADEME_D = 12.5
    PM13_D, PM13_BAS_D = 12.0, 20.0
BC_UC_T = 3.0                 # SD-KL-13-2 uç plakası kalınlığı (rev ≤ C: t3)
if SET_REV == "D" and DIKME_REV == "B":
    # K-29 ile X alt ucu R1 17 → 25: H1750 bindirme 150 → 146 olurdu → dış kademe 720 → 728 (üst ucu s 703 aynı, katlı aynı)
    XC_L = (728.0, 700.0, 677.0)
    # Ayşe 2026-12-06 A4: SD-KL-13 katlı deliği uç plakasına 11 (Ø12,5 ile kenar bağı 4,75) → katlı pim–dil 700 → 709
    # (delik uçtan 20 ≥ e1 15 + kaynak payı; tepe 150 + 709 + 12,5 = 871,5 ≤ 880)
    BC_KATLI = 709.0
    # Ayşe A3: iki dil ±(1…9), çatal iç 18 → nominal 0 boşluk → 19 +0,5/0 (0,5/taraf)
    KL_DUGUM_ACIKLIK = 19.0
    KL_DUGUM_PIM_L = KL_DUGUM_ACIKLIK + 2 * KL_DUGUM_T + 6.0
    # Ayşe A2: dil–uç plakası a5 ↔ plaka t3 (a ≤ 2,1); 6,9 kN dil kuvveti plakadan geçer → uç plakası t8 (a ≤ 5,6)
    BC_UC_T = 8.0
# K-29 (X alt burcu ortalı) → □50 alt ucu dikme tarafında R17 yerine R25: pim y 92'de uç ve boru manşon (y 73) / SD-DK-01 /
# SD-BK-05 kanadıyla çakışıyor (montaj_X rev D ilk koşu: 44 girişim, açık pozlarda da). Halka/manşon kesilmez (K-29) →
# X ALT pimi 8 mm dışarı: y 92 → 100 (B: 708 → 700); X alt kulağı SD-BK-03-3 45 × 60 × 4 (delik manşon yüzünden 27),
# SD-BK-05 plakaları y 73–118. Üst pim (y 92 / 708) değişmez. Alt pim kaçıklığı e_y 57 → 65 (Deniz'e bildirildi).
X_ALT_KAYMA = 0.0
if SET_REV == "D" and DIKME_REV == "B":
    X_ALT_KAYMA = 8.0
X_PIM_Y_ALT = X_PIM_Y0 + X_ALT_KAYMA

# --- Paket B (2026-12-07, E. Kaya) — Kerem KARAR K-34/K-36/K-37/K-39/K-40/K-42 (kararlar.md 2026-12-06) -------------------
# SD_PAKET=D ile rev D geometrisi yeniden üretilir (çıktı cad/cikti/V2/revD). Paket B (çıktı cad/cikti/V2/paketB):
# (1) K-34 dış dikme SD-DK-01 □70×2,5 (iç 65). (2) K-36 iç dikme SD-DK-02 □63,4×2,5 ±0,25 → çap boşluğu nom 1,6 / min 0,52.
# (3) K-37 başlık kovanı SD-DK-03-1 = SD-DK-01 stoğu □70×2,5 L42 (iç 65 ↔ iç boru 63,4 aynı geçme). (4) K-34 X iç kademe
# SD-XC-03 □38×3,0 (bacak SD-KL-13 □38×2,5 kalır → XC_T_K yalnız X). (5) K-40 X üst ucu dil t8 × b28 (K-39 Ø10 pim, dil yatak):
# B tepe kol-1 D-1 (pim yüzden 16 → e_y 51, x 35), A tepe kol-2 D-3 (x 90, pim y 77 → e_y 42, e_x 55). Çatal plakaları t4
# 30 (derinlik) × 46 (z' −46…0), iç açıklık 9. A çatalı kol kulağı #2'ye (y 61) ve kapağa kaynaklı (kovana değmez).
# (6) Alt uç değişmez (K-29: pim y 100 / 700, e_y 65, SD-BK-03-3). (7) K-42 yük etiketi.
DK3_KOVAN_B, DK3_KOVAN_T = DK1_B, DK1_T   # başlık kovanı (rev ≤ D: dikme stoğu)
PAKET = _os.environ.get("SD_PAKET", "B") if (SET_REV == "D" and DIKME_REV == "B") else "-"
XC_T_K = (XC_T, XC_T, XC_T)          # X kademe et kalınlıkları dıştan içe (bacak her zaman XC_T)
X_UST_Y_A = X_PIM_Y0                  # A tepe X (kol-2) üst pim y (rev D: 92, e_y 57)
X_UST_Y_B = PALET_W - X_PIM_Y0        # B tepe X (kol-1) üst pim y (rev D: 708)
X_UST_DIL = False
M_ETIKET = {H: M_UST for H in H_KADEMELER}
if PAKET == "B":
    DK1_T = 2.5
    DK_RO = 2.0 * DK1_T                                   # R_dış 5 (L kılıf ri 4 kalır: R5 köşe ri 4 içine oturur)
    DK2_B, DK2_T = 63.4, 2.5
    DK2_RO = 2.0 * DK2_T
    XC_T_K = (2.5, 2.5, 3.0)
    X_UST_DIL = True
    X_UST_EY_A = float(_os.environ.get("SD_XUST_A", 42.0))  # K-34 (A 42); öneri A = B 51 → iki X kolu özdeş
    X_UST_EY_B = 52.0                                       # K-40 51 → 52: kovan □72×3 (yüz 71) ↔ dil R14 2 mm (51'de 1)
    X_UST_Y_A = DK1_B / 2 + X_UST_EY_A                     # 77
    X_UST_Y_B = PALET_W - DK1_B / 2 - X_UST_EY_B           # 714
    XDIL_T, XDIL_B, XDIL_E1 = 8.0, 28.0, 14.0              # dil t8 × b28, uç yayı R14 pim merkezli
    XDIL_BOY = 85.0           # pim → □38 boru ucu (katlıda B'de boru yanı dikme yüzünden ≥ 2: θ 3,7°, e_y 51 − 19)
    XDIL_UC_T = 8.0           # uç plakası □38 × t8 (bacak SD-KL-13-2 ile aynı)
    XDIL_ICERI = 30.0         # dil boruya 30 girer (kaynak boyu)
    XCAT_T, XCAT_ACIKLIK, XCAT_DERIN, XCAT_Z0 = 4.0, 9.0, 30.0, -46.0   # üst çatal plakası; pim yüzden 16, ön 14
    XCAT_PIM_DERIN = 16.0
    XCAT_CENTIK = (5.0, -25.0, -9.0)   # A plakası: yatay kol uç pimi ucu için çentik (arka kenardan 5, z' −25…−9)
    # katlı: orta kademe aşağıda (kol-1 pim 2 B dikmesine, kol-2 □44 üst ucu A dikmesi köşesine yakın; b2 124 → 30)
    XC_L = (731.0, 700.0, 677.0)   # 728 → 731: kol-2 (Δy 623) H1750 bindirme 148,8 → 150,3 ≥ 150 (iki kolda ortak dış kademe)
    XC_KATLI_B2 = float(_os.environ.get("SD_KB2", 30.0))
    B_KATLI_Y = float(_os.environ.get("SD_BKATLI", 224.0))   # 210 → 224: A e_y 42 (K-34) ile kol-2 □50 üst ucu katlıda A dikmesi köşesine 2,4 mm (R5–R5)
    # K-37 yedeği (Deniz R-17 2026-12-07: □70×2,5 kovan A tepe S 1,78 RED; □72×3 S 2,41 GEÇER): kovan □72×3 L42, R6, iç 66
    DK3_KOVAN_B, DK3_KOVAN_T = 72.0, 3.0
    M_ETIKET = {1000: 750.0, 1125: 750.0, 1250: 750.0, 1375: 750.0, 1500: 750.0, 1625: 750.0, 1750: 250.0}   # K-42 (geçici)
# SD-KL-01 rev C (K-38): düğüm manşonu SD-KL-01-4 t2 sac U büküm (alt + 2 yan, üst açık: kol üstü = üst palet oturma
# düzlemi), iç 40,5 (□40'a 0,25/taraf), dış 44,5, yanlar kol üstüne kadar (n +20), L60 (s 478–538, düğüm ekseni ortada); düğüm plakaları manşon alt yüzüne (n −22,25), çevre dikişi a ≤ 1,0.
# Yalnız Deniz manşon hesabı GEÇER derse açılır (SD_KL01_REV=C ya da aşağıdaki varsayılan).
KL01_REV = _os.environ.get("SD_KL01_REV", "C" if PAKET == "B" else "B")   # Deniz 2026-12-07: manşon GEÇER (S 2,41)
KL_MANSON_B, KL_MANSON_T, KL_MANSON_L = 45.5, 2.5, 60.0   # Deniz 12-07: U t2 RED (1,72), U t2,5 GEÇER (2,55)

# =====================================================================================================================
# DD-L8 ince dış dikme konsepti (Emre Kaya 2026-12-09; Kerem K-53…K-58, şartname v1.11 §22, arayüzler a2.5 §6)
# Koordinat §2: z = 0 alt palet üst yüzü, zemin z = −144. Ünite 1 köşe A = palet köşesi (0, 0). x: 1200 boyunca, y: 800.
# Kaynak: analiz/sonuclar/dis_dikme_fizibilite.md §5 (Deniz 12-07) + Kerem KARAR mesajları 12-09 (K-58: X üst düğümü dikmede
# SABİT z 1750, 4 yarım lama + SD-XL-03 düğüm plakası; P düzlemi geometrisi ONAY; pim tek çeşit SD-PM-11).
# =====================================================================================================================
DD_ZEMIN = -144.0
# K-59 (Kerem 12-09): kaynaklı keskin köşe L = 2 × lama 80×8 (S355J2, EN 10058), dış köşe sürekli dikiş, galvaniz öncesi;
# iç köşe radyüsü ≤ 1 (EN 10056-1 r1 = 10 palet köşesine 1,40 mm giriyordu). Uç radyüsü yok (lama kenarı).
DD_L_A, DD_L_T, DD_L_R1, DD_L_R2 = 80.0, 8.0, 1.0, 0.0
DD_L_E = (80 * 8 * 4 + 72 * 8 * 44) / (80 * 8 + 72 * 8)      # 22,95 ağırlık merkezi topuktan (keskin köşe, hesap)
DD_TOPUK = (-11.0, -10.0)       # K-59: S-levha x −11…−3 (palete 3 mm), L-levha y −10…−2 (palete 2 mm; palet ±3 TAHMİN)
DD_UST = 1810.0                 # dikme tepesi (Deniz 12-07; Kerem K-58 ek)
DD_KAPAK_T = 6.0                # tepe kapağı (kısa uç üst lama dilini taşır)
DD_EK_Z0, DD_EK_Z1 = 680.0, 800.0   # orta ek yarım bindirme (4+4); DL-4: H1000 bilezik altı 815 − ek üstü ≥ 10
DD_EK_PIM_Z = (700.0, 780.0)
DD_EK_PIM_Y, DD_EK_PIM_X = 40.0, 30.0   # S-levhada y 40 (eksen x), L-levhada x 30 (eksen y)
DD_DELIK = 10.5                 # Ø10 pim (SD-PM-11) deliği
DD_PIM_D, DD_PIM_BAS_D, DD_PIM_BAS_T = 10.0, 14.0, 0.0      # K-59: pim başı gömme (havşalı/yaylı bilye, detay TAHMİN) → dışa çıkıntı 0
DD_P_KISA = (-7.0, -3.0)        # P düzlemi kısa uç (dil/kiriş dikey kanadı), x
DD_P_UZUN = (-6.0, -2.0)        # P düzlemi uzun kenar, y (L-levha iç yüzüyle hizalı)
DD_LAMA_KISA = (-10.0, -7.0)    # lama katmanı kısa uç, x
DD_LAMA_UZUN = (-9.0, -6.0)     # lama katmanı uzun kenar, y
DD_DUGUM_ALT_Z, DD_DUGUM_UST_Z = -100.0, 1750.0     # (K-58, İPTAL K-60) — yalnız tarihçe
# K-60 (Kerem 12-09): X üst düğümü H ile hareket eder: kısa uçta bilezik dilinde, uzun kenarda UB-02 dikey kanadında (Emre önerisi),
# z = H − 45 (UB dikey kanadının ortası). Yarım lama boyu H'ye özgü, renk kodlu takım.
DD_DUGUM_UST_DZ = 45.0
DD_BLZ_DIL = (74.0, 170.0, 95.0)  # bilezik kısa uç X dili: y0, y1, alt kenar H − 95 (üst H − 10), P düzleminde
DD_DUGUM_UC = 125.0             # düğüm: kısa uçta y 125 / 675, uzun kenarda x 125 / 1075
DD_DIL_UC = 170.0               # alt/üst dil ucu (kısa uç y, uzun kenar x)
DD_ALT_DIL_Z1 = -50.0           # kısa uç alt dil üstü
DD_UZ_ALT_DIL_X1, DD_UZ_ALT_DIL_Z1 = 380.0, -8.0    # uzun kenar alt dil (kavrama kılavuzu dahil)
DD_UST_DIL_Z0 = 1715.0
DD_UST_DIL_Y0 = 76.0            # kısa uç üst dil y başlangıcı (bilezik gövdesi y ≤ 74,5)
# Kavrama SD-DD-06: sürgü dil, palet 1. üst tahtasının altına girer (çatal boşluğu x 145…527)
DD_KAV_X = (300.0, 360.0); DD_KAV_Z = (-31.0, -23.0); DD_KAV_Y1 = 105.0
DD_KAV_YUVA = (298.0, 362.0, -33.0, -21.0)          # alt dildeki yuva x0, x1, z0, z1
# Bilezik SD-DD-04 + ped SD-DD-04-1
DD_BLZ_H = 175.0                # duvar yüksekliği: z H−185…H−10
DD_BLZ_DIS = (-14.5, -11.5); DD_BLZ_IC = (-2.5, 0.0); DD_BLZ_GOVDE_Y = (71.5, 74.5); DD_BLZ_IC_Y0 = -1.5   # K-59: kök radyüsü yok
DD_PED_T = 10.0; DD_PED = (-2.5, 77.0, -0.5, 77.0)  # x0, x1, y0, y1
DD_BLZ_PIM_DZ = (35.0, 160.0); DD_BLZ_PIM_Y = 40.0
DD_H = [1000.0, 1125.0, 1250.0, 1375.0, 1500.0, 1625.0, 1750.0]
# Üst bağlar (UB-01 kısa uç kirişi, UB-02 uzun kenar basma çubuğu yarımı): L60×40×4, dikey kanat 60 P düzleminde
DD_UB_A, DD_UB_B, DD_UB_T = 60.0, 40.0, 4.0
DD_UB_Z1 = 10.0                 # üst kenar H − 10 (ped altı)
DD_UB_BAS = 175.0               # UB-01 dikey kanat y 175'te başlar (bilezik X dili y ≤ 170)
DD_UB02_BAS = 72.0              # K-60: UB-02 dikey kanadı L-levha ucunun (x 69) 3 mm ötesinden başlar (DD-02 üst dili kalktı)
DD_UB_DIL = 40.0                # ped altına giren yatay dil başlangıcı (UB-02 x / UB-01 y)
DD_UB_PIM = {"UB-02": (58.0, 18.0), "UB-01": (18.0, 58.0)}
DD_UB03 = (40.0, 4.0, 160.0)    # orta ek laması 40×4×160, yatay kanatların ÜSTÜNDE z H−10…H−6 (dışta lama katmanıyla çakışıyordu)
DD_UB03_PIM_X = (540.0, 570.0, 630.0, 660.0)
# X lamalar (yarım) ve düğüm plakası SD-XL-03
DD_XL_KISA = (40.0, 3.0); DD_XL_UZUN = (30.0, 3.0)
DD_XL03_R_UZUN, DD_XL03_R_KISA, DD_XL03_T = 45.0, 75.0, 4.0
# ---------------------------------------------------------------------------------------------------------------------
# DD-L8 v0.2 (Emre Kaya 2026-12-10): K-62 (alt diller yalnız köşe takozu izinde, çatal açıklıkları açık), K-63 rev 1
# (alt + üst X dili kaçıklık e ≤ 70 mm: kısa uç düğüm y ≤ 84, uzun kenar x ≤ 82; e L ağırlık merkezinden, DD_L_E 22,95),
# İ-37 (b) UB-01/02 uçlarında yatay pimli kulak (pim z = L60×40×4 ağırlık merkezi H − 29,5), K-64 (4 kademe).
# Aşağıdaki değerler yukarıdaki v0.1 değerlerini EZER.
# ---------------------------------------------------------------------------------------------------------------------
DD_H = [1000.0, 1250.0, 1500.0, 1750.0]                 # K-64: 4 kademe, lama takımı 4 (renk kodlu)
DD_H_RAL = {1000.0: 0, 1250.0: 2, 1500.0: 4, 1750.0: 6}  # RAL_HEX/RAL_NO indeksi (v0.1 renkleri korunur)
DD_DUGUM = {"kisa": 84.0, "uzun": 82.0}                  # K-63 rev 1: düğüm s (kısa: y, uzun: x), alt ve üst aynı
DD_DUGUM_UC = 84.0                                       # (geriye uyum; kullanmayın)
DD_LAMA_KES = {"kisa": 71.0, "uzun": 70.0}               # yarım lama ucu L bacak ucundan 1 mm ötede düz kesik (S-levha y 70, L-levha x 69)
# alt diller (SD-DD-01, P düzlemi t4, L bacak ucuna küt kaynak) — K-62 takoz izi
DD_ALT_DIL_KISA = (70.0, 100.0, -144.0, -50.0)           # y0, y1, z0, z1 (y ≤ 100)
DD_ALT_DIL_UZUN = (69.0, 105.0, -144.0, -50.0)           # x0, x1, z0, z1 (x ≤ 145)
# bilezik SD-DD-04: kısa uç X dili + UB-01 kulak deliği; gövdede lama yarığı; uzun kenar ped kulağı
DD_BLZ_DIL = (74.0, 140.0, 95.0)                         # y0, y1, alt kenar H − 95 (üst H − 10)
DD_BLZ_YARIK = (-10.5, -7.0, 85.0)                       # gövde (y 71,5…74,5) yarığı x0, x1, H − 85 … H − 9 (kısa uç lama katmanı)
DD_PED_UZ = (69.5, 136.0, -6.0, 20.0)                    # ped uzantısı x0, x1, y0, y1 (z H−10…H)
DD_PED_KULAK = (70.0, 136.0, 95.0)                       # uzun kenar ped kulağı (P düzlemi y −6…−2) x0, x1, alt kenar H − 95
DD_UB_KULAK_DZ = 29.5                                    # UB yatay pim z = H − 29,5 (L60×40×4 ters L ağırlık merkezi)
DD_UB_KULAK_S = {"UB-01": 126.0, "UB-02": 122.0}         # pim konumu (UB-01 y, UB-02 x)
DD_UB_BINDIRME = {"UB-01": (112.0, 182.0), "UB-02": (108.0, 180.0)}   # UB ucundaki bindirme plakası t4 boy aralığı
DD_UB_BIND_Z = (48.0, 10.0)                              # bindirme plakası z H − 48 … H − 10
DD_UB_BAS = 142.0                                        # UB-01 profil y 142'den (bilezik dili y ≤ 140)
DD_UB02_BAS = 140.0                                      # UB-02 profil x 140'tan (ped kulağı x ≤ 136)
DD_UB_PIM = {}                                           # ped ↔ UB düşey pimleri KALDIRILDI (yatay kulak pimi)
DD_KAVRAMA_VAR = False                                   # K-62 ↔ K-61 çelişkisi: takoz izinde 22,2 kN form kilidi yok (Kerem'e soruldu)
# v0.2 ek (Emre 12-10): alt X düğümü z −100 → −25. Gerekçe: düğüm z −100'de yarım lama yukarı çıkarken çatal açıklığının
# önünden geçiyor (kısa uç y 100…≈125 / H1000'de ≈150, z −115…−44; uzun kenar benzer). Düğüm z −25'te lama alt kenarı kısa uçta
# z ≥ −35 (H1000) > −44, uzun kenarda x 145'te z ≥ +17 > −22 (uzun kenar açıklığı üst tahta altına kadar açık, z −122…−22).
DD_DUGUM_ALT_Z = -25.0
DD_ALT_DIL_KISA = (70.0, 100.0, -85.0, -5.0)
DD_ALT_DIL_UZUN = (69.0, 105.0, -85.0, -5.0)
# çatal açıklıkları (kontrol kutuları, palet dışı ön yüz bandı 0…20 mm dahil): kısa uç y 100…350 z −122…−44 ve ayna; uzun kenar x 145…527,5 z −122…−22
DD_ACIKLIK_KISA = [(100.0, 350.0), (450.0, 700.0)]
DD_ACIKLIK_UZUN = [(145.0, 527.5), (672.5, 1055.0)]
DD_ACIKLIK_Z_KISA, DD_ACIKLIK_Z_UZUN = (-122.0, -44.0), (-122.0, -22.0)
# v0.2 ek 2: H1000'de lama ↔ bindirme boşluğu 0,7 / 1,9 mm → kulaklar 4–6 mm dışarı (kenar mesafeleri 14 mm korunur)
DD_BLZ_DIL = (74.0, 144.0, 95.0)
DD_PED_UZ = (69.5, 142.0, -6.0, 20.0)
DD_PED_KULAK = (70.0, 142.0, 95.0)
DD_UB_KULAK_S = {"UB-01": 130.0, "UB-02": 128.0}
DD_UB_BINDIRME = {"UB-01": (116.0, 186.0), "UB-02": (114.0, 184.0)}
DD_UB_BAS = 148.0
DD_UB02_BAS = 146.0
# v0.2a (Emre 12-10, Deniz FEA ped yük yolu RED öneri A): bilezik L-levha iç duvarı (xz düzlemi) — L biçimli iç kovan.
# y −1,5…0 (L-levha iç yüzü −2'ye 0,5 kayma boşluğu; palete 0, kısa uç iç duvarıyla aynı), x 0…69, z H−185…H−10, t1,5;
# L-levhadan 2 × Ø10 pim (eksen y, x 40, z H−35 / H−160) → SD-DD-02 L-levhasına bilezik delik kolonu (x 40).
DD_BLZ_IC2 = (-1.5, 0.0, 0.0, 69.0)     # y0, y1, x0, x1
DD_BLZ_PIM_X = 40.0
# v0.2b (Emre 12-10, Deniz v0.2a FEA öneri i): uzun kenar ped kulağı y −6…0 (P düzlemi + iç duvar arası dolu), x 70…142, z H−95…H−10;
# L iç duvarı (x 0…69) ile x 69…70 arası köprü → ped uzantısı kökünde sürekli düşey gövde (K4x M_y ped levhasından değil gövdeden).
DD_PED_KULAK_Y = (-6.0, 0.0)
