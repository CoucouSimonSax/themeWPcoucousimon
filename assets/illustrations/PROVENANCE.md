# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis :
une explosion en trois étapes.

## Méthode (celle de Simon, charte décembre 2026)

1. Un fond low-poly de plusieurs centaines de triangles variés.
2. Au centre, une gemme irrégulière (façon cristal) de 14 facettes voisines.
3. Éclat 1 : son cœur, un petit diamant de 4 facettes, et 4 éclats épars.
4. Éclat 2 : 6 facettes de plus (10) et 24 triangles isolés.
5. Éclat 3 : la gemme complète (14 facettes) et 62 isolés.
   Chaque éclat contient le précédent à l'identique.
6. Les isolés forment un nuage tiré du fond : très serrés contre la gemme (première ceinture), puis de plus en
   plus rares au loin, aucun au centre bas du cadre (place du nom).

Règles de la charte : aucun angle sous 25°, teintes du fond bleu (palette de
`assets/motifs/triangles-mesh.js`), clair en haut, profond en bas.

| Fichier | Formule | Facettes de la gemme | Isolés |
|---|---|---|---|
| `eclat-acoustique.svg` | Sax acoustique | 4 | 4 |
| `eclat-sax.svg` | Sax + amplification | 10 | 24 |
| `eclat-djsax.svg` | Sax + amplification + système son | 14 | 62 |

Le script `generer-eclats.py` les produit : `python3 generer-eclats.py 1 .`
(1 = graine, `.` = dossier de sortie). Il refuse une graine qui ne tient pas
ces règles. Les trois partagent le cadre `0 0 461.85 232.25` et sont intégrés
dans le HTML (`blocks/devis/render.php`) ; le CSS ne fixe que la largeur.

Gradient : les isolés sont répartis en 5 ceintures de plus en plus lointaines
(26, 16, 10, 6, 4 triangles pour l'éclat 3), faites de triangles de plus en
plus petits (aire visée 420, 230, 120, 60, 30 px²). Les éclats 1 et 2 en
reprennent la même proportion. Réglages dans `generer-eclats.py` :
`EFFECTIFS` (densité) et `AIRES` (taille).
