# ADR-0006

## Contexte

Le portable doit rester complet. Son écran ne doit pas être démonté.

Le premier rendu d'assemblage plaçait provisoirement le châssis au bas
de la borne, sans cote d'installation validée.

Les commandes de jeu seront des contrôleurs externes reliés en USB.

## Décision

Le châssis est installé en hauteur afin que :

- la base et le clavier du portable passent sous le Control Panel ;
- l'écran ouvert reste entièrement visible dans la zone écran ;
- le portable puisse être retiré sans démontage.

Le Control Panel reste une surface structurelle vierge, sans joystick
ni bouton intégré.

Les ports USB du portable sont déportés vers un panneau de façade afin
de connecter les contrôleurs externes.

Le dégagement provisoire entre le dessus du portable et le dessous du
Control Panel est fixé à 8 mm.

La façade reçoit deux ports USB-A femelles.

## Conséquences

La position verticale et les fixations définitives du châssis doivent
être validées en conservant le dégagement de 8 mm.

La façade I/O USB devient un objectif explicite de la roadmap.

Les découpes mécaniques des ports restent à confirmer selon le modèle
exact de connecteur USB-A retenu.

## Validation

Le châssis est positionné à 180,44 mm et fixé par quatre inserts
latéraux.

Le Control Panel reste vierge et se compose de deux modules
imprimables.

Le dégagement calculé et contrôlé est de 8,0 mm.

Les STEP du châssis, des flancs, du Top Panel et du Control Panel sont
validés.

## Évolution V2.7

Le châssis est incliné à 12°, parallèlement au Control Panel.

Le dégagement de 8 mm est désormais mesuré normalement entre le dessus
du portable et la partie intérieure la plus profonde du panneau.

Deux butées avant amovibles retiennent le portable sur la pente.

L'écran ouvert reste entièrement contenu dans le profil des flancs.

## Façade I/O V1.0

La façade est divisée en deux modules et reçoit un insert central
amovible. Les deux connecteurs USB-A sont portés uniquement par cet
insert.

Le remplacement futur des dimensions provisoires par celles du modèle
réel ne modifiera ni la façade, ni les flancs, ni le châssis.
