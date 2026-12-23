"""Tabel dimensi standar profil baja yang lazim di pasar Indonesia.

Dimensi mengikuti seri ukuran JIS G 3192 / SNI profil canai panas (WF, H, siku,
kanal U, I), JIS G 3350 (kanal C / CNP), JIS G 3444 & SNI 0068 (pipa STK),
ASTM A53 (pipa SCH 40), BS 1387 / SNI 0039 (pipa galvanis medium) dan
JIS G 3466 (hollow STKR). Properti penampang TIDAK diketik dari katalog,
melainkan dihitung oleh build.py dari dimensi di bawah.

Sebelum dipakai untuk desain, cocokkan ukuran & ketersediaan dengan katalog
pabrik / distributor (lihat VENDOR dan STANDAR).
"""

# ---------------------------------------------------------------- WF (IWF) : H, B, tw, tf, r
WF = [
    (100, 50, 5, 7, 8), (125, 60, 6, 8, 8), (150, 75, 5, 7, 8), (175, 90, 5, 8, 9),
    (198, 99, 4.5, 7, 11), (200, 100, 5.5, 8, 11), (248, 124, 5, 8, 12), (250, 125, 6, 9, 12),
    (298, 149, 5.5, 8, 13), (300, 150, 6.5, 9, 13), (346, 174, 6, 9, 14), (350, 175, 7, 11, 14),
    (396, 199, 7, 11, 16), (400, 200, 8, 13, 16), (446, 199, 8, 12, 18), (450, 200, 9, 14, 18),
    (496, 199, 9, 14, 20), (500, 200, 10, 16, 20), (596, 199, 10, 15, 22), (600, 200, 11, 17, 22),
    # sayap sedang (medium flange)
    (194, 150, 6, 9, 13), (244, 175, 7, 11, 16), (294, 200, 8, 12, 18), (340, 250, 9, 14, 20),
    (390, 300, 10, 16, 22), (440, 300, 11, 18, 24), (482, 300, 11, 15, 26), (488, 300, 11, 18, 26),
    (582, 300, 12, 17, 28), (588, 300, 12, 20, 28), (692, 300, 13, 20, 28), (700, 300, 13, 24, 28),
    (792, 300, 14, 22, 28), (800, 300, 14, 26, 28), (890, 299, 15, 23, 28), (900, 300, 16, 28, 28),
]

# ---------------------------------------------------------------- H-BEAM (sayap lebar) : H, B, tw, tf, r
HB = [
    (100, 100, 6, 8, 10), (125, 125, 6.5, 9, 10), (150, 150, 7, 10, 11), (175, 175, 7.5, 11, 12),
    (200, 200, 8, 12, 13), (200, 204, 12, 12, 13), (208, 202, 10, 16, 13),
    (244, 252, 11, 11, 16), (250, 250, 9, 14, 16), (250, 255, 14, 14, 16),
    (294, 302, 12, 12, 18), (300, 300, 10, 15, 18), (300, 305, 15, 15, 18),
    (344, 348, 10, 16, 20), (350, 350, 12, 19, 20),
    (388, 402, 15, 15, 22), (394, 398, 11, 18, 22), (400, 400, 13, 21, 22), (400, 408, 21, 21, 22),
    (414, 405, 18, 28, 22), (428, 407, 20, 35, 22), (458, 417, 30, 50, 22), (498, 432, 45, 70, 22),
]

# ---------------------------------------------------------------- I-BEAM (JIS, sayap miring) : H, B, tw, tf, r1, r2
IB = [
    (100, 75, 5, 8, 7, 3.5), (125, 75, 5.5, 9.5, 9, 4.5), (150, 75, 5.5, 9.5, 9, 4.5),
    (150, 125, 8.5, 14, 13, 6.5), (180, 100, 6, 10, 10, 5), (200, 100, 7, 10, 10, 5),
    (200, 150, 9, 16, 15, 7.5), (250, 125, 7.5, 12.5, 12, 6), (250, 125, 10, 19, 21, 10.5),
    (300, 150, 8, 13, 12, 6), (300, 150, 10, 18.5, 19, 9.5), (300, 150, 11.5, 22, 23, 11.5),
    (350, 150, 9, 15, 13, 6.5), (350, 150, 12, 24, 25, 12.5), (400, 150, 10, 18, 17, 8.5),
    (400, 150, 12.5, 25, 27, 13.5), (450, 175, 11, 20, 19, 9.5), (450, 175, 13, 26, 27, 13.5),
    (600, 190, 13, 25, 25, 12.5), (600, 190, 16, 35, 38, 19),
]

