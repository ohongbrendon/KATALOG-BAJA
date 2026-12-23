"""Mesin hitung properti penampang dari geometri poligon.

Semua satuan masukan mm. Penampang direpresentasikan sebagai daftar "ring"
(poligon tertutup). Ring padat berorientasi CCW, ring lubang berorientasi CW,
sehingga integral Green langsung menghasilkan properti netto.
"""
import math


# ---------------------------------------------------------------- poligon dasar
def signed_area(ring):
    s = 0.0
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return s / 2.0


def orient(ring, ccw=True):
    a = signed_area(ring)
    if (a > 0) != ccw:
        return list(reversed(ring))
    return list(ring)


def fillet_polygon(verts, radii, nseg=16):
    """Bulatkan sudut poligon. radii[i] = jari-jari pada verteks i (0 = tajam).
    Berlaku untuk sudut cembung maupun cekung."""
    out = []
    n = len(verts)
    for i in range(n):
        P = verts[i]
        r = radii[i]
        if not r:
            out.append(P)
            continue
        A = verts[i - 1]
        B = verts[(i + 1) % n]
        u1 = _unit((A[0] - P[0], A[1] - P[1]))
        u2 = _unit((B[0] - P[0], B[1] - P[1]))
        cosang = max(-1.0, min(1.0, u1[0] * u2[0] + u1[1] * u2[1]))
        half = math.acos(cosang) / 2.0
        d = r / math.tan(half)
        T1 = (P[0] + u1[0] * d, P[1] + u1[1] * d)
        T2 = (P[0] + u2[0] * d, P[1] + u2[1] * d)
        bis = _unit((u1[0] + u2[0], u1[1] + u2[1]))
        h = r / math.sin(half)
        C = (P[0] + bis[0] * h, P[1] + bis[1] * h)
        a0 = math.atan2(T1[1] - C[1], T1[0] - C[0])
        a1 = math.atan2(T2[1] - C[1], T2[0] - C[0])
        da = a1 - a0
        while da > math.pi:
            da -= 2 * math.pi
        while da < -math.pi:
            da += 2 * math.pi
        for k in range(nseg + 1):
            a = a0 + da * k / nseg
            out.append((C[0] + r * math.cos(a), C[1] + r * math.sin(a)))
    return out


def _unit(v):
    L = math.hypot(v[0], v[1])
    return (v[0] / L, v[1] / L)


def circle(cx, cy, r, n=96):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def thick_polyline(path, t):
    """Poligon dari garis tengah (sudah dibulatkan) dengan tebal t (offset miter)."""
    n = len(path)
    normals = []
    for i in range(n - 1):
        dx = path[i + 1][0] - path[i][0]
        dy = path[i + 1][1] - path[i][1]
        L = math.hypot(dx, dy)
        normals.append((-dy / L, dx / L))
    left, right = [], []
    for i in range(n):
        if i == 0:
            nv = normals[0]
            s = 1.0
        elif i == n - 1:
            nv = normals[-1]
            s = 1.0
        else:
            a, b = normals[i - 1], normals[i]
            m = _unit((a[0] + b[0], a[1] + b[1]))
            cos = m[0] * a[0] + m[1] * a[1]
            nv = m
            s = 1.0 / cos
        h = t / 2.0 * s
        left.append((path[i][0] + nv[0] * h, path[i][1] + nv[1] * h))
        right.append((path[i][0] - nv[0] * h, path[i][1] - nv[1] * h))
    return orient(left + list(reversed(right)), True)


def fillet_path(pts, r, nseg=16):
    """Bulatkan sudut dalam sebuah polyline terbuka dengan jari-jari r."""
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        sub = fillet_polygon([pts[i - 1], pts[i], pts[i + 1]], [0, r, 0], nseg)
        out.extend(sub[1:-1])
    out.append(pts[-1])
    return out


def path_length(pts):
    return sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))


