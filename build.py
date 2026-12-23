"""Bangun database katalog baja + halaman pencarian.

Jalankan:  python build.py
Hasil   :  data/katalog_baja.json, data/katalog_baja.csv, index.html
"""
import csv
import json
import math
import os

import data_profil as D
import geometri as G

ROOT = os.path.dirname(os.path.abspath(__file__))
KG_PER_MM2 = 7850e-6  # kg/m per mm2 luas (rho = 7850 kg/m3)


def fmt(v):
    return ("%g" % v)


def _rdp(pts, eps):
    """Ramer-Douglas-Peucker untuk menyederhanakan garis gambar (hanya untuk tampilan)."""
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1e-9
    dmax, idx = 0.0, 0
    for i in range(1, len(pts) - 1):
        d = abs((x2 - x1) * (y1 - pts[i][1]) - (x1 - pts[i][0]) * (y2 - y1)) / L
        if d > dmax:
            dmax, idx = d, i
    if dmax <= eps:
        return [pts[0], pts[-1]]
    return _rdp(pts[:idx + 1], eps)[:-1] + _rdp(pts[idx:], eps)


def round_rings(rings, nd=1):
    xs = [p[0] for r in rings for p in r]
    ys = [p[1] for r in rings for p in r]
    eps = 0.004 * max(max(xs) - min(xs), max(ys) - min(ys))
    out = []
    for r in rings:
        r = list(r)
        k = max(range(len(r)), key=lambda i: (r[i][0] - r[0][0]) ** 2 + (r[i][1] - r[0][1]) ** 2)
        s = _rdp(r[:k + 1], eps)[:-1] + _rdp(r[k:] + [r[0]], eps)[:-1]
        out.append([[round(x, nd), round(y, nd)] for x, y in s])
    return out


# ---------------------------------------------------------------- konstruksi geometri
SLOPE_I = 0.14     # kemiringan sisi dalam sayap I-beam JIS (8 derajat)
SLOPE_UNP = 0.085  # kemiringan sisi dalam sayap kanal U JIS (~5 derajat)


def ring_I(H, B, tw, tf, r, r2=0.0, slope=0.0):
    """Profil I/H simetris, titik asal di kiri-bawah. tf diukur di tengah lebar sayap luar
    (untuk sayap miring)."""
    xw0, xw1 = (B - tw) / 2, (B + tw) / 2
    xm = xw0 / 2
    ti, tt = tf + slope * xm, tf - slope * xm   # tebal di pangkal badan & di ujung sayap
    v = [(0, 0), (B, 0), (B, tt), (xw1, ti), (xw1, H - ti), (B, H - tt), (B, H), (0, H), (0, H - tt),
         (xw0, H - ti), (xw0, ti), (0, tt)]
    rad = [0, 0, r2, r, r, r2, 0, 0, r2, r, r, r2]
    return [G.fillet_polygon(v, rad)]


def ring_U(H, B, tw, tf, r1, r2, slope=SLOPE_UNP):
    xm = tw + (B - tw) / 2
    ti, tt = tf + slope * (xm - tw), tf - slope * (B - xm)
    v = [(0, 0), (B, 0), (B, tt), (tw, ti), (tw, H - ti), (B, H - tt), (B, H), (0, H)]
    rad = [0, 0, r2, r1, r1, r2, 0, 0]
    return [G.fillet_polygon(v, rad)]


def ring_L(a, b, t, r1, r2):
    """a = kaki vertikal, b = kaki horizontal; sudut siku di (0,0)."""
    v = [(0, 0), (b, 0), (b, t), (t, t), (t, a), (0, a)]
    rad = [0, 0, r2, r1, r2, 0]
    return [G.fillet_polygon(v, rad)]


def ring_T(d, B, tw, tf, r):
    """Profil T, sayap di atas. d = tinggi total."""
    xw0, xw1 = (B - tw) / 2, (B + tw) / 2
    v = [(xw0, 0), (xw1, 0), (xw1, d - tf), (B, d - tf), (B, d), (0, d), (0, d - tf), (xw0, d - tf)]
    rad = [0, 0, r, 0, 0, 0, 0, r]
    return [G.fillet_polygon(v, rad)]


