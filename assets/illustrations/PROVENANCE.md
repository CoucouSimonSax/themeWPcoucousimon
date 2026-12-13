# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis :
une explosion en trois étapes.

## Méthode (celle de Simon, charte décembre 2026)

1. Un fond low-poly de plusieurs centaines de triangles variés.
2. Au centre, une gemme irrégulière (façon cristal) de 14 facettes voisines.
3. Éclat 1 : son cœur, un petit diamant de 4 facettes, et 4 éclats épars.
4. Éclat 2 : 6 facettes de plus (10) et 22 triangles isolés.
5. Éclat 3 : la gemme complète (14 facettes) et 64 isolés.
   Chaque éclat contient le précédent à l'identique.
6. Les isolés forment un nuage tiré du fond : très serrés contre la gemme (première ceinture), puis de plus en
   plus rares au loin, aucun au centre bas du cadre (place du nom).

Règles de la charte : aucun angle sous 25°, teintes du fond bleu (palette de
`assets/motifs/triangles-mesh.js`), clair en haut, profond en bas.

| Fichier | Formule | Facettes de la gemme | Isolés |
|---|---|---|---|
| `eclat-acoustique.svg` | Sax acoustique | 4 | 4 |
| `eclat-sax.svg` | Sax + amplification | 10 | 22 |
| `eclat-djsax.svg` | Sax + amplification + système son | 14 | 64 |

Le script `generer-eclats.py` les produit : `python3 generer-eclats.py 1 .`
(1 = graine, `.` = dossier de sortie). Il refuse une graine qui ne tient pas
ces règles. Les trois partagent le cadre `0 0 461.85 232.25` et sont intégrés
dans le HTML (`blocks/devis/render.php`) ; le CSS ne fixe que la largeur.

Gradient : la taille des triangles du fond décroît du centre vers les bords, et
la distance des isolés à la gemme suit une loi en u^3,6 (beaucoup de proches,
très peu de lointains). Les deux se règlent dans `generer-eclats.py`
(`mini = ...` pour la taille, `** 3.6` pour la densité).
