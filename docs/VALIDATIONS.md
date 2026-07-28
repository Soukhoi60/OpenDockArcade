# Validation STEP

Chaque évolution importante doit être validée.

Les exports doivent produire :

Front Left

Front Right

Rear Left

Rear Right

Critères :

- exactement un solide fermé par module

- aucun solide parasite

Une évolution n'est jamais considérée terminée avant cette validation.

---

## Châssis V2.5

Date :

27 juillet 2026

Résultats :

- chassis_front_left.step : 1 solide valide

- chassis_front_right.step : 1 solide valide

- chassis_rear_left.step : 1 solide valide

- chassis_rear_right.step : 1 solide valide

- chassis_full.step : 1 solide valide

Enveloppe de chaque module :

237,3 × 169,8 × 17,8 mm.

Interfaces mécaniques identiques à la V2.4.

Validation STEP OK.

---

## Documentation V1.0

Date :

27 juillet 2026

Résultats :

- 22 vis M3×6 affectées aux jonctions et à l'insert USB-A

- 12 vis M3×8 affectées aux accessoires du châssis

- 46 vis M3×20 affectées aux flancs et fixations latérales

- total contrôlé : 80 vis M3

- 80 inserts thermiques M3 Ø4,6 × 5 mm

- chaque opération du guide mentionne la longueur correspondante

- BOM.csv, hardware.csv, print_list.csv et assembly.md régénérés

Validation documentaire OK.

---

## Accessoires V1.0

Date :

27 juillet 2026

Résultats :

- screen_support_pad_x2.step : 1 solide valide

- enveloppe : 32,4 × 14,4 × 3,5 mm

- poche d'emboîtement : 30,4 × 12,4 × 2,0 mm

- jeu total sur le support : 0,4 mm par direction

- impression TPU 95A sans support, ouverture vers le haut

- aucune modification du support d'écran V1.1

- 48 STEP du projet réimportés, exactement un solide valide par STEP

- visserie totale inchangée : 80 vis M3 et 80 inserts M3

Validation STEP et enveloppe A1 OK.

---

## Assemblage incliné V2.7

Date :

27 juillet 2026

Références :

- châssis V2.7

- flancs V1.3

- supports d'écran V1.1

- butées avant V1.0

Résultats :

- angle du châssis : 12°

- fixations latérales : 69,72 × 174,50 mm et 265,35 × 216,08 mm

- dégagement normal portable / renforts du Control Panel : 8,0 mm

- aucune collision châssis / Control Panel

- aucune collision portable / Control Panel

- écran complet contenu dans le profil des flancs

- inclinaison finale de l'écran : 22° vers l'arrière

- marge latérale de l'écran : 30 mm par côté

- 38 STEP réimportés, exactement un solide valide par STEP

- 22 modules imprimables contrôlés, aucun dépassement du plateau A1

Validation STEP et assemblage OK.

---

## Façade I/O V1.0

Date :

27 juillet 2026

Résultats :

- front_io_panel_full.step : 1 solide valide

- front_io_panel_left.step : 1 solide valide

- front_io_panel_right.step : 1 solide valide

- front_io_insert_usb_x1.step : 1 solide valide

- front_io_insert_blank_x1.step : 1 solide valide

- modules de façade : 237,3 × 30 × 12 mm

- insert central : 120 × 26 × 4 mm

- aucune collision avec le châssis V2.7, les butées avant, le
portable ou le Control Panel

- 43 STEP du projet réimportés, exactement un solide valide par STEP

- 26 modules imprimables contrôlés, aucun dépassement du plateau A1

- visserie totale : 72 vis M3 et 72 inserts M3

Validation mécanique OK.

Les découpes USB-A de 18 × 10 mm restent provisoires jusqu'au choix
du modèle exact de rallonge.

---

## Bezel V1.0

Date :

27 juillet 2026

Résultats :

- bezel_full.step : 1 solide valide

- bezel_left.step : 1 solide valide

- bezel_right.step : 1 solide valide

- bezel_joiner_x2.step : 1 solide valide

- modules : 237,3 × 254 × 14 mm

- fenêtre visible : 388 × 221 mm

- jeu autour de la dalle visible : 2,0 mm par bord

- dégagement normal bezel / écran : 2,0 mm

- aucune collision avec l'écran, le Control Panel, le châssis ou
la façade I/O

- 47 STEP du projet réimportés, exactement un solide valide par STEP

- 29 modules imprimables contrôlés, aucun dépassement du plateau A1

- visserie totale : 80 vis M3 et 80 inserts M3

Validation STEP et assemblage OK.

---

## Assemblage châssis et panels

Date :

27 juillet 2026

Références :

- châssis V2.6

- flancs V1.2

- Top Panel V1.1

- Control Panel V1.0

Résultats :

- 25 STEP réimportés

- exactement un solide valide par STEP

- modules imprimables compatibles Bambu Lab A1

- largeur intérieure commune : 475 mm

- position verticale du châssis : 180,44 mm

- dégagement portable / Control Panel : 8,0 mm

Validation STEP OK.

---

## Panneau supérieur V1.0

Date :

27 juillet 2026

Résultats :

- top_panel_full.step : 1 solide valide

- top_panel_left.step : 1 solide valide

- top_panel_right.step : 1 solide valide

- quatorze STEP de flanc régénérés : 1 solide valide chacun

Enveloppe d'un module :

219,3 × 140,0 × 12,0 mm.

Interfaces latérales panneau/flanc alignées.

Modules imprimables sans support sur Bambu Lab A1.

Validation STEP OK.

---

## Flancs V1.1

Date :

27 juillet 2026

Résultats :

- flanc gauche complet : 1 solide valide

- six sections gauches : 1 solide valide par section

- flanc droit complet : 1 solide valide

- six sections droites : 1 solide valide par section

Enveloppe maximale des sections :

235,2 × 207,4 × 18,0 mm.

Perçages M3 traversants et lamages extérieurs présents.

Validation des quatorze STEP OK.

---

## Joiners V1.1

Date :

27 juillet 2026

Résultats :

- joiner_horizontal_x2.step : 1 solide valide

- joiner_vertical_x2.step : 1 solide valide

- side_panel_joiner_x14.step : 1 solide valide

- side_panel_alignment_key_x28.step : 1 solide valide

Volume d'une plaque de châssis :

4 583,71 mm³ contre 5 960,49 mm³ en V1.0.

Enveloppes et interfaces mécaniques inchangées.

Validation STEP OK.