# ---------------------------------------------------------------- UNP / kanal U : H, B, tw, tf, r1, r2
UNP = [
    (50, 38, 5, 7, 7, 3.5), (65, 42, 5.5, 7.5, 7.5, 4), (75, 40, 5, 7, 8, 4), (100, 50, 5, 7.5, 8, 4),
    (125, 65, 6, 8, 8, 4), (150, 75, 6.5, 10, 10, 5), (150, 75, 9, 12.5, 15, 7.5),
    (180, 75, 7, 10.5, 11, 5.5), (200, 70, 7, 10, 11, 5.5), (200, 80, 7.5, 11, 12, 6),
    (200, 90, 8, 13.5, 14, 7), (250, 90, 9, 13, 14, 7), (250, 90, 11, 14.5, 17, 8.5),
    (300, 90, 9, 13, 14, 7), (300, 90, 10, 15.5, 19, 9.5), (300, 90, 12, 16, 19, 9.5),
    (380, 100, 10.5, 16, 18, 9), (380, 100, 13, 16.5, 18, 9), (380, 100, 13, 20, 24, 12),
]

# ---------------------------------------------------------------- Siku sama kaki : a, t, r1, r2
SIKU = [
    (20, 3, 4, 2), (25, 3, 4, 2), (30, 3, 4, 2), (35, 3, 4.5, 2), (40, 3, 4.5, 2), (40, 4, 4.5, 3),
    (40, 5, 4.5, 3), (45, 4, 6.5, 3), (45, 5, 6.5, 3), (50, 4, 6.5, 3), (50, 5, 6.5, 3),
    (50, 6, 6.5, 4.5), (60, 4, 6.5, 3), (60, 5, 6.5, 3), (60, 6, 6.5, 4.5), (65, 5, 8.5, 3),
    (65, 6, 8.5, 4), (65, 8, 8.5, 6), (70, 6, 8.5, 4), (70, 7, 8.5, 4), (75, 6, 8.5, 4),
    (75, 9, 8.5, 6), (75, 12, 8.5, 6), (80, 6, 8.5, 4), (80, 8, 8.5, 6), (90, 6, 10, 5),
    (90, 7, 10, 5), (90, 10, 10, 7), (90, 13, 10, 7), (100, 7, 10, 5), (100, 10, 10, 7),
    (100, 13, 10, 7), (120, 8, 12, 5), (120, 11, 12, 6), (130, 9, 12, 6), (130, 12, 12, 8.5),
    (130, 15, 12, 8.5), (150, 12, 14, 7), (150, 15, 14, 10), (150, 19, 14, 10),
    (175, 12, 15, 11), (175, 15, 15, 11), (200, 15, 17, 12), (200, 20, 17, 12), (200, 25, 17, 12),
    (250, 25, 24, 12), (250, 35, 24, 18),
]

# ---------------------------------------------------------------- Siku tidak sama kaki : a, b, t, r1, r2
SIKU_TSK = [
    (90, 75, 9, 8.5, 6), (100, 75, 7, 10, 5), (100, 75, 10, 10, 7), (125, 75, 7, 10, 5),
    (125, 75, 10, 10, 7), (125, 75, 13, 10, 7), (125, 90, 10, 10, 7), (125, 90, 13, 10, 7),
    (150, 90, 9, 12, 6), (150, 90, 12, 12, 8.5), (150, 100, 9, 12, 6), (150, 100, 12, 12, 8.5),
    (150, 100, 15, 12, 8.5),
]

# ---------------------------------------------------------------- CNP / Lip channel : H, B, C, t
CNP = [
    (60, 30, 10, 1.6), (60, 30, 10, 2.0), (60, 30, 10, 2.3),
    (75, 35, 15, 1.6), (75, 35, 15, 2.0), (75, 35, 15, 2.3),
    (75, 45, 15, 1.6), (75, 45, 15, 2.0), (75, 45, 15, 2.3),
    (100, 50, 20, 1.6), (100, 50, 20, 2.0), (100, 50, 20, 2.3), (100, 50, 20, 2.8), (100, 50, 20, 3.2),
    (120, 40, 20, 3.2), (120, 60, 20, 2.3), (120, 60, 20, 3.2),
    (125, 50, 20, 2.0), (125, 50, 20, 2.3), (125, 50, 20, 3.2), (125, 50, 20, 4.0), (125, 50, 20, 4.5),
    (150, 50, 20, 2.3), (150, 50, 20, 3.2), (150, 50, 20, 4.5),
    (150, 65, 20, 2.3), (150, 65, 20, 3.2), (150, 75, 20, 3.2), (150, 75, 20, 4.0), (150, 75, 20, 4.5),
    (150, 75, 25, 4.5),
    (200, 75, 20, 2.3), (200, 75, 20, 3.2), (200, 75, 20, 4.0), (200, 75, 20, 4.5),
    (250, 75, 25, 4.5), (250, 75, 25, 6.0),
]

