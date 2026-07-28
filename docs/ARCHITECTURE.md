# Architecture

Le projet est organisé autour de pièces indépendantes.

Chaque pièce possède sa propre classe Python.

Toutes les dimensions proviennent de config/.

Chaque pièce peut être exportée indépendamment.

Le châssis est découpé en quatre modules imprimables.

Les interfaces entre modules doivent rester compatibles.

Le panneau supérieur est découpé en deux modules imprimables.

Il réutilise deux plaques horizontales du châssis pour sa jonction
centrale et quatre fixations M3 latérales vers les flancs.

Le Control Panel est une surface vierge découpée en deux modules.

Le châssis, le Control Panel et les flancs partagent leurs calculs
d'installation dans core/placement.py.

Le châssis reste modélisé et imprimé à plat. Sa rotation de 12°,
sa translation et les positions de perçage des flancs sont calculées
uniquement au niveau de l'assemblage.

La façade I/O est divisée en deux modules de 237,3 mm.

Un insert central amovible réunit les deux modules et porte les deux
connecteurs USB-A. Les dimensions des connecteurs sont isolées dans
cet insert paramétrique.

Le bezel est divisé en deux modules de 237,3 × 254 mm.

Deux plaques encastrées réunissent les modules. Quatre vis M3
permettent de retirer le bezel indépendamment depuis les flancs.

Les protections souples des supports d'écran sont des pièces
paramétriques indépendantes, imprimées en TPU 95A et emboîtées
sans modifier les supports PETG.

Les assemblages utilisent trois familles de vis :

- M3×6 pour les plaques de jonction et l'insert USB-A
- M3×8 pour les accessoires fixés au châssis
- M3×20 pour les flancs et les fixations latérales
