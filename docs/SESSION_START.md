# SESSION_START.md

# Procédure de démarrage

Avant toute modification du projet OpenDock Arcade, respecter obligatoirement les étapes suivantes.

---

## 1. Lecture de la documentation

Lire entièrement :

- AGENTS.md

- README_AI.md

- docs/PROJECT_CONTEXT.md

- docs/ARCHITECTURE.md

- docs/DESIGN_RULES.md

- docs/DEVELOPMENT_HISTORY.md

- docs/VALIDATIONS.md

- docs/ROADMAP.md

- docs/PRINTING_GUIDELINES.md

- docs/CHATGPT_MEMORY.md

Lire également les ADR présents dans :

docs/decisions/

---

## 2. Inspection du projet

Explorer le dépôt.

Identifier :

- l'organisation des dossiers

- les principaux modules Python

- les fichiers de configuration

- les scripts d'export STEP

- les dépendances

Ne modifier aucun fichier pendant cette étape.

---

## 3. Résumé obligatoire

Présenter un résumé comprenant :

- le but du projet

- son architecture

- la version actuellement validée

- les contraintes techniques

- les interfaces mécaniques considérées comme figées

- les objectifs de la prochaine version

Attendre la confirmation de l'utilisateur si une incohérence est détectée.

---

## 4. Avant toute modification

Avant de commencer à coder :

- identifier le ou les fichiers concernés

- expliquer brièvement la stratégie choisie

- vérifier que la modification ne casse aucune interface validée

---

## 5. Pendant le développement

Toujours :

- faire évoluer les fichiers existants lorsqu'une base existe

- créer une nouvelle pièce prévue par la roadmap lorsque aucune
implémentation n'existe, selon les règles définies dans AGENTS.md

- respecter le style du projet

- conserver les interfaces publiques

- limiter les modifications au strict nécessaire

- produire un code propre et cohérent

Ne jamais réécrire un module entier sans raison.

---

## 6. Livraison

Lorsque la modification est terminée :

- vérifier la cohérence du code

- vérifier que le code compile

- vérifier qu'aucune interface validée n'a été modifiée

- résumer très brièvement les changements

---

## 7. Validation

Lorsqu'une évolution importante est réalisée :

- générer les STEP

- vérifier que chaque module contient un seul solide fermé

- considérer cette version comme la nouvelle référence uniquement après validation

---

## 8. Style de communication

Réponses courtes.

Peu d'explications.

Privilégier le code.

Éviter les répétitions.

Proposer des améliorations uniquement lorsqu'elles apportent un réel bénéfice technique.

Ne jamais faire de suppositions lorsque le code permet de vérifier.

---

## 9. Principe fondamental

Le dépôt Git est la source de vérité.

Les documents contenus dans `docs/` constituent la mémoire permanente du projet.

Toute nouvelle évolution doit s'appuyer sur cette documentation avant de modifier le code.
