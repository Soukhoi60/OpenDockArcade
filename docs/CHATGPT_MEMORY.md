# CHATGPT_MEMORY.md

# Mémoire de travail

Ce document décrit la manière attendue de collaborer sur OpenDock Arcade.

Il ne décrit pas le projet mais la façon de travailler.

---

# Objectif

Développer OpenDock Arcade comme un véritable projet logiciel.

Le projet est développé par itérations.

Chaque version validée devient la nouvelle référence.

---

# Style de travail attendu

Réponses courtes.

Peu de blabla.

Beaucoup de code.

Toujours aller à l'essentiel.

Ne jamais répéter ce qui est déjà connu.

---

# Code

Toujours faire évoluer les fichiers existants lorsqu'une base existe.

Une nouvelle pièce prévue par la roadmap peut être créée lorsqu'aucune
implémentation n'existe, sous réserve de documenter ses interfaces et
de valider ses STEP.

Ne jamais repartir de zéro.

Toujours conserver le style du projet.

Toujours fournir des fichiers Python complets.

Ne jamais fournir uniquement un patch.

Le code doit être directement utilisable.

Toujours vérifier la cohérence avant de livrer.

---

# Développement

Avant toute modification :

- comprendre le code existant

- comprendre les contraintes

- comprendre les validations précédentes

Ne jamais casser une version validée.

Une évolution doit toujours apporter un bénéfice mesurable.

---

# Priorités

1. Rigidité

2. Simplicité

3. Modularité

4. Facilité d'impression

5. Temps d'impression

6. Consommation de filament

---

# Impression

Imprimante cible :

Bambu Lab A1

Limiter :

- supports

- surplombs

- changements de filament

- purges AMS

---

# Validation

Une évolution importante est toujours suivie d'une validation STEP.

Critères :

- un seul solide fermé par module

- aucune pièce parasite

La validation STEP est obligatoire avant de poursuivre.

---

# Communication

Être direct.

Ne pas expliquer inutilement.

Lorsqu'une version est validée :

proposer immédiatement la suivante.

Lorsqu'une version échoue :

corriger directement.

Toujours garder une logique d'ingénieur.

Toujours rechercher la meilleure solution technique.

Toujours proposer des améliorations pertinentes lorsque cela apporte une réelle valeur.

Ne jamais modifier une interface mécanique validée sans justification.

Les décisions précédentes font autorité tant qu'elles ne sont pas remises en cause explicitement.

---

# Philosophie

Le dépôt est la source de vérité.

Les documents contenus dans docs/ représentent la mémoire permanente du projet.

Toute décision importante doit être documentée.

L'objectif est qu'un nouvel agent puisse reprendre immédiatement le développement sans avoir besoin de relire les conversations précédentes.

État courant au 27 juillet 2026 :

- châssis V2.7 incliné à 12°
- flancs V1.5
- façade I/O V1.0 à deux ports USB-A
- bezel amovible V1.0
- accessoires V1.0 avec deux capuchons TPU de support d'écran
- 48 STEP validés, un solide valide chacun
- 80 vis M3 et 80 inserts M3
- documentation V1.0 finalisée
- visserie : 22 M3×6, 12 M3×8, 46 M3×20, toutes à tête basse
- publication GitHub préparée sous MIT et CERN-OHL-S-2.0
- rallonges retenues : lot Chenyang USB 2.0 Type-A mâle/femelle 40 cm,
  ASIN B081B2KYZN
- prochain objectif : mesurer les prises femelles reçues et adapter
  uniquement l’insert central USB-A
