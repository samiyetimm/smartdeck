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
