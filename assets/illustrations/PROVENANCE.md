# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis :
une explosion en trois étapes.

## Méthode (celle de Simon, charte décembre 2026)

1. Un fond low-poly de plusieurs centaines de triangles variés, petits en
   périphérie.
2. Éclat 1 : un diamant taillé (4 facettes) au centre du cadre, seul.
3. Éclat 2 : la couronne se forme (4 facettes posées sur les côtés du diamant)
   et des projections de petits triangles apparaissent.
4. Éclat 3 : la couronne s'étoffe (8 facettes de plus) et les projections se
   multiplient. Chaque éclat contient le précédent à l'identique.
5. Les isolés sont tirés du fond : densité décroissante avec la distance au
   centre, aucun au centre bas du cadre (place du nom).

Règles de la charte : aucun angle sous 25°, teintes du fond bleu (palette de
`assets/motifs/triangles-mesh.js`), clair en haut du diamant, profond en bas.

| Fichier | Formule | Facettes du diamant | Isolés |
|---|---|---|---|
| `eclat-acoustique.svg` | Sax acoustique | 4 | 0 |
| `eclat-sax.svg` | Sax + amplification | 8 | 8 |
| `eclat-djsax.svg` | Sax + amplification + système son | 16 | 24 |

Le script `generer-eclats.py` les produit : `python3 generer-eclats.py 1 .`
(1 = graine, `.` = dossier de sortie). Il refuse une graine qui ne tient pas
ces règles. Les trois partagent le cadre `0 0 461.85 232.25` et sont intégrés
dans le HTML (`blocks/devis/render.php`) ; le CSS ne fixe que la largeur.
