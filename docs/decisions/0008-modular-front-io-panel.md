# ADR-0008

## Contexte

La borne doit présenter deux ports USB-A femelles en façade, mais le
modèle exact des rallonges de panneau n'est pas encore sélectionné.

Une découpe directement intégrée à une grande façade imposerait de
réimprimer toute la pièce si l'enveloppe du connecteur changeait.

## Décision

Créer une façade structurelle V1.0 en deux modules imprimables.

Les modules sont fixés aux flancs et réunis par un insert central
amovible de 120 × 26 mm.

L'insert porte les deux ouvertures USB-A. Un insert plein est également
fourni pour fermer la baie.

Les ouvertures actuelles de 18 × 10 mm, espacées de 50 mm, sont des
enveloppes provisoires et restent entièrement paramétriques.

## Conséquences

Le choix futur des rallonges USB-A ne peut modifier que l'insert.

Les interfaces de la façade, des flancs et du châssis restent figées.

Les deux modules et les deux variantes d'insert sont imprimables sans
support sur une Bambu Lab A1.

Les STEP structurels V1.0 sont validés. L'insert USB ne doit être
imprimé définitivement qu'après mesure du connecteur retenu.

## Modèle de rallonge retenu

Le modèle sélectionné est le lot Chenyang de deux rallonges USB 2.0
Type-A mâle/femelle de 40 cm, avec fiches mâles coudées à gauche et à
droite.

Référence Amazon canonique : `B081B2KYZN`.

Le lien initial fourni sous l’ASIN `B01N6RVCLU` redirige vers cette
référence.

Les prises femelles sont des boîtiers moulés sans oreilles ni vis de
fixation. L’insert final utilisera donc un berceau arrière imprimé pour
les immobiliser.

Les cotes suivantes doivent être relevées sur le produit reçu avant la
modification :

- largeur et hauteur maximales du boîtier femelle ;
- longueur du corps jusqu’à la sortie de câble ;
- dimensions et profondeur de l’épaulement avant ;
- diamètre du câble et dimensions du serre-câble ;
- jeu nécessaire pour insérer et retirer une fiche USB-A.

Les ouvertures de 18 × 10 mm restent provisoires jusque-là. La baie,
la façade, ses fixations et les flancs restent figés.
