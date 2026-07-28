# OpenDock Arcade

Borne d’arcade portable open source, paramétrique et imprimable en 3D.

Le projet utilise Python et CadQuery. La borne accueille un ordinateur
portable ASUS R753UX-T4039T complet et amovible : le clavier reste sous
le Control Panel et l’écran ouvert est encadré par un bezel démontable.
Les commandes de jeu sont des contrôleurs USB externes.

![Rendu final coté d’OpenDock Arcade](docs/images/opendock-final-dimension-control.png)

## État validé

- châssis V2.7 monté à 12°, parallèle au Control Panel ;
- flancs V1.5 ;
- panneau supérieur V1.1 ;
- Control Panel V1.0, sans joystick ni bouton intégré ;
- façade I/O V1.0 avec insert amovible pour deux ports USB-A ;
- bezel V1.0 avec 2 mm de jeu autour de la zone visible ;
- accessoires V1.0 avec capuchons TPU de support d’écran ;
- 48 fichiers STEP réimportés avec un solide valide chacun ;
- toutes les pièces imprimables compatibles Bambu Lab A1.

## Visserie

Les longueurs sont mesurées sous tête.

| Quantité | Référence | Utilisation |
|---:|---|---|
| 22 | M3×6 mm | Plaques de jonction du châssis, du panneau supérieur, du Control Panel et du bezel ; insert USB-A |
| 12 | M3×8 mm | Guides, butées, supports d’écran et clips de câbles |
| 46 | M3×20 mm | Assemblage des sections de flanc et fixations latérales |
| 80 | Insert thermique M3 Ø4,6 × 5 mm | Toutes les interfaces filetées |

Utiliser des vis à tête basse six pans creux :

- diamètre de tête maximal : 6,5 mm ;
- hauteur de tête maximale : 2,2 mm.

Les logements d’inserts mesurent nominalement Ø4,6 × 5,2 mm. Imprimer
les deux éprouvettes de calibration avant toute série et vérifier les
vis et inserts réellement achetés.

## Génération et validation

La version de référence utilise Python 3.11 et CadQuery 2.8.0.

Sous Windows PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe generate.py
.\.venv\Scripts\python.exe validate.py
```

Sous Linux ou macOS :

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python generate.py
./.venv/bin/python validate.py
```

Le générateur produit :

- les STEP et STL dans `output/` ;
- la nomenclature dans `output/docs/BOM.csv` ;
- la liste détaillée de visserie dans `output/docs/hardware.csv` ;
- les réglages d’impression dans `output/docs/print_list.csv` ;
- le guide dans `output/docs/assembly.md`.

La validation réimporte les 48 STEP, contrôle leur intégrité, vérifie
le plan de visserie et confirme que toutes les pièces déclarées
imprimables tiennent sur un plateau de 256 × 256 mm.

## Impression

Imprimante cible : Bambu Lab A1, plateau utile de 256 × 256 mm.

- structure et pièces mécaniques : PETG ;
- patins et capuchons d’écran : TPU 95A ;
- limiter les supports et imprimer les faces visibles contre le plateau
  lorsque la liste d’impression le précise.

## Assemblage

Respecter l’ordre du guide généré. Les principales règles sont :

1. calibrer les trous et les inserts ;
2. assembler séparément les deux flancs ;
3. monter le panneau supérieur, le châssis incliné et le Control Panel ;
4. installer la façade USB et les accessoires du portable ;
5. placer le portable, régler les appuis d’écran puis monter le bezel ;
6. contrôler la ventilation, les câbles et toute la visserie.

Le portable doit toujours être retiré pendant la pose des inserts
thermiques.

## Point restant

Le câble retenu est le lot Chenyang de deux rallonges USB 2.0 Type-A
mâle/femelle de 40 cm, avec fiches mâles coudées à gauche et à droite
([Amazon ASIN B081B2KYZN](https://www.amazon.fr/dp/B081B2KYZN),
lien initial `B01N6RVCLU`).

Les prises femelles sont moulées et ne possèdent pas de fixation de
panneau. Les ouvertures actuelles de 18 × 10 mm restent donc provisoires
jusqu’à la mesure du produit reçu. Seul l’insert central sera adapté
avec un berceau de maintien ; la façade validée restera inchangée.

## Documentation du projet

- `docs/PROJECT_CONTEXT.md` : contraintes et objectifs ;
- `docs/ARCHITECTURE.md` : organisation mécanique et logicielle ;
- `docs/DESIGN_RULES.md` : règles de conception ;
- `docs/PRINTING_GUIDELINES.md` : règles d’impression ;
- `docs/VALIDATIONS.md` : validations des références ;
- `docs/ROADMAP.md` : état d’avancement ;
- `docs/decisions/` : décisions d’architecture.

## Licence

OpenDock Arcade utilise une double licence :

- code Python et infrastructure : licence MIT ;
- modèles matériels, STEP, STL et documentation mécanique :
  CERN-OHL-S-2.0, fortement réciproque.

Les textes complets et la répartition des fichiers sont détaillés dans
[`LICENSE.md`](LICENSE.md).
