# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis.
Elles viennent du design system Coucou Simon, où elles font foi : toute
retouche se fait là-bas, puis se recopie ici.

| Fichier ici | Fichier d'origine | Formule |
|---|---|---|
| `eclat-acoustique.svg` | `260912_triangles_01.svg` | Sax acoustique |
| `eclat-sax.svg` | `260912_triangles_02.svg` | Sax + amplification |
| `eclat-djsax.svg` | `260912_triangles_03.svg` | Sax + amplification + système son |

## Ils sont emboîtés

Ce ne sont pas trois dessins distincts : chacun est **contenu tel quel dans
le suivant**, au même facteur d'échelle. Vérifié facette par facette :

- l'éclat 1 se retrouve dans l'éclat 2, décalé de (69,33 / 88,39)
- les 7 facettes de l'éclat 2 se retrouvent dans l'éclat 3, décalées de (139,18 / 0)
- donc l'éclat 1 est dans l'éclat 3 à (208,51 / 88,39)

C'est ce qui donne la progression : une facette, puis sept, puis dix-sept.

## Ce qui a été modifié

Le dessin, les couleurs et les coordonnées relatives sont **inchangés**.
Deux transformations, toutes deux mécaniques.

**Les couleurs sont passées en attributs.** Les fichiers d'origine les
définissaient dans un bloc `<style>` via des classes `cls-1`, `cls-2`… Ces
noms sont génériques : les trois éclats cohabitant dans la même page, leurs
règles se seraient écrasées entre elles, et auraient débordé sur le reste du
site. Chaque facette porte donc son `fill`, et le bloc `<style>` a disparu.

**Les trois partagent un cadre commun.** Le `viewBox` des trois fichiers est
maintenant celui de l'éclat 3 (`0 0 461.85 232.25`), et les deux plus petits
sont posés à leur place par un `translate`. Affichés à la même largeur, ils
montrent donc l'emboîtement : l'éclat 3 remplit la vignette, les autres
occupent exactement la portion qui leur revient à l'intérieur.

Sont également retirés les attributs `id` et `data-name` laissés par l'outil
de dessin.

## Comment ils sont affichés

Intégrés directement dans le HTML de la page (voir
`blocks/devis/render.php`), pas chargés en images : aucune requête
supplémentaire.

Le CSS ne fixe **que la largeur** de la vignette. La hauteur découle des
proportions du cadre commun (1,989). Lui imposer une hauteur casserait
l'emboîtement : les trois éclats ne seraient plus à la même échelle.

## Pour en ajouter ou en remplacer un

Repartir des fichiers d'origine du design system, refaire les deux
transformations ci-dessus, puis nommer le fichier dans le champ `eclat` de la
formule concernée, dans `inc/devis.php`. Si un nouvel éclat étend le plus
grand, c'est **son** cadre qui devient le cadre commun des quatre.
