# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis.

| Fichier | Formule | Triangles |
|---|---|---|
| `eclat-acoustique.svg` | Sax acoustique | 3 |
| `eclat-sax.svg` | Sax + amplification | 10 |
| `eclat-djsax.svg` | Sax + amplification + système son | 24 |

## Comment ils sont faits (décembre 2026)

Méthode de Simon : tracer un fond entièrement low-poly, n'en garder que
quelques triangles partis du centre, comme une explosion. Le script
`generer-eclats.py` le fait : `python3 generer-eclats.py 3 .` (3 = graine du
tirage, `.` = dossier de sortie).

- Un seul fond low-poly (triangulation de Delaunay, aucun angle sous 25°).
- Les triangles sont classés du centre vers le bord, avec un peu de hasard
  pour que le bord soit irrégulier.
- Éclat 1 = les 3 premiers, éclat 2 = les 10 premiers, éclat 3 = les 24
  premiers : chaque éclat contient le précédent, à l'identique.
- Chaque triangle est écarté du centre (28 % de sa distance) : c'est
  l'explosion, et les espaces blancs entre triangles en font partie.
- Teintes : les bleus de la charte, du clair (centre) au profond (bord).

Les trois partagent le même cadre (`0 0 461.85 232.25`) : affichés à la même
largeur, ils sont à la même échelle. Intégrés directement dans le HTML (voir
`blocks/devis/render.php`). Le CSS ne fixe que la largeur.

Pour changer le dessin : relancer le script avec une autre graine.
