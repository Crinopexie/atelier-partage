# 00 — Conventions du document

- **Section** : 00
- **Titre** : Conventions du document
- **Fichier** : 00-conventions.md
- **Version** : 0.1
- **Statut** : EN COURS
- **Date de validation** : —
- **Dépend de** : —
- **Référencé par** : toutes les sections
- **Invariants référencés** : aucun
- **Points ouverts traités** : aucun

<!-- MODÈLE : premier livrable du projet. À adapter à l'étape 4 de DEMARRAGE.md, puis à valider. Retirer ce commentaire. Les passages entre crochets sont à remplacer ou à supprimer selon le projet (voir ADAPTER.md). -->

## 1. Objet

Ce document fixe les conventions communes à toutes les sections de Atelier partagé : qui fait foi, rédaction, versions, en-tête, statuts, dépendances, structures obligatoires, identifiants, critères d'acceptation et jeu de référence.

## 2. Conventions

### 2.1 Qui fait foi

1. Pendant la rédaction : `constitution/00-DECISIONS-CADRAGE.md` pour le fond, `constitution/PLAN.md` pour la méthode (découpage, structures, propagation).
2. Le texte des sections fait foi devant tout fichier de `generes/`, qui ne sert qu'au repérage.
3. Une fois le projet livré, ses sections sont la seule référence.

### 2.2 Rédaction

1. En français, phrases courtes, sous-titres clairs ; chaque paragraphe sur une seule ligne, séparé du suivant par une ligne vide ; de vraies listes ; un tableau seulement quand il sert.
2. Une règle n'est écrite qu'une fois, dans la section qui la porte ; les autres y renvoient.
3. Vocabulaire : celui du glossaire (section [05]) ; un mot, un sens.
4. [Projet logiciel : valeurs monétaires en entiers de la plus petite unité, jamais en nombre à virgule ; types explicites.]

### 2.3 Noms de fichiers

`sections/NN-titre-court.md`, numéro sur deux chiffres, nom donné par `registres/NOMS-FICHIERS.md`.

### 2.4 Versions et journal

1. Chaque section porte une version `X.Y` ; la première version soumise à validation est la 1.0.
2. `Y` augmente pour une correction de forme qui ne change le sens d'aucune règle (1.0 → 1.1).
3. `X` augmente, et `Y` repart à 0, pour toute modification qui change le sens d'une règle, d'un invariant, d'un paramètre ou d'un critère (1.1 → 2.0).
4. `registres/CHANGELOG.md` consigne chaque étape validée, une entrée par étape, en bas : « ## E00NN », puis « [JJ/MM/AAAA] — DOMAINE — décision ». Toute entrée qui modifie une section dont d'autres dépendent porte une liste « À vérifier », cochée au fur et à mesure.

### 2.5 En-tête standard

Chaque section commence, après son titre, par : Section ; Titre (celui du plan) ; Fichier ; Version ; Statut ; Date de validation (ou « — ») ; Dépend de (sections, chacune avec la version lue, ou « — ») ; Référencé par (lu dans `generes/MATRICE-DEPENDANCES.md`) ; Invariants référencés (ou « aucun ») ; Points ouverts traités (points du plan assignés à la section, ou « aucun »). Modèle : l'en-tête de ce fichier.

### 2.6 Statuts

| Statut | Sens |
|---|---|
| À RÉDIGER | La section n'existe pas encore. |
| EN COURS | En rédaction ou en révision (la date de validation reste celle de la dernière validation). |
| VALIDÉE | Validée par le pilotage ; date de validation renseignée. |
| À REVÉRIFIER | Une section dont elle dépend, ou un invariant qu'elle cite, a changé de sens. |

### 2.7 Dépendances et renvois

1. Une section **dépend** d'une autre quand elle s'appuie sur son contenu ; celle-ci doit être validée avant.
2. Une section ne dépend jamais d'une section placée après elle.
3. Un **renvoi de navigation** vers une section ultérieure s'écrit « traité en section NN » ; il ne crée aucune dépendance.
4. Un renvoi vers une règle d'une section antérieure cite son identifiant (« REG-NN-xx »), sinon « (règle : section NN) ».

### 2.8 Invariants [si le projet en a]

