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
    return p[1] > H * 0.62 and abs(p[0] - CX) < W * 0.15
NOYAU = [3, 8, 15]      # triangles adjacents au centre, par éclat
ISOLES = [4, 24, 62]     # triangles isolés, par éclat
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
    while essais < 30000:
        essais += 1
        p = (rnd.uniform(-30, W+30), rnd.uniform(-30, H+30))
        mini = 32 * (0.27 ** min(1.0, rayon(p))) * rnd.uniform(0.85, 1.2)   # gros près de la gemme, petits au loin   # gros au centre, petits au bord : profondeur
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

    # noyau : une gemme irrégulière (façon cristal) de 14 facettes voisines.
    # L'éclat 1 en garde 4 au centre (un petit diamant), l'éclat 2 en ajoute 4,
    # l'éclat 3 complète la gemme.
    echelle = 54.0
    def pt(x, y): return (CX + x * echelle, CY + y * echelle)
    ok = False
    for essai in range(20000):
        j = lambda: rnd.uniform(-0.1, 0.1)
        I1, I3, I4, I2 = pt(0.05 + j(), -0.55 + j()), pt(0.5 + j(), 0.0 + j()), pt(-0.02 + j(), 0.72 + j()), pt(-0.48 + j(), 0.12 + j())
        C = pt(0.0 + j(), 0.08 + j())
        P0, P1, P2, P3, P4, P5 = (pt(-0.2 + j(), -1.5 + j()), pt(1.0 + j(), -0.6 + j()), pt(0.85 + j(), 0.65 + j()),
                                  pt(0.1 + j(), 1.5 + j()), pt(-1.0 + j(), 0.4 + j()), pt(-0.85 + j(), -0.7 + j()))
        etape1 = [(I1, I3, C), (I3, I4, C), (I4, I2, C), (I2, I1, C)]
        etape2 = [(I1, I3, P1), (I3, I4, P2), (I4, I2, P4), (I2, I1, P5), (P5, I2, P4), (P1, I3, P2)]
        etape3 = [(P5, I1, P0), (I1, P1, P0), (P4, I4, P3), (I4, P2, P3)]
        facettes = etape1 + etape2 + etape3
        if all(angle_min(*t) >= 25 for t in facettes):
            ok = True; break
    if not ok: print("gemme impossible"); return False
    noyau = [etape1, etape2, etape3]
    coque = [P0, P1, P2, P3, P4, P5]   # contour de la gemme

    def dedans(p):
        n = len(coque); res = False
        for i in range(n):
            (x1, y1), (x2, y2) = coque[i], coque[(i + 1) % n]
            if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1:
                res = not res
        return res

    # isolés : un nuage en ceintures. Chaque ceinture est plus éloignée, moins
    # peuplée et faite de triangles plus petits que la précédente.
    interdits = set()
    BANDES = [(0.0, 0.08), (0.08, 0.2), (0.2, 0.38), (0.38, 0.62), (0.62, 1.0)]
    EFFECTIFS = [26, 16, 10, 6, 4]          # triangles par ceinture (éclat 3)
    AIRES = [420.0, 230.0, 120.0, 60.0, 30.0]   # aire visée, en px², par ceinture
    ordre = []                               # (rang relatif dans la ceinture, ceinture)
    for k, n in enumerate(EFFECTIFS):
        ordre += [((i + rnd.random()) / n, k) for i in range(n)]
    ordre.sort()
    # l'éclat 1 reçoit 4 éclats épars : ceintures 1, 2, 2, 3
    for forcee in (1, 2, 2, 3):
        i = next(j for j, (_, k) in enumerate(ordre) if k == forcee and j >= 0)
        ordre.insert(0, ordre.pop(i))
    ordre = ordre[:ISOLES[-1]]
    isoles = []
    ang = rnd.uniform(0, math.tau)
    for rang, k in ordre:
        ang += 2.4 + rnd.uniform(-0.5, 0.5)
        for _ in range(60):
            dx, dy = math.cos(ang), math.sin(ang)
            t = 0.0
            while dedans((CX + dx * t, CY + dy * t)) and t < 400: t += 1.0
            marge = 400.0
            for lim, d_, o_ in ((0, dx, CX), (W, dx, CX), (0, dy, CY), (H, dy, CY)):
                if abs(d_) > 1e-6:
                    r_ = (lim - o_) / d_
                    if r_ > t: marge = min(marge, r_ - t)
            f = rnd.uniform(*BANDES[k])
            cible = (CX + dx * (t + marge * 0.95 * f), CY + dy * (t + marge * 0.95 * f))
            if not interdit(cible): break
            ang = rnd.uniform(0, math.tau)
        libres = [u for u in bon if u not in isoles and not any(len(set(u) & set(v)) >= 2 for v in isoles)
                  and not interdit(cen(u)) and not any(dedans(P[q]) for q in u)]
        if not libres:
            print("plus de triangles libres à", len(isoles)); return False
        libres.sort(key=lambda u: math.hypot(cen(u)[0]-cible[0], cen(u)[1]-cible[1])
                    + 2.5 * abs(math.sqrt(aire(*xy(u))) - math.sqrt(AIRES[k])) + 15 * len(set(u) & interdits))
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
