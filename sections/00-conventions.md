# 00 — Conventions du document

- **Section** : 00
- **Titre** : Conventions du document
- **Fichier** : 00-conventions.md
- **Version** : 1.0
- **Statut** : VALIDÉE
- **Date de validation** : 23/12/2026
- **Dépend de** : —
- **Référencé par** : toutes les sections
- **Invariants référencés** : aucun
- **Points ouverts traités** : aucun

## 1. Objet

Ce document fixe la manière d'écrire commune à toutes les sections de Atelier partagé. Il ne décide rien sur le fond.

## 2. Conventions

### 2.1 Qui fait foi

1. Pendant la rédaction : `constitution/00-DECISIONS-CADRAGE.md` pour le fond, `constitution/PLAN.md` pour le découpage et les dépendances, le présent document pour les conventions d'écriture.
2. Le texte des sections fait foi devant tout fichier de `generes/`, qui ne sert qu'au repérage.
3. Une fois le projet livré, ses sections sont la seule référence.

### 2.2 Rédaction

1. En français, phrases courtes, sous-titres clairs ; chaque paragraphe sur une seule ligne, séparé du suivant par une ligne vide ; de vraies listes ; un tableau seulement quand il sert.
2. Une règle n'est écrite qu'une fois, dans la section qui la porte ; les autres y renvoient. Seule la section 12 les reprend en synthèse, sans règle nouvelle.
3. Les personnes sont désignées par leur rôle, jamais par leur nom.
4. Les mots sont ceux de la convention 2.3 ; un mot, un sens.

Tout montant s'écrit ainsi :

- en euros, sous la forme « 1 000 € » ;
- avec « HT » ou « TTC » pour un prix, une charge ou une recette ; « sans TVA » si la taxe ne s'applique pas ;
- avec « net », « brut » ou « coût complet » pour une rémunération ;
- avec sa période ou son unité : « par mois », « par an », « de l'heure », « en une fois ».

Tout chiffre dit sa nature :