1. La section [07] est le registre unique des invariants (INV-xx) : des vérités toujours vraies, chacune avec sa section d'origine, sa portée, son moment de vérification et un exemple.
2. Un invariant découvert ailleurs n'y est pas défini : il est signalé « ⚠️ À NOTER POUR AUTRE SECTION : [07] Invariants », puis ajouté par une conversation dédiée.
3. Une modification d'invariant se propage aux sections qui le citent (colonne « Cité par » de l'index généré).

### 2.9 Structures obligatoires

Chaque section suit la structure de sa catégorie, dans l'ordre. Ses points ouverts sont regroupés dans une rubrique finale « Points ouverts ».

| Sections | Structure |
|---|---|
| 00 | Objet → conventions numérotées → modèles → exemples. |
| [fonctionnelles] | Objectif → données d'entrée → règles (REG) → résultats attendus → cas d'erreur → critères d'acceptation (CA). |
| [interface] | Objectif → zones de l'écran → comportements (renvoi aux règles) → états et erreurs → critères. |
| [chapitre de document] | Objet du chapitre → contenu → ce que le lecteur doit retenir → liste de contrôle. |
| [glossaire] | Par terme : définition → termes à ne pas employer → section de référence. |

### 2.10 Préfixes d'identifiants

| Préfixe | Objet | Section | Forme |
|---|---|---|---|
| REG | Règle | toute section | REG-NN-xx |
| CA | Critère d'acceptation | toute section | CA-NN-xx |
| PO | Point ouvert | toute section | PO-NN-xx |
| INV | Invariant | [07] | INV-xx |
| [autres préfixes : voir `ADAPTER.md`, §3] | [selon le projet] | [section propriétaire] | [PRE-xx] |

1. `NN` : numéro de la section ; `xx` : numéro d'ordre sur deux chiffres (trois au-delà de 99).
2. Un identifiant retiré n'est jamais réutilisé.
3. La liste des préfixes est aussi déclarée dans `outils/config.json`, pour le script de contrôle.
4. Un identifiant se **définit** en gras en début de puce, de titre ou de cellule de tableau (« - **REG-NN-01 — Titre.** … ») ; une simple citation ne se met jamais en gras à cet endroit.

### 2.11 Version livrable

1. Le corps des sections ne porte aucune trace d'historique ni d'origine des décisions (date d'ajout, « issu du cadrage », ancienne formulation) : l'historique vit dans le journal.
2. À la livraison, on retire de chaque section l'en-tête et la rubrique « Points ouverts », qui doit être vide, et de la 00 ses conventions de fabrication.

### 2.12 Critères d'acceptation [si le projet se vérifie par critères]

1. Chaque critère porte un identifiant CA-NN-xx et cite entre parenthèses les règles qu'il vérifie.
2. Trois temps : « Étant donné » (situation), « Quand » (action), « Alors » (résultat vérifiable par oui ou non) ; « Et » ajoute une étape.
3. Un critère vérifie un seul comportement, en trois à cinq étapes.
4. Toute règle de calcul a au moins un critère suivi d'un tableau « entrées → résultat attendu », avec au moins un cas limite.

### 2.13 Jeu de référence

1. Un jeu d'exemple commun ([personnes, objets, chiffres]) est décrit une seule fois, en 3.3.
2. Les critères et exemples de toutes les sections le reprennent en désignant ses éléments par leur rôle, sans les redécrire.
3. Il est illustratif : il ne fige aucune règle.
4. Un élément dont un seul critère a besoin est décrit dans ce critère, comme créé par lui, jamais présenté comme un élément du jeu.

## 3. Modèles

### 3.1 Identifiants

- **REG-NN-01 — Titre court.** Énoncé de la règle.
- **CA-NN-01** (REG-NN-01)
  - Étant donné …
  - Quand …
  - Alors …
- **PO-NN-01 — Question.** Ce qui n'est pas tranché, pourquoi, et qui le tranchera.

### 3.2 Paramètre [si le projet a des réglages]

- **Nom du paramètre** : type (unité), valeur par défaut, portée, daté ou non.

### 3.3 Jeu de référence

[À décrire au démarrage : chaque élément avec son rôle (« l'utilisateur principal », « l'élément principal », « le personnage principal »), ses caractéristiques utiles aux exemples.]

## 4. Exemples

[Un exemple de dépendance et de renvoi, un exemple de montée de version, tirés du projet.]
