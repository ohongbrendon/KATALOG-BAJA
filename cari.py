"""Cari profil baja dari terminal.

Contoh:
  python cari.py WF 300x150
  python cari.py siku 50x5
  python cari.py wf --zx 800          (WF teringan dengan Zx >= 800 cm3)
  python cari.py hollow 100 --ix 200
"""
import argparse
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))


def load():
    with open(os.path.join(ROOT, "data", "katalog_baja.json"), encoding="utf-8") as f:
        return json.load(f)


def tokens(q):
    q = q.lower().replace(",", ".").replace("×", "x").replace("*", "x")
    q = re.sub(r"([a-z])(\d)", r"\1 \2", q)
    q = re.sub(r"(\d)([a-z])", r"\1 \2", q)
    nums, texts = [], []
    for p in re.split(r"[\sx]+", q):
        if not p:
            continue
        if re.fullmatch(r"\d*\.?\d+", p):
            nums.append(float(p))
        else:
            texts.append(p)
    return texts, nums


def main():
    ap = argparse.ArgumentParser(description="Cari profil baja (katalog Indonesia)")
    ap.add_argument("query", nargs="*")
    for k in ("ix", "iy", "sx", "zx", "a"):
        ap.add_argument("--" + k, type=float, help=f"minimum {k}")
    ap.add_argument("--wmax", type=float, help="berat maksimum kg/m")
    ap.add_argument("-n", type=int, default=15, help="jumlah hasil")
    a = ap.parse_args()
    d = load()
    texts, nums = tokens(" ".join(a.query))
    req = {"Ix": a.ix, "Iy": a.iy, "Sx": a.sx, "Zx": a.zx, "A": a.a}
    out = []
    for it in d["items"]:
        t = d["meta"]["tipe"][it["tipe"]]
        hay = (t["alias"] + " " + t["label"] + " " + it["nama"] + " " + it.get("alias", "")).lower()
        words = re.split(r"[\s()/,]+", hay)
        if not all((w in words) if len(w) <= 2 else any(x.startswith(w) for x in words) for w in texts):
            continue
        pool = list(it["nums"])
        ok = True
        for n in nums:
            m = next((i for i, x in enumerate(pool) if abs(x - n) < 1e-6), None)
            if m is None:
                ok = False
                break
            pool.pop(m)
        if not ok:
            continue
        if any(v is not None and it.get(k, 0) < v for k, v in req.items()):
            continue
        if a.wmax is not None and it["W"] > a.wmax:
            continue
        out.append(it)
    if any(v is not None for v in req.values()):
        out.sort(key=lambda i: i["W"])
    print(f"{len(out)} profil cocok\n")
    print(f"{'Profil':34s}{'kg/m':>8s}{'A cm2':>9s}{'Ix cm4':>10s}{'Iy cm4':>10s}{'Sx cm3':>9s}{'Zx cm3':>9s}{'rx':>7s}{'ry':>7s}")
    for it in out[:a.n]:
        print(f"{it['nama'][:33]:34s}{it['W']:8.2f}{it['A']:9.2f}{it['Ix']:10.4g}{it['Iy']:10.4g}"
              f"{it['Sx']:9.4g}{it['Zx']:9.4g}{it['rx']:7.3g}{it['ry']:7.3g}")
    if out:
        t = d["meta"]["tipe"][out[0]["tipe"]]
        print("\nStandar :", ", ".join(d["meta"]["standar"][s]["kode"] for s in t["std"]))
        print("Vendor  :", "; ".join(d["meta"]["vendor"][v]["nama"] for v in t["vendor"]))


if __name__ == "__main__":
    main()