# ---------------------------------------------------------------- integral luas
def _ring_integrals(ring):
    A = Qx = Qy = Ixx = Iyy = Ixy = 0.0
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        c = x1 * y2 - x2 * y1
        A += c
        Qx += (y1 + y2) * c
        Qy += (x1 + x2) * c
        Ixx += (y1 * y1 + y1 * y2 + y2 * y2) * c
        Iyy += (x1 * x1 + x1 * x2 + x2 * x2) * c
        Ixy += (x1 * y2 + 2 * x1 * y1 + 2 * x2 * y2 + x2 * y1) * c
    return A / 2, Qx / 6, Qy / 6, Ixx / 12, Iyy / 12, Ixy / 24


def integrals(rings):
    tot = [0.0] * 6
    for r in rings:
        for k, v in enumerate(_ring_integrals(r)):
            tot[k] += v
    return tot


def _clip(ring, axis, val, keep_above):
    """Sutherland-Hodgman: potong ring dengan setengah bidang coord[axis] >= val (atau <=)."""
    def inside(p):
        return p[axis] >= val if keep_above else p[axis] <= val

    out = []
    n = len(ring)
    for i in range(n):
        P = ring[i]
        Q = ring[(i + 1) % n]
        ip, iq = inside(P), inside(Q)
        if ip:
            out.append(P)
        if ip != iq:
            t = (val - P[axis]) / (Q[axis] - P[axis])
            out.append((P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t))
    return out


def _part(rings, axis, val, above):
    A = Q = 0.0
    for r in rings:
        c = _clip(r, axis, val, above)
        if len(c) < 3:
            continue
        a, qx, qy, *_ = _ring_integrals(c)
        A += a
        Q += qx if axis == 1 else qy
    return A, Q


def plastic_modulus(rings, axis):
    """axis=1 -> Zx (garis netral horizontal), axis=0 -> Zy."""
    pts = [p for r in rings for p in r]
    lo = min(p[axis] for p in pts)
    hi = max(p[axis] for p in pts)
    Atot = integrals(rings)[0]
    for _ in range(80):
        mid = (lo + hi) / 2
        Aa, _q = _part(rings, axis, mid, True)
        if Aa > Atot / 2:
            lo = mid
        else:
            hi = mid
    pna = (lo + hi) / 2
    Aa, Qa = _part(rings, axis, pna, True)
    Ab, Qb = _part(rings, axis, pna, False)
    return (Qa - Aa * pna) - (Qb - Ab * pna), pna


def section_properties(rings):
    """Properti lengkap terhadap sumbu titik berat (satuan mm)."""
    A, Qx, Qy, Ixx, Iyy, Ixy = integrals(rings)
    cx, cy = Qy / A, Qx / A
    Ix = Ixx - A * cy * cy
    Iy = Iyy - A * cx * cx
    Pxy = Ixy - A * cx * cy
    pts = [p for r in rings for p in r]
    xmin = min(p[0] for p in pts)
    xmax = max(p[0] for p in pts)
    ymin = min(p[1] for p in pts)
    ymax = max(p[1] for p in pts)
    Sx = Ix / max(ymax - cy, cy - ymin)
    Sy = Iy / max(xmax - cx, cx - xmin)
    Zx, _ = plastic_modulus(rings, 1)
    Zy, _ = plastic_modulus(rings, 0)
    avg = (Ix + Iy) / 2
    dif = math.sqrt(((Ix - Iy) / 2) ** 2 + Pxy ** 2)
    Iu, Iv = avg + dif, avg - dif
    alpha = 0.5 * math.degrees(math.atan2(-2 * Pxy, Ix - Iy)) if abs(Pxy) > 1e-6 * avg else 0.0
    return dict(A=A, cx=cx - xmin, cy=cy - ymin, Ix=Ix, Iy=Iy, Ixy=Pxy, Sx=Sx, Sy=Sy, Zx=Zx, Zy=Zy,
                Iu=Iu, Iv=Iv, alpha=alpha, xmin=xmin, ymin=ymin, width=xmax - xmin, height=ymax - ymin)
