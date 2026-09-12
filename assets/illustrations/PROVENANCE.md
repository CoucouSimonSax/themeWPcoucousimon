# Éclats

Les trois illustrations qui distinguent les formules sur la page de devis.
Elles viennent du design system Coucou Simon, où elles font foi : toute
retouche se fait là-bas, puis se recopie ici.

| Fichier ici | Fichier d'origine | Formule |
|---|---|---|
| `eclat-acoustique.svg` | `260912_triangles_01.svg` | Sax acoustique |
| `eclat-sax.svg` | `260912_triangles_02.svg` | Sax + amplification |
| `eclat-djsax.svg` | `260912_triangles_03.svg` | Sax + amplification + système son |

Du plus simple au plus facetté : une facette, puis sept, puis dix-sept —
la même progression que le matériel embarqué.

## Ce qui a été modifié

Le dessin, les couleurs et les coordonnées sont **inchangés**. Une seule
transformation, mécanique : les fichiers d'origine définissaient leurs
couleurs dans un bloc `<style>` via des classes `cls-1`, `cls-2`…

Ces noms sont génériques. Les trois éclats étant intégrés dans la même page,
leurs règles se seraient écrasées entre elles — et auraient débordé sur le
reste du site. La couleur est donc portée par un attribut `fill` sur chaque
facette, et le bloc `<style>` a disparu.

Sont également retirés : les attributs `id` et `data-name` laissés par
l'outil de dessin. Le `viewBox` est conservé tel quel — c'est lui qui fixe
les proportions, différentes d'un éclat à l'autre.

## Comment ils sont affichés

Intégrés directement dans le HTML de la page (voir
`blocks/devis/render.php`), pas chargés en images : aucune requête
supplémentaire. Chacun s'inscrit en entier dans une boîte de taille fixe,
centré, sans être rogné.

## Pour en ajouter ou en remplacer un

Déposer le SVG ici, refaire la même conversion, puis nommer le fichier dans
le champ `eclat` de la formule concernée, dans `inc/devis.php`.
