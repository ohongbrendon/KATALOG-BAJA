"""Cek hasil hitungan build.py terhadap nilai tabel katalog (JIS / Gunung Garuda).

Jalankan: python test_verifikasi.py   (toleransi 2,5 %)
"""
import build

# nama -> {properti: nilai tabel}  (satuan cm2, kg/m, cm4, cm3)
REFERENSI = {
    "WF 150x75x5x7": {"A": 17.85, "W": 14.0, "Ix": 666, "Iy": 49.5, "Sx": 88.8},
    "WF 200x100x5.5x8": {"A": 27.16, "W": 21.3, "Ix": 1840, "Iy": 134, "Sx": 184},
    "WF 300x150x6.5x9": {"A": 46.78, "W": 36.7, "Ix": 7210, "Iy": 508, "Sx": 481},
    "WF 400x200x8x13": {"A": 84.12, "W": 66.0, "Ix": 23700, "Iy": 1740, "Sx": 1190},
    "WF 600x200x11x17": {"A": 134.4, "W": 106, "Ix": 77600, "Sx": 2590},
    "H 200x200x8x12": {"A": 63.53, "W": 49.9, "Ix": 4720, "Iy": 1600, "Sx": 472},
    "H 300x300x10x15": {"A": 119.8, "W": 94.0, "Ix": 20400, "Iy": 6750, "Sx": 1360},
    "H 400x400x13x21": {"A": 218.7, "W": 172, "Ix": 66600, "Iy": 22400, "Sx": 3330},
    "UNP 100x50x5x7.5": {"A": 11.92, "W": 9.36, "Ix": 188, "Iy": 26.0, "cx": 1.54},
    "UNP 150x75x6.5x10": {"A": 23.71, "W": 18.6, "Ix": 861, "Iy": 117, "cx": 2.28},
    "UNP 200x80x7.5x11": {"A": 31.33, "Ix": 1950, "Iy": 168, "cx": 2.21},
    "UNP 380x100x10.5x16": {"A": 69.39, "Ix": 14500, "Iy": 535, "cx": 2.41},
    "I 150x75x5.5x9.5": {"A": 21.83, "Ix": 819, "Iy": 57.5},
    "I 200x100x7x10": {"A": 33.06, "Ix": 2170, "Iy": 138},
    "I 300x150x8x13": {"A": 61.58, "Ix": 9480, "Iy": 588},
    "L 50x50x5": {"A": 4.802, "W": 3.77, "Ix": 11.1, "cy": 1.41},
    "L 100x100x10": {"A": 19.00, "W": 14.9, "Ix": 175, "cy": 2.82},
    "C 100x50x20x2.3": {"A": 5.172, "W": 4.06, "Ix": 80.7, "Iy": 19.0},
    "C 150x50x20x3.2": {"A": 8.607, "W": 6.76, "Ix": 280, "Iy": 28.3},
    "Hollow 100x100x3.2": {"A": 12.13, "W": 9.52, "Ix": 187},
    "Hollow 50x50x2.3": {"A": 4.204, "W": 3.30},
}


def main():
    items = {i["nama"]: i for i in build.build_items()}
    gagal = 0
    for nama, ref in REFERENSI.items():
        it = items.get(nama)
        if not it:
            print("TIDAK ADA :", nama)
            gagal += 1
            continue
        for k, v in ref.items():
            e = (it[k] - v) / v * 100
            ok = abs(e) <= 2.5
            gagal += not ok
            print(f"{'OK ' if ok else 'XX '} {nama:22s} {k:3s} hitung={it[k]:10.4g}  tabel={v:10.4g}  selisih={e:+.2f}%")
    # pipa: rumus eksak
    p = next(i for n, i in items.items() if n.startswith("Pipa SCH40 4\""))
    print(f"OK  {p['nama']} A={p['A']:.3f} cm2 W={p['W']:.2f} kg/m (ASME B36.10: 16.07 kg/m)")
    gagal += abs(p["W"] - 16.07) / 16.07 > 0.01
    print("\nGAGAL:", gagal)
    raise SystemExit(1 if gagal else 0)


if __name__ == "__main__":
    main()
