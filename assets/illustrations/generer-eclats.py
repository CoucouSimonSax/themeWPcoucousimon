"""Génère les trois éclats des formules : une explosion en trois étapes.

Méthode (celle de Simon, charte déc. 2026) :
1. un fond low-poly de plusieurs centaines de triangles, de tailles et de
   formes variées (petits au centre, grands au bord) ;
2. quelques triangles adjacents au centre forment l'éclat central ;
3. de petits triangles isolés, de plus en plus loin, font l'explosion ;
4. de l'éclat 1 à l'éclat 3, le noyau grossit par triangles adjacents et des
   triangles isolés s'ajoutent. Chaque éclat contient le précédent.

Règles de la charte : aucun angle sous 25°, teintes du fond bleu (palette de
triangles-mesh.js), aucun trou dans le noyau.

Usage : python3 generer-eclats.py <graine> <dossier-de-sortie>
"""
import json, math, pathlib, random, re, sys

W, H = 461.85, 232.25
CX, CY = W / 2, H / 2   # origine de l'explosion : le centre du cadre

def interdit(p):  # le bas, au centre, reste libre pour le nom et le texte
    return p[1] > H * 0.62 and abs(p[0] - CX) < W * 0.24
NOYAU = [3, 8, 15]      # triangles adjacents au centre, par éclat
ISOLES = [0, 8, 24]     # triangles isolés, par éclat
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

def aire(a, b, c):
    return abs((b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1])) / 2

def rayon(p):  # distance normalisée à l'origine : 1 = bord de l'ellipse du cadre
    return math.hypot((p[0]-CX) / (W/2), (p[1]-CY) / (H/2))

def points(rnd):
    pts, essais = [(CX, CY)], 0
    while essais < 6000:
        essais += 1
        p = (rnd.uniform(-30, W+30), rnd.uniform(-30, H+30))
        mini = (44 - 26 * min(1.0, rayon(p))) * rnd.uniform(0.75, 1.3)   # gros au centre, petits au bord : profondeur
        if all(math.hypot(p[0]-q[0], p[1]-q[1]) >= mini for q in pts):
            pts.append(p)
    return pts

def circ(a, b, c):
    d = 2*(a[0]*(b[1]-c[1]) + b[0]*(c[1]-a[1]) + c[0]*(a[1]-b[1]))
    if abs(d) < 1e-9: return None
    ux = ((a[0]**2+a[1]**2)*(b[1]-c[1]) + (b[0]**2+b[1]**2)*(c[1]-a[1]) + (c[0]**2+c[1]**2)*(a[1]-b[1])) / d
    uy = ((a[0]**2+a[1]**2)*(c[0]-b[0]) + (b[0]**2+b[1]**2)*(a[0]-c[0]) + (c[0]**2+c[1]**2)*(b[0]-a[0])) / d
    return ux, uy, (a[0]-ux)**2 + (a[1]-uy)**2

def delaunay(P):
    n, M = len(P), 1e5
    pts = P + [(-M, -M), (M, -M), (0, M)]
    T = [(n, n+1, n+2)]
    for i in range(n):
        p = pts[i]; bad = []
        for t in T:
            c = circ(*[pts[k] for k in t])
            if c and (p[0]-c[0])**2 + (p[1]-c[1])**2 < c[2]: bad.append(t)
        aretes = {}
        for t in bad:
            for e in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                k = tuple(sorted(e)); aretes[k] = aretes.get(k, 0) + 1
        T = [t for t in T if t not in bad] + [(e[0], e[1], i) for e, c in aretes.items() if c == 1]
    return [t for t in T if max(t) < n]