def path_CNP(H, B, C, t):
    h = t / 2
    pts = [(B - h, H - C), (B - h, H - h), (h, H - h), (h, h), (B - h, h), (B - h, C)]
    return G.fillet_path(pts, 1.5 * t)  # jari-jari dalam = t  -> garis tengah 1,5t


def ring_box(H, B, t):
    ro = 2.0 * t if t <= 6 else (2.5 * t if t <= 10 else 3.0 * t)
    ri = ro - t
    outer = G.fillet_polygon([(0, 0), (B, 0), (B, H), (0, H)], [ro] * 4)
    inner = G.fillet_polygon([(t, t), (B - t, t), (B - t, H - t), (t, H - t)], [ri] * 4)
    return [G.orient(outer, True), G.orient(inner, False)], ro


def ring_pipe(D_, t):
    R = D_ / 2
    return [G.orient(G.circle(R, R, R, 96), True), G.orient(G.circle(R, R, R - t, 96), False)]


def _v_axis_angle(p):
    """Sudut (derajat, dari sumbu x) arah sumbu utama lemah v."""
    th = 0.5 * math.atan2(-2 * p["Ixy"], p["Ix"] - p["Iy"])
    def I(t):
        return p["Ix"] * math.cos(t) ** 2 + p["Iy"] * math.sin(t) ** 2 - 2 * p["Ixy"] * math.sin(t) * math.cos(t)
    cand = min((th, th + math.pi / 2), key=I)
    return round(math.degrees(cand), 2)


# ---------------------------------------------------------------- satu item katalog
def make_item(tipe, nama, dims, dims_list, rings, extra=None, exact=None, outline_rings=None, catatan=""):
    p = G.section_properties(rings)
    if exact:
        p.update(exact)
    A = p["A"]
    it = {
        "id": "",
        "tipe": tipe,
        "nama": nama,
        "dims": dims,
        "nums": dims_list,
        "A": A / 100,                     # cm2
        "W": A * KG_PER_MM2,              # kg/m
        "Ix": p["Ix"] / 1e4, "Iy": p["Iy"] / 1e4,
        "Sx": p["Sx"] / 1e3, "Sy": p["Sy"] / 1e3,
        "Zx": p["Zx"] / 1e3, "Zy": p["Zy"] / 1e3,
        "rx": math.sqrt(p["Ix"] / A) / 10, "ry": math.sqrt(p["Iy"] / A) / 10,
        "cx": p["cx"] / 10, "cy": p["cy"] / 10,
    }
    if tipe in ("L", "LU"):
        it.update({"Iu": p["Iu"] / 1e4, "Iv": p["Iv"] / 1e4,
                   "ru": math.sqrt(p["Iu"] / A) / 10, "rv": math.sqrt(p["Iv"] / A) / 10,
                   "alpha": abs(p["alpha"]), "vang": _v_axis_angle(p)})
    if extra:
        it.update(extra)
    it["outline"] = round_rings(outline_rings or rings)
    it["catatan"] = catatan
    return it


