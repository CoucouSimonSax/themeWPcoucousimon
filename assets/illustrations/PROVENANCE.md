# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis.

| Fichier | Formule | Facettes |
|---|---|---|
| `eclat-acoustique.svg` | Sax acoustique | 1 |
| `eclat-sax.svg` | Sax + amplification | 7 |
| `eclat-djsax.svg` | Sax + amplification + système son | 17 |

## Méthode (charte, décembre 2026)

Celle du fond : triangles adjacents sans trou, aucun angle sous 25°, teintes
du fond bleu (palette de `assets/motifs/triangles-mesh.js`). Un éclat est un
paquet de facettes voisines qui grandit depuis le centre ; chacun contient le
précédent à l'identique, à la même échelle.

Le script `generer-eclats.py` les produit : `python3 generer-eclats.py 1 .`
(1 = graine du tirage, `.` = dossier de sortie). Il refuse une graine dont une
facette passe sous 25°. Autre graine, autre silhouette.

Les trois partagent le cadre `0 0 461.85 232.25`. Intégrés dans le HTML (voir
`blocks/devis/render.php`) ; le CSS ne fixe que la largeur.

Note : le maillage du fond lui-même (`triangles-mesh.js`, copié du design
system) contient des facettes sous 25° (jusqu'à 5,5°). Les éclats ne le
réutilisent donc pas tel quel.
