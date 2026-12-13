"""Génère les trois éclats des formules.

Méthode du fond (charte) : triangles adjacents sans trou, aucun angle sous
25°, mêmes teintes que le fond bleu (palette de triangles-mesh.js). Un éclat
est un paquet de facettes voisines qui grandit depuis le centre ; chaque
éclat contient le précédent à l'identique (1, 7 puis 17 facettes).

Usage : python3 generer-eclats.py <graine> <dossier-de-sortie>
"""
import math, random, re, json, sys, pathlib

W, H = 461.85, 232.25
COUNTS = [1, 7, 17]
NAMES = ["acoustique", "sax", "djsax"]

def palette():
    js = (pathlib.Path(__file__).parent.parent / "motifs" / "triangles-mesh.js").read_text()
    return json.loads(re.search(r"window\.CS_TRI_MESH=(\{.*\});?\s*$", js, re.S).group(1))["blue"]["pal"]

def angle_min(a, b, c):
    def ang(p, q, r):
        v1 = (q[0]-p[0], q[1]-p[1]); v2 = (r[0]-p[0], r[1]-p[1])
        d = (v1[0]*v2[0] + v1[1]*v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
        return math.degrees(math.acos(max(-1, min(1, d))))
    return min(ang(a, b, c), ang(b, a, c), ang(c, a, b))

def maillage(rnd, pas=70.0, jitter=0.16):
    """Réseau de triangles quasi équilatéraux, sommets légèrement déplacés."""
    pts = {}
    rows, cols = 6, 9
    for j in range(-rows, rows + 1):
        for i in range(-cols, cols + 1):
            x = i * pas + (pas / 2 if j % 2 else 0)
            y = j * pas * math.sqrt(3) / 2
            if (i, j) != (0, 0):
                x += rnd.uniform(-1, 1) * pas * jitter
                y += rnd.uniform(-1, 1) * pas * jitter
            pts[(i, j)] = (x + W / 2, y + H / 2)
    tris = []
    for j in range(-rows, rows):
        for i in range(-cols, cols):
            if j % 2 == 0:
                a, b, c, d = (i, j), (i+1, j), (i, j+1), (i-1, j+1)
                e = (i+1, j)
                tris += [((i, j), (i+1, j), (i, j+1)), ((i, j), (i, j+1), (i-1, j+1))]
            else:
                tris += [((i, j), (i+1, j), (i+1, j+1)), ((i, j), (i+1, j+1), (i, j+1))]
    return pts, [t for t in tris if all(k in pts for k in t)]

def paquet(pts, tris, rnd, n):
    cx, cy = W / 2, H / 2
    def centre(t):
        return (sum(pts[k][0] for k in t) / 3, sum(pts[k][1] for k in t) / 3)
    depart = min(range(len(tris)), key=lambda i: math.hypot(centre(tris[i])[0]-cx, centre(tris[i])[1]-cy))
    pris = [depart]
    while len(pris) < n:
        sommets = {k for i in pris for k in tris[i]}
        front = [i for i in range(len(tris)) if i not in pris and len(sommets & set(tris[i])) >= 2]
        # le plus proche du centre l'emporte, avec assez de hasard pour une silhouette irrégulière
        front.sort(key=lambda i: math.hypot((centre(tris[i])[0]-cx), (centre(tris[i])[1]-cy)*1.7) * rnd.uniform(0.7, 1.3))
        pris.append(front[0])
    return pris

def generer(graine, sortie):
    rnd = random.Random(graine)
    pal = palette()
    pts, tris = maillage(rnd)
    pris = paquet(pts, tris, rnd, COUNTS[-1])
    for i in pris:
        if angle_min(*[pts[k] for k in tris[i]]) < 25:
            return False
    teintes = []
    for i in pris:  # teinte au hasard, différente de celles déjà voisines
        voisines = {teintes[p] for p in range(len(teintes)) if len(set(tris[pris[p]]) & set(tris[i])) >= 2}
        choix = [t for t in range(len(pal)) if t not in voisines]
        teintes.append(rnd.choice(choix))
    xs = [pts[k][0] for i in pris for k in tris[i]]; ys = [pts[k][1] for i in pris for k in tris[i]]
    k = min(W * 0.9 / (max(xs) - min(xs)), H * 0.95 / (max(ys) - min(ys)), 1.6)
    ox = W / 2 - (min(xs) + max(xs)) / 2 * k; oy = H / 2 - (min(ys) + max(ys)) / 2 * k
    for nom, n in zip(NAMES, COUNTS):
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" focusable="false" aria-hidden="true">']
        for idx in range(n):
            s = " ".join(f"{pts[v][0]*k+ox:.2f} {pts[v][1]*k+oy:.2f}" for v in tris[pris[idx]])
            c = pal[teintes[idx]]
            out.append(f'<polygon points="{s}" fill="{c}" stroke="{c}" stroke-width="0.6" stroke-linejoin="round"/>')
        out.append("</svg>")
        (pathlib.Path(sortie) / f"eclat-{nom}.svg").write_text("".join(out))
    return True

if __name__ == "__main__":
    if not generer(int(sys.argv[1]), sys.argv[2]):
        sys.exit("graine refusée : un angle est sous 25°")
    print("ok")