def build_items():
    items = []

    for H, B, tw, tf, r in D.WF:
        J = (2 * B * tf ** 3 + (H - 2 * tf) * tw ** 3) / 3
        it = make_item("WF", f"WF {fmt(H)}x{fmt(B)}x{fmt(tw)}x{fmt(tf)}",
                       {"H": H, "B": B, "tw": tw, "tf": tf, "r": r}, [H, B, tw, tf], ring_I(H, B, tw, tf, r))
        it["J"] = J / 1e4
        it["Cw"] = it["Iy"] * 1e4 * (H - tf) ** 2 / 4 / 1e6
        items.append(it)

    for H, B, tw, tf, r in D.HB:
        J = (2 * B * tf ** 3 + (H - 2 * tf) * tw ** 3) / 3
        it = make_item("H", f"H {fmt(H)}x{fmt(B)}x{fmt(tw)}x{fmt(tf)}",
                       {"H": H, "B": B, "tw": tw, "tf": tf, "r": r}, [H, B, tw, tf], ring_I(H, B, tw, tf, r))
        it["J"] = J / 1e4
        it["Cw"] = it["Iy"] * 1e4 * (H - tf) ** 2 / 4 / 1e6
        items.append(it)

    for H, B, tw, tf, r1, r2 in D.IB:
        J = (2 * B * tf ** 3 + (H - 2 * tf) * tw ** 3) / 3
        it = make_item("I", f"I {fmt(H)}x{fmt(B)}x{fmt(tw)}x{fmt(tf)}",
                       {"H": H, "B": B, "tw": tw, "tf": tf, "r1": r1, "r2": r2}, [H, B, tw, tf],
                       ring_I(H, B, tw, tf, r1, r2, SLOPE_I),
                       catatan="Sayap miring 14% (8°); tf diukur di tengah lebar sayap.")
        it["J"] = J / 1e4
        it["Cw"] = it["Iy"] * 1e4 * (H - tf) ** 2 / 4 / 1e6
        items.append(it)

    # T dibelah dari WF & H
    for src, tbl in (("WF", D.WF), ("H", D.HB)):
        for H, B, tw, tf, r in tbl:
            d = H / 2
            J = (B * tf ** 3 + (d - tf) * tw ** 3) / 3
            it = make_item("T", f"CT {fmt(d)}x{fmt(B)}x{fmt(tw)}x{fmt(tf)}",
                           {"d": d, "B": B, "tw": tw, "tf": tf, "r": r}, [d, B, tw, tf], ring_T(d, B, tw, tf, r),
                           catatan=f"Potongan dari {src} {fmt(H)}x{fmt(B)}x{fmt(tw)}x{fmt(tf)}. cy diukur dari ujung badan (bawah).")
            it["J"] = J / 1e4
            items.append(it)

    for H, B, tw, tf, r1, r2 in D.UNP:
        J = (2 * B * tf ** 3 + (H - 2 * tf) * tw ** 3) / 3
        bp, hp = B - tw / 2, H - tf
        Cw = tf * bp ** 3 * hp ** 2 / 12 * (3 * bp * tf + 2 * hp * tw) / (6 * bp * tf + hp * tw)
        it = make_item("UNP", f"UNP {fmt(H)}x{fmt(B)}x{fmt(tw)}x{fmt(tf)}",
                       {"H": H, "B": B, "tw": tw, "tf": tf, "r1": r1, "r2": r2}, [H, B, tw, tf],
                       ring_U(H, B, tw, tf, r1, r2),
                       catatan="Sayap miring ±8,5% (tf di tengah lebar sayap). cx diukur dari punggung badan.")
        it["J"] = J / 1e4
        it["Cw"] = Cw / 1e6
        items.append(it)

    for a, t, r1, r2 in D.SIKU:
        it = make_item("L", f"L {fmt(a)}x{fmt(a)}x{fmt(t)}", {"a": a, "b": a, "t": t, "r1": r1, "r2": r2},
                       [a, a, t], ring_L(a, a, t, r1, r2), catatan="cx, cy diukur dari punggung kaki.")
        it["J"] = (2 * a - t) * t ** 3 / 3 / 1e4
        items.append(it)

    for a, b, t, r1, r2 in D.SIKU_TSK:
        it = make_item("LU", f"L {fmt(a)}x{fmt(b)}x{fmt(t)}", {"a": a, "b": b, "t": t, "r1": r1, "r2": r2},
                       [a, b, t], ring_L(a, b, t, r1, r2),
                       catatan="Kaki a vertikal, b horizontal. cx, cy diukur dari punggung kaki.")
        it["J"] = (a + b - t) * t ** 3 / 3 / 1e4
        items.append(it)

    for H, B, C, t in D.CNP:
        path = path_CNP(H, B, C, t)
        ring = G.thick_polyline(path, t)
        L = G.path_length(path)
        it = make_item("CNP", f"C {fmt(H)}x{fmt(B)}x{fmt(C)}x{fmt(t)}", {"H": H, "B": B, "C": C, "t": t},
                       [H, B, C, t], [ring],
                       catatan="Jari-jari dalam sudut = t (JIS G 3350). cx diukur dari punggung badan.")
        it["J"] = L * t ** 3 / 3 / 1e4
        items.append(it)

    def pipe_item(kelompok, nama, D_, t, nums, extra_alias, catatan):
        d = D_ - 2 * t
        A = math.pi / 4 * (D_ ** 2 - d ** 2)
        I = math.pi / 64 * (D_ ** 4 - d ** 4)
        S = I / (D_ / 2)
        Z = (D_ ** 3 - d ** 3) / 6
        exact = dict(A=A, Ix=I, Iy=I, Sx=S, Sy=S, Zx=Z, Zy=Z, cx=D_ / 2, cy=D_ / 2)
        R = D_ / 2
        outline = [G.circle(R, R, R, 48), G.circle(R, R, R - t, 48)]
        it = make_item("PIPA", nama, {"D": D_, "t": t}, nums, ring_pipe(D_, t), exact=exact,
                       outline_rings=outline, catatan=catatan)
        it["J"] = 2 * I / 1e4
        it["kelompok"] = kelompok
        it["alias"] = extra_alias
        it["inch"] = nums[2]
        return it

    def inch_alias(inc, dn, kodeA=None):
        val = _inch_value(inc)
        s = f'{inc}" {fmt(val)}" {fmt(val)}in {fmt(val)}inch DN{dn} dn{dn}'
        if kodeA:
            s += f" {kodeA}"
        return s, val

    for D_, ts, kodeA, inc in D.PIPA_STK:
        dn = int(kodeA[:-1])
        al, val = inch_alias(inc, dn, kodeA)
        for t in ts:
            items.append(pipe_item("STK", f'Pipa STK Ø{fmt(D_)}x{fmt(t)} ({kodeA} / {inc}")', D_, t,
                                   [D_, t, val, dn], al + " stk sni0068 jis",
                                   "JIS G 3444 / SNI 0068 — pipa struktur (STK 400/490)."))
    for inc, D_, t, dn in D.PIPA_SCH40:
        al, val = inch_alias(inc, dn)
        items.append(pipe_item("SCH40", f'Pipa SCH40 {inc}" Ø{fmt(D_)}x{fmt(t)}', D_, t, [D_, t, val, dn],
                               al + " sch40 sch 40 schedule astm a53 hitam",
                               "ASTM A53 Gr.B / ASME B36.10M Schedule 40."))
    for inc, D_, t, dn in D.PIPA_GALV:
        al, val = inch_alias(inc, dn)
        items.append(pipe_item("MEDIUM", f'Pipa Galvanis Medium {inc}" Ø{fmt(D_)}x{fmt(t)}', D_, t,
                               [D_, t, val, dn], al + " galvanis medium bs1387 sni0039 gip",
                               "BS 1387 / EN 10255 Medium, SNI 0039 — umumnya untuk air; untuk struktur pakai STK/SCH40."))

    for H, B, ts in D.HOLLOW:
        for t in ts:
            rings, ro = ring_box(H, B, t)
            bm, hm = B - t, H - t
            rm = ro - t / 2
            Am = bm * hm - (4 - math.pi) * rm ** 2
            p = 2 * (bm + hm) - 2 * (4 - math.pi) * rm
            k = 2 * Am * t / p
            J = t ** 3 * p / 3 + 2 * k * Am
            it = make_item("HOLLOW", f"Hollow {fmt(H)}x{fmt(B)}x{fmt(t)}", {"H": H, "B": B, "t": t, "ro": ro},
                           [H, B, t], rings,
                           catatan=f"Jari-jari sudut luar diasumsikan {fmt(ro)} mm (EN 10219). Profil ≤ 2 mm umumnya hollow galvanis non-struktural.")
            it["J"] = J / 1e4
            it["kelompok"] = "SHS" if H == B else "RHS"
            items.append(it)

    for i, it in enumerate(items):
        it["id"] = i + 1
    return items


