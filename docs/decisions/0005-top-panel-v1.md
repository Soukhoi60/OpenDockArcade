# ADR-0005

## Contexte

Le panneau supérieur était prévu dans la roadmap mais ne possédait
aucune implémentation ni interface mécanique de référence.

## Décision

Créer un panneau supérieur V1.0 installé entre les deux flancs.

Dimensions :

- largeur de 475 mm, égale à l'espace intérieur entre les flancs ;
- profondeur de 140 mm, égale à la zone supérieure du profil ;
- peau extérieure de 2,4 mm ;
- structure nervurée de 6 mm.

Le panneau est divisé en deux modules de 237,3 × 140 mm.

Deux plaques horizontales existantes assemblent les modules au centre.

Quatre vis M3 traversent les flancs et se vissent dans des inserts
latéraux intégrés au panneau.

## Conséquences

Les deux modules sont imprimables sans support sur une Bambu Lab A1.

La face extérieure est continue et les interfaces sont entièrement
paramétriques.

Les STEP V1.0 deviennent la première référence validée du panneau
supérieur.

## Correction V1.1

La largeur V1.0 de 439 mm plaçait les flancs dans l'enveloppe du
châssis et provoquait une superposition de matière.

La largeur est corrigée à 475 mm. Les flancs se placent désormais à
l'extérieur du châssis et les chants du panneau rejoignent leurs faces
intérieures.