# ---------------------------------------------------------------- Pipa JIS G3444 STK / SNI 0068 : OD, [t...], kode A, inci
PIPA_STK = [
    (21.7, [2.0], "15A", "1/2"), (27.2, [2.0, 2.3], "20A", "3/4"), (34.0, [2.3], "25A", "1"),
    (42.7, [2.3, 2.5], "32A", "1-1/4"), (48.6, [2.3, 2.8, 3.2], "40A", "1-1/2"),
    (60.5, [2.3, 3.2, 4.0], "50A", "2"), (76.3, [2.8, 3.2, 4.0], "65A", "2-1/2"),
    (89.1, [2.8, 3.2], "80A", "3"), (101.6, [3.2, 4.0, 5.0], "90A", "3-1/2"),
    (114.3, [3.2, 3.5, 4.5, 6.0], "100A", "4"), (139.8, [3.6, 4.0, 4.5, 6.0], "125A", "5"),
    (165.2, [4.5, 5.0, 6.0, 7.1], "150A", "6"), (190.7, [4.5, 5.3, 6.0, 7.0, 8.2], "175A", "7"),
    (216.3, [4.5, 5.8, 6.0, 7.0, 8.0, 8.2], "200A", "8"),
    (267.4, [6.0, 6.6, 7.0, 8.0, 9.0, 9.3], "250A", "10"),
    (318.5, [6.0, 6.9, 8.0, 9.0, 10.3], "300A", "12"),
    (355.6, [6.4, 7.9, 9.0, 9.5, 12.0], "350A", "14"), (406.4, [7.9, 9.0, 9.5, 12.0], "400A", "16"),
    (457.2, [9.0, 9.5, 12.0], "450A", "18"), (508.0, [7.9, 9.0, 9.5, 12.0, 14.0], "500A", "20"),
]

# ---------------------------------------------------------------- Pipa ASTM A53 SCH 40 : inci, OD, t, DN
PIPA_SCH40 = [
    ("1/2", 21.3, 2.77, 15), ("3/4", 26.7, 2.87, 20), ("1", 33.4, 3.38, 25), ("1-1/4", 42.2, 3.56, 32),
    ("1-1/2", 48.3, 3.68, 40), ("2", 60.3, 3.91, 50), ("2-1/2", 73.0, 5.16, 65), ("3", 88.9, 5.49, 80),
    ("4", 114.3, 6.02, 100), ("5", 141.3, 6.55, 125), ("6", 168.3, 7.11, 150), ("8", 219.1, 8.18, 200),
    ("10", 273.1, 9.27, 250), ("12", 323.9, 10.31, 300),
]

# ---------------------------------------------------------------- Pipa galvanis medium BS 1387 / SNI 0039 : inci, OD, t, DN
PIPA_GALV = [
    ("1/2", 21.3, 2.6, 15), ("3/4", 26.9, 2.6, 20), ("1", 33.7, 3.2, 25), ("1-1/4", 42.4, 3.2, 32),
    ("1-1/2", 48.3, 3.2, 40), ("2", 60.3, 3.6, 50), ("2-1/2", 76.1, 3.6, 65), ("3", 88.9, 4.0, 80),
    ("4", 114.3, 4.5, 100), ("5", 139.7, 5.0, 125), ("6", 165.1, 5.0, 150),
]

# ---------------------------------------------------------------- Hollow (STKR JIS G3466) : H, B, [t...]
HOLLOW = [
    (20, 20, [1.2, 1.6]), (25, 25, [1.2, 1.6]), (30, 30, [1.2, 1.6, 2.0]), (40, 40, [1.6, 2.0, 2.3]),
    (50, 50, [1.6, 2.0, 2.3, 3.2]), (60, 60, [1.6, 2.3, 3.2]), (75, 75, [2.3, 3.2, 4.5]),
    (80, 80, [2.3, 3.2, 4.5]), (90, 90, [2.3, 3.2]), (100, 100, [2.3, 3.2, 4.0, 4.5, 6.0]),
    (125, 125, [3.2, 4.5, 5.0, 6.0]), (150, 150, [3.2, 4.5, 5.0, 6.0, 9.0]),
    (175, 175, [4.5, 5.0, 6.0]), (200, 200, [4.5, 6.0, 8.0, 9.0, 12.0]), (250, 250, [6.0, 8.0, 9.0, 12.0]),
    (300, 300, [6.0, 9.0, 12.0]),
    # persegi panjang
    (40, 20, [1.2, 1.6]), (50, 25, [1.2, 1.6, 2.0]), (50, 30, [1.6, 2.3]), (60, 30, [1.6, 2.3, 3.2]),
    (75, 45, [1.6, 2.3, 3.2]), (100, 50, [1.6, 2.3, 3.2, 4.5]), (125, 75, [2.3, 3.2, 4.0, 4.5, 6.0]),
    (150, 50, [2.3, 3.2]), (150, 100, [3.2, 4.5, 6.0, 9.0]), (200, 100, [4.5, 6.0, 9.0]),
    (200, 150, [4.5, 6.0, 9.0]), (250, 150, [6.0, 9.0]), (300, 200, [6.0, 9.0, 12.0]),
]