def _inch_value(s):
    if "-" in s:
        w, f = s.split("-")
        a, b = f.split("/")
        return int(w) + int(a) / int(b)
    if "/" in s:
        a, b = s.split("/")
        return int(a) / int(b)
    return float(s)


# ---------------------------------------------------------------- tulis keluaran
NUM_KEYS = ["A", "W", "Ix", "Iy", "Sx", "Sy", "Zx", "Zy", "rx", "ry", "cx", "cy", "J", "Cw", "Iu", "Iv", "ru", "rv", "alpha"]


def rounded(it):
    out = dict(it)
    for k in NUM_KEYS:
        if k in out and out[k] is not None:
            v = out[k]
            out[k] = float("%.4g" % v) if abs(v) < 1000 else round(v, 1)
    return out


def main():
    items = [rounded(i) for i in build_items()]
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    meta = {"tipe": D.TIPE, "standar": D.STANDAR, "vendor": D.VENDOR}

    full = {"meta": meta, "items": [{k: v for k, v in i.items() if k != "outline"} for i in items]}
    with open(os.path.join(ROOT, "data", "katalog_baja.json"), "w", encoding="utf-8") as f:
        json.dump(full, f, ensure_ascii=False, indent=1)

    cols = ["id", "tipe", "nama", "W", "A", "Ix", "Iy", "Sx", "Sy", "Zx", "Zy", "rx", "ry", "cx", "cy", "J", "Cw",
            "Iu", "Iv", "ru", "rv", "alpha", "dimensi", "standar", "vendor"]
    with open(os.path.join(ROOT, "data", "katalog_baja.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(cols)
        for it in items:
            t = D.TIPE[it["tipe"]]
            row = []
            for c in cols:
                if c == "dimensi":
                    row.append(" ".join(f"{k}={fmt(v)}" for k, v in it["dims"].items()))
                elif c == "standar":
                    row.append(", ".join(D.STANDAR[s]["kode"] for s in t["std"]))
                elif c == "vendor":
                    row.append(", ".join(D.VENDOR[v]["nama"] for v in t["vendor"]))
                else:
                    v = it.get(c, "")
                    row.append(str(v).replace(".", ",") if isinstance(v, float) else v)
            w.writerow(row)

    # tabel berat besi beton per diameter (untuk Excel / RAB)
    with open(os.path.join(ROOT, "data", "tulangan_berat.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["diameter_mm", "sebutan", "luas_mm2", "keliling_mm", "berat_kg_per_m", "berat_per_batang_12m_kg", "batang_per_ton"])
        for d, k in [(6, "P6"), (8, "P8"), (10, "P10/D10"), (12, "P12"), (13, "D13"), (16, "P16/D16"), (19, "D19"),
                     (22, "D22"), (25, "D25"), (29, "D29"), (32, "D32"), (36, "D36"), (40, "D40"), (50, "D50")]:
            A = math.pi / 4 * d * d
            kg = A * KG_PER_MM2
            w.writerow([d, k] + [("%.4g" % v).replace(".", ",") for v in (A, math.pi * d, kg, kg * 12, 1000 / (kg * 12))])

    payload = json.dumps({"meta": meta, "items": items}, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(ROOT, "template.html"), encoding="utf-8") as f:
        html = f.read()
    html = html.replace("/*__DATA__*/null", payload)
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    counts = {}
    for it in items:
        counts[it["tipe"]] = counts.get(it["tipe"], 0) + 1
    print("Total profil:", len(items), counts)
    print("Tulis: data/katalog_baja.json, data/katalog_baja.csv, index.html (%d kB)" % (len(html) // 1024))


if __name__ == "__main__":
    main()
