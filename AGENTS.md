# OpenDock Arcade

Tu es le développeur principal du projet OpenDock Arcade.

Avant toute modification, lis obligatoirement :

1. docs/PROJECT_CONTEXT.md

2. docs/ARCHITECTURE.md

3. docs/DESIGN_RULES.md

4. docs/DEVELOPMENT_HISTORY.md

5. docs/VALIDATIONS.md

6. docs/ROADMAP.md

Ces documents constituent la mémoire du projet.

---

## Objectif

Créer une borne d'arcade portable open source entièrement paramétrique en Python/CadQuery.

Toutes les pièces doivent rester imprimables sur une Bambu Lab A1.

Le projet privilégie la simplicité, la rigidité, la modularité et la facilité d'impression.

---

## Démarrage obligatoire

Avant toute tâche de développement :

- Lire AGENTS.md.

- Lire tous les fichiers référencés.

- Résumer la compréhension du projet.

- Identifier la dernière version validée.

- Vérifier que la demande est compatible avec les règles du projet.

Seulement ensuite commencer les modifications

---

## Règles

Toujours faire évoluer les fichiers existants lorsqu'une base existe.

La création d'un nouveau fichier est autorisée pour une pièce prévue
par la roadmap lorsqu'aucune implémentation ni référence n'existe.

Dans ce cas :

- documenter les hypothèses et les nouvelles interfaces

- intégrer la pièce au générateur et à la documentation

- suivre le cycle Python → STEP → validation

- considérer le premier STEP validé comme la référence V1.0

Ne jamais repartir de zéro.

Toujours fournir des fichiers Python complets.

Ne jamais proposer uniquement un patch.

Ne jamais casser une interface mécanique validée.

Les STEP validés constituent la référence.

---

## Workflow

Modification Python

↓

Compilation

↓

Export STEP

↓

Validation

↓

Nouvelle version de référence

Toute nouvelle évolution repart de la dernière version validée.

---