| Nature | Sens | Écriture |
|---|---|---|
| Donnée constatée | Relevée sur un fait vérifiable (bail, facture, devis, tarif affiché, réponse d'enquête). | Suivie de sa source et de sa date. |
| Hypothèse | Supposée pour calculer, pas encore vérifiée. | Suivie de « (hypothèse) », ou placée dans une colonne ainsi nommée ; « basse », « moyenne », « haute » s'il y en a plusieurs. |
| Objectif | Valeur que le projet veut atteindre. | Précédée ou suivie de « objectif ». |

Une hypothèse ne devient une donnée constatée que lorsqu'une source la confirme.

### 2.3 Mots employés

| Mot | Définition | Ne pas employer |
|---|---|---|
| Atelier partagé (AP) | L'activité que le projet crée : toutes les offres réunies. | fablab, coworking |
| Atelier | La partie du local où sont les machines. | — |
| Local | La cellule d'activité louée en entier : bureaux, atelier et mezzanine. | atelier (pour l'ensemble) |
| Structure qui porte l'atelier | L'entité juridique qui facturera les activités de l'atelier partagé, quelle que soit sa forme. | la société, l'association (tant que la forme n'est pas choisie) |
| Association | L'association existante, locataire du local. Une autre s'écrit « nouvelle association ». | — |
| SARL | La SARL de menuiserie existante des deux frères. | la SARL (pour la structure qui porte l'atelier) |
| Le frère | La personne que l'atelier partagé doit faire vivre, qui y donne les cours et encadre les débutants. | le gérant, le salarié, le moniteur |
| L'utilisateur | L'autre frère, qui décide du projet et le soutient. | utilisateur (pour une personne qui se sert de l'atelier) |
| Client | Personne ou organisation qui paie une prestation de la structure qui porte l'atelier. Un « client extérieur » n'est jamais la SARL. | usager, membre, adhérent (sauf adhésion à une association) |
| Particulier | Client qui vient à titre personnel. | amateur |
| Professionnel | Client qui vient pour son activité. | pro |
| Artisan à l'année | Professionnel qui prend un emplacement d'artisan à l'année, avec stockage. | artisan (seul), locataire, résident |
| Salle de répétition | La salle de la partie bureaux louable à des groupes de musique, sans enregistrement. | studio |

### 2.4 Noms de fichiers

`sections/NN-titre-court.md`, numéro sur deux chiffres, nom donné par `registres/NOMS-FICHIERS.md`.

### 2.5 Versions et journal

1. Chaque section porte une version `X.Y` ; la première version soumise à validation est la 1.0.
2. `Y` augmente pour une correction de forme qui ne change le sens de rien (1.0 → 1.1).
3. `X` augmente, et `Y` repart à 0, pour toute modification qui change le sens d'une règle, d'un chiffre ou d'un point de la liste de contrôle (1.1 → 2.0).
4. `registres/CHANGELOG.md` consigne chaque étape validée, une entrée par étape, en bas : « ## E00NN », puis « [JJ/MM/AAAA] — DOMAINE — décision ». Toute entrée qui modifie une section dont d'autres dépendent porte une liste « À vérifier », cochée au fur et à mesure.

### 2.6 En-tête standard

Chaque section commence, après son titre, par ces lignes, dans cet ordre. Modèle : l'en-tête de ce fichier.

- Section ;
- Titre (celui du plan) ;
- Fichier ;
- Version ;
- Statut ;
- Date de validation (ou « — ») ;
- Dépend de : les sections que le plan indique, chacune avec la version lue, sous la forme « 01 (v1.0) » (ou « — ») ;
- Référencé par : lu dans `generes/MATRICE-DEPENDANCES.md` ;
- Invariants référencés : toujours « aucun » ;
- Points ouverts traités : les points du plan assignés à la section (ou « aucun »).

La présente section s'applique à toutes les autres, qu'elles la citent ou non dans « Dépend de ».

### 2.7 Statuts

| Statut | Sens |
|---|---|
| À RÉDIGER | La section n'existe pas encore. |
| EN COURS | En rédaction ou en révision (la date de validation reste celle de la dernière validation). |
| VALIDÉE | Validée par le pilotage ; date de validation renseignée. |
| À REVÉRIFIER | Une section dont elle dépend a changé de sens. |

### 2.8 Dépendances et renvois

1. Une section **dépend** d'une autre quand elle s'appuie sur son contenu ; celle-ci doit être validée avant.
2. Une section ne dépend jamais d'une section placée après elle.
3. Un **renvoi de navigation** vers une section ultérieure s'écrit « traité en section NN » ; il ne crée aucune dépendance.
4. Un renvoi vers une règle d'une section antérieure cite son identifiant (« REG-NN-xx »), sinon « (règle : section NN) ».

### 2.9 Structures obligatoires

Chaque section suit la structure de sa catégorie, dans l'ordre. Ses points ouverts sont regroupés dans une rubrique finale « Points ouverts » (« Aucun. » s'il n'y en a pas).

| Sections | Structure |
|---|---|
| 00 | Objet → conventions numérotées → modèles → exemples → points ouverts. |
| 01 à 12 (chapitres) | Objet du chapitre → contenu → ce que le lecteur doit retenir → liste de contrôle → points ouverts. |

La liste de contrôle tient lieu de critères d'acceptation : chaque point se vérifie par oui ou non et cite, entre parenthèses, les règles qu'il vérifie quand il y en a.

### 2.10 Identifiants

| Préfixe | Objet | Forme |
|---|---|---|
| REG | Règle | REG-NN-xx |
| PO | Point ouvert | PO-NN-xx |

1. `NN` : numéro de la section ; `xx` : numéro d'ordre sur deux chiffres (trois au-delà de 99).
2. Un identifiant retiré n'est jamais réutilisé.
3. Un identifiant se **définit** en gras en début de puce, de titre ou de cellule de tableau ; une simple citation ne se met jamais en gras à cet endroit.

### 2.11 Version livrable

1. Le corps des sections ne porte aucune trace d'historique ni d'origine des décisions (date d'ajout, « issu du cadrage », ancienne formulation) : l'historique vit dans le journal. La source d'une donnée constatée n'est pas une trace d'historique.
2. La version remise n'a ni historique, ni en-têtes, ni points ouverts : les rubriques « Points ouverts », alors vides, sont retirées.
3. De la présente section, elle ne garde que les règles d'écriture des montants et des chiffres (2.2) et les mots employés (2.3).

## 3. Modèles

### 3.1 Identifiants et liste de contrôle

- **REG-NN-01 — Titre court.** Énoncé de la règle.
- **PO-NN-01 — Question.** Ce qui n'est pas tranché, pourquoi, et qui le tranchera.

Point de liste de contrôle : « - [ ] Chaque prix précise HT ou TTC et son unité (REG-NN-01). »

### 3.2 Chapitre

- `## 1. Objet du chapitre`
- `## 2. Contenu`
- `## 3. Ce que le lecteur doit retenir`
- `## 4. Liste de contrôle`
- `## 5. Points ouverts`

### 3.3 Jeu d'exemples commun

Les exemples de toutes les sections désignent ces personnes par leur rôle, sans les redécrire. Le frère et l'utilisateur sont réels (convention 2.3). Les clients ci-dessous sont **fictifs** : ils ne prouvent aucune demande et ne fixent aucune règle.

| Rôle | Ce qu'il vient chercher |
|---|---|
| Le particulier débutant | Apprendre à se servir des machines pour un premier meuble. |
| Le professionnel | Utiliser ponctuellement une machine ou commander une découpe. |
| L'artisan à l'année | Un emplacement, du stockage et les machines, toute l'année. |
| Le groupe de musique | La salle de répétition. |
| L'entreprise | Privatiser l'atelier pour son équipe. |

Un élément dont un seul exemple a besoin est décrit dans cet exemple, jamais présenté comme un élément du jeu.

## 4. Exemples

**Dépendance.** La section 03 s'appuie sur les sections 01 et 02 : son en-tête porte « Dépend de : 01 (vX.Y), 02 (vX.Y) », avec les versions lues.

**Renvoi.** La section 03 évoque le seuil de recettes à atteindre : elle écrit « traité en section 08 », sans en dépendre.

**Version.** Corriger une faute dans la section 02 la fait passer de 1.0 à 1.1. Changer les clients prioritaires qu'elle désigne la fait passer à 2.0, et les sections qui dépendent d'elle sont à revérifier.

**Montant.** « Accès à l'atelier : … € TTC de l'heure (hypothèse moyenne). »

## 5. Points ouverts

Aucun.