def generer(graine, sortie):
    rnd = random.Random(graine)
    pal = palette()
    P = points(rnd)
    T = delaunay(P)
    xy = lambda t: [P[k] for k in t]
    bon = [t for t in T if angle_min(*xy(t)) >= 25]
    cen = lambda t: (sum(P[k][0] for k in t)/3, sum(P[k][1] for k in t)/3)
    dans = lambda t: all(-0 <= cen(t)[0] <= W and 0 <= cen(t)[1] <= H for _ in [0])
    bon = [t for t in bon if dans(t)]

    # noyau : un diamant taillé, qui grossit par anneaux de facettes adjacentes
    echelle = 36.0
    base = [(0, -0.92), (1.22, -0.06), (0, 1.15), (-1.22, -0.06)]      # table du diamant
    facettes = {0: []}
    haut = [(CX + x * echelle, CY + y * echelle) for x, y in base]
    centre = (CX, CY - 0.06 * echelle)
    def pointe(a, b, dedans, hauteur, decalage):
        """Sommet d'un triangle posé sur l'arête a-b, côté opposé à `dedans`."""
        mx, my = a[0] + (b[0]-a[0]) * (0.5 + decalage), a[1] + (b[1]-a[1]) * (0.5 + decalage)
        ex, ey = b[0]-a[0], b[1]-a[1]
        L = math.hypot(ex, ey); nx, ny = ey / L, -ex / L
        if (mx - dedans[0]) * nx + (my - dedans[1]) * ny < 0: nx, ny = -nx, -ny
        return (mx + nx * hauteur * L, my + ny * hauteur * L)
    ok = False
    for essai in range(2000):
        etape1 = [(haut[i], haut[(i + 1) % 4], centre) for i in range(4)]
        etape2, etape3 = [], []
        for i in range(4):  # facettes de la couronne, posées sur chaque côté de la table
            a_, b_ = haut[i], haut[(i + 1) % 4]
            m = pointe(a_, b_, centre, rnd.uniform(0.38, 0.55), rnd.uniform(-0.1, 0.1))
            etape2.append((a_, b_, m))
            # projections : une facette de plus sur chaque flanc de la couronne
            for p_, q_ in ((a_, m), (m, b_)):
                v = pointe(p_, q_, b_ if p_ == a_ else a_, rnd.uniform(0.36, 0.5), rnd.uniform(-0.12, 0.12))
                etape3.append((p_, q_, v))
        if all(angle_min(*t) >= 25 for t in etape1 + etape2 + etape3):
            ok = True; break
    if not ok: print("diamant impossible"); return False
    noyau = [etape1, etape2, etape3]
    rayon_noyau = max(rayon(p) for t in etape3 for p in t)

    # isolés : densité décroissante avec la distance, plus petits au loin
    interdits = set()
    isoles, angle = [], rnd.uniform(0, math.tau)
    n_is = ISOLES[-1]
    pris_pts = []
    for i in range(n_is):
        angle += 2.4 + rnd.uniform(-0.5, 0.5)
        cible_r = rayon_noyau + 0.12 + (0.95 - rayon_noyau - 0.12) * rnd.random() ** 1.8
        cible = (CX + math.cos(angle) * cible_r * W/2, CY + math.sin(angle) * cible_r * H/2)
        libres = [t for t in bon if not (set(t) & interdits) and not interdit(cen(t))
                  and all(rayon(P[k]) > rayon_noyau + 0.04 for k in t)]
        if not libres: return False
        def eclat_radial(t):
            a, b, c = xy(t)
            ar = max(((a, b), (b, c), (c, a)), key=lambda e: math.hypot(e[0][0]-e[1][0], e[0][1]-e[1][1]))
            ex, ey = ar[1][0]-ar[0][0], ar[1][1]-ar[0][1]
            gx, gy = cen(t)[0]-CX, cen(t)[1]-CY
            return abs(ex*gx + ey*gy) / ((math.hypot(ex, ey) * math.hypot(gx, gy)) or 1)
        libres.sort(key=lambda t: math.hypot(cen(t)[0]-cible[0], cen(t)[1]-cible[1]) + 40 * (1 - eclat_radial(t)))
        choix = libres[0]
        isoles.append(choix); interdits |= set(choix)

    nuances = len(pal)
    def voisines(t, deja):
        return {c for u, c in deja.items() if len(set(u) & set(t)) >= 2}
    couleurs, indices = {}, {}
    for etape in noyau:
        for t in etape:
            # le diamant joue la lumière : clair en haut, profond en bas ; jamais deux voisines de même teinte
            y = (sum(p[1] for p in t) / 3 - CY) / (H / 2)
            vise = max(0, min(nuances - 1, (y + 0.6) / 1.2 * (nuances - 1) + rnd.uniform(-1.5, 1.5)))
            interdites = voisines(t, indices)
            i = min((j for j in range(nuances) if j not in interdites), key=lambda j: abs(j - vise))
            indices[t] = i; couleurs[t] = pal[i]
    for t in isoles:
        couleurs[tuple(xy(t))] = pal[rnd.randrange(nuances)]
    for k, (nom, ni) in enumerate(zip(NAMES, ISOLES)):
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" focusable="false" aria-hidden="true">']
        formes = [t for etape in noyau[:k + 1] for t in etape] + [tuple(xy(t)) for t in isoles[:ni]]
        for t in formes:
            s_ = " ".join(f"{x:.2f} {y:.2f}" for x, y in t); c = couleurs[t]
            out.append(f'<polygon points="{s_}" fill="{c}" stroke="{c}" stroke-width="0.6" stroke-linejoin="round"/>')
        out.append("</svg>")
        (pathlib.Path(sortie) / f"eclat-{nom}.svg").write_text("".join(out))
    print(len(T), "triangles de fond")
    return True

if __name__ == "__main__":
    if not generer(int(sys.argv[1]), sys.argv[2]):
        sys.exit("graine refusée")