# ---------------------------------------------------------------- referensi standar
STANDAR = {
    "SNI9150": {"kode": "SNI 9150:2023", "judul": "Baja profil canai panas (Bj P) — diberlakukan wajib melalui Permenperin 65/2024",
                "url": "https://peraturan.go.id/filespengundangan/permenperin-no-65-tahun-2024.pdf"},
    "SNI2610": {"kode": "SNI 2610:2011", "judul": "Baja profil H hasil canai panas (Bj P H-Beam)",
                "url": "https://peraturan.go.id/filespengundangan/permenperin-no-41-tahun-2024.pdf"},
    "SNI7178": {"kode": "SNI 07-7178-2006", "judul": "Baja profil WF-beam proses canai panas (Bj P WF-Beam)", "url": ""},
    "SNI2054": {"kode": "SNI 07-2054-2006", "judul": "Baja profil siku sama kaki proses canai panas (Bj P Siku Sama Kaki)",
                "url": "https://peraturan.go.id/filespengundangan/permenperin-no-41-tahun-2024.pdf"},
    "SNI0052": {"kode": "SNI 07-0052-2006", "judul": "Baja profil kanal U proses canai panas (Bj P Kanal U)",
                "url": "https://peraturan.go.id/filespengundangan/permenperin-no-41-tahun-2024.pdf"},
    "SNI0068": {"kode": "SNI 0068:2013", "judul": "Pipa baja karbon untuk konstruksi umum (setara fungsi JIS G 3444 STK)",
                "url": "https://iapmo.org/media/j4pnlbyg/ss5-11-pipa-baja-karbon-untuk-konstruksi-umum-sni-0068-r01.pdf"},
    "SNI0039": {"kode": "SNI 0039 / SNI 39:2024", "judul": "Pipa baja lapis seng untuk saluran air",
                "url": "https://iapmo.org/media/0l1lntzm/ss5-7-pipa-baja-lapis-seng-untuk-saluran-air-sni-0039-r01.pdf"},
    "JIS3192": {"kode": "JIS G 3192", "judul": "Dimensi, massa & toleransi baja profil canai panas (seri ukuran acuan WF/H/I/U/L)", "url": ""},
    "JIS3350": {"kode": "JIS G 3350", "judul": "Light gauge steel sections (kanal C / CNP / lip channel)", "url": ""},
    "JIS3444": {"kode": "JIS G 3444", "judul": "Carbon steel tubes for general structure (STK 400/490)", "url": ""},
    "JIS3466": {"kode": "JIS G 3466", "judul": "Carbon steel square & rectangular tubes (STKR 400/490)",
                "url": "https://www.spindo.com/understanding-stk-stkr-standards-for-steel-pipes"},
    "ASTMA53": {"kode": "ASTM A53 / ASME B36.10M", "judul": "Pipa baja hitam/galvanis — ukuran NPS Schedule 40", "url": ""},
    "BS1387": {"kode": "BS 1387 (EN 10255) Medium", "judul": "Pipa galvanis kelas medium untuk air/umum", "url": ""},
    "EN10219": {"kode": "EN 10219-2", "judul": "Rumus jari-jari sudut hollow & konstanta torsi (dipakai untuk hitungan)", "url": ""},
}

