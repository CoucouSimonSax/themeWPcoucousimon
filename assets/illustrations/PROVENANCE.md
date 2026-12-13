# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis :
une explosion en trois étapes.

| Fichier | Formule | Noyau (adjacents) | Isolés |
|---|---|---|---|
| `eclat-acoustique.svg` | Sax acoustique | 3 | 0 |
| `eclat-sax.svg` | Sax + amplification | 8 | 10 |
| `eclat-djsax.svg` | Sax + amplification + système son | 15 | 20 |

## Méthode (celle de Simon, charte décembre 2026)

1. Un fond low-poly de plusieurs centaines de triangles variés, petits au
   centre, plus grands au bord.
2. Quelques triangles adjacents au centre forment l'éclat central.
3. Des triangles isolés, de plus en plus loin, font l'explosion.
4. D'un éclat au suivant, le noyau grossit par triangles adjacents et des
   isolés s'ajoutent. Chaque éclat contient le précédent à l'identique.

Règles de la charte : aucun angle sous 25°, teintes du fond bleu (palette de
`assets/motifs/triangles-mesh.js`), aucun trou dans le noyau.

Le script `generer-eclats.py` les produit : `python3 generer-eclats.py 1 .`
(1 = graine du tirage, `.` = dossier de sortie). Il refuse une graine qui ne
tient pas ces règles ; autre graine, autre explosion.

Les trois partagent le cadre `0 0 461.85 232.25`. Intégrés dans le HTML (voir
`blocks/devis/render.php`) ; le CSS ne fixe que la largeur. Les isolés
proches du bord peuvent être coupés par la vignette : voulu.