# ---------------------------------------------------------------- referensi katalog vendor
VENDOR = {
    "GRP": {"nama": "PT Gunung Raja Paksi Tbk (merek Gunung Garuda / GG)",
            "produk": "WF, H-Beam, siku, pelat; IWF 150x75–600x200, H-Beam 100x100–350x350 (ukuran lain sesuai pesanan)",
            "url": "https://www.scribd.com/document/585180242/t-Grp-Catalogue-28102021",
            "ket": "Katalog GRP 2021 (salinan Scribd)"},
    "GG": {"nama": "Gunung Garuda — tabel profil WF / H-Beam",
           "produk": "Tabel dimensi & properti WF dan H-Beam (katalog lama)",
           "url": "https://www.scribd.com/doc/235516667/GRD-NewCatalogue",
           "ket": "Katalog Gunung Garuda (salinan Scribd)"},
    "GYS": {"nama": "PT Garuda Yamato Steel (JV Yamato Kogyo – GRP)",
            "produk": "H-Beam & WF canai panas", "url": "", "ket": "Hubungi pabrik/distributor resmi"},
    "KS": {"nama": "PT Krakatau Steel (Persero) Tbk — subholding baja konstruksi (PT Krakatau Wajatama)",
           "produk": "Profil H & I-beam, WF, kanal UNP, siku, baja tulangan",
           "url": "https://www.krakatausteel.com", "ket": "Situs resmi Krakatau Steel"},
    "MS": {"nama": "PT Master Steel Manufacturing",
           "produk": "Siku, kanal (dipasarkan lewat distributor)", "url": "", "ket": "Cek katalog distributor"},
    "SPINDO": {"nama": "PT Steel Pipe Industry of Indonesia Tbk (SPINDO)",
               "produk": "Pipa STK (JIS G3444), hollow STKR (JIS G3466), pipa galvanis, STKM",
               "url": "https://www.spindo.com", "ket": "Situs resmi SPINDO"},
    "BAKRIE": {"nama": "PT Bakrie Pipe Industries",
               "produk": "Pipa ERW 1,5\"–24\", pipa struktur, pipa tiang pancang, ASTM A53 SCH 40",
               "url": "https://www.steelonthenet.com/directory/pipe/bakrie-pipe.html", "ket": "Profil di direktori steelonthenet"},
    "KHI": {"nama": "PT KHI Pipe Industries (grup Krakatau Steel)",
            "produk": "Pipa baja las spiral & ERW diameter besar", "url": "https://www.krakatausteel.com", "ket": "Melalui grup Krakatau Steel"},
    "LOKAL_CNP": {"nama": "Rollformer / distributor lokal",
                  "produk": "Kanal C (CNP) lip channel hitam & galvanis, sesuai JIS G 3350",
                  "url": "", "ket": "Ukuran & tebal aktual (sering di bawah nominal) wajib dicek ke vendor"},
}

TIPE = {
    "WF": {"label": "WF / IWF", "std": ["SNI9150", "SNI7178", "JIS3192"], "vendor": ["GRP", "GG", "GYS", "KS"],
           "alias": "wf iwf wide flange balok"},
    "H": {"label": "H-Beam", "std": ["SNI9150", "SNI2610", "JIS3192"], "vendor": ["GRP", "GG", "GYS", "KS"],
          "alias": "h hbeam h-beam hb kolom wide flange"},
    "I": {"label": "I-Beam (INP/JIS)", "std": ["SNI9150", "JIS3192"], "vendor": ["KS"],
          "alias": "i ibeam i-beam inp profil i"},
    "T": {"label": "Profil T (CT)", "std": ["JIS3192"], "vendor": ["GRP", "GG", "GYS"],
          "alias": "t ct tee profil potongan"},
    "UNP": {"label": "Kanal U (UNP)", "std": ["SNI9150", "SNI0052", "JIS3192"], "vendor": ["KS", "MS", "GRP"],
            "alias": "unp kanal u channel u canal"},
    "L": {"label": "Siku sama kaki", "std": ["SNI9150", "SNI2054", "JIS3192"], "vendor": ["KS", "MS", "GRP"],
          "alias": "l siku angle besi siku sama kaki"},
    "LU": {"label": "Siku tidak sama kaki", "std": ["SNI9150", "JIS3192"], "vendor": ["KS", "MS"],
           "alias": "l siku angle tidak sama kaki unequal"},
    "CNP": {"label": "Kanal C (CNP)", "std": ["JIS3350"], "vendor": ["LOKAL_CNP"],
            "alias": "cnp kanal c lip channel c gording c-channel"},
    "PIPA": {"label": "Pipa bulat", "std": ["SNI0068", "JIS3444", "ASTMA53", "SNI0039", "BS1387"],
             "vendor": ["SPINDO", "BAKRIE", "KHI"], "alias": "pipa pipe chs tube bulat"},
    "HOLLOW": {"label": "Hollow kotak (SHS/RHS)", "std": ["JIS3466", "EN10219"], "vendor": ["SPINDO"],
               "alias": "hollow kotak shs rhs stkr box tube persegi"},
}
