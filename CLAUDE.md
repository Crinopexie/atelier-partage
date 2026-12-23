# CLAUDE.md — Atelier partagé

Consignes chargées à chaque session ouverte dans ce dépôt. Elles résument, sans les remplacer, `pilotage/METHODE-PILOTAGE.md` et `pilotage/CONSIGNES-AGENT-REDACTION.md`. Méthode d'origine : `Crinopexie/methode-projets`.

## Le projet

Atelier partagé : un business plan et un plan d'action pour créer un atelier partagé (menuiserie, peut-être métal) qui fasse vivre un poste fixe, pour le frère de l'utilisateur. Le travail se fait en français, par conversations dédiées, sous la coordination d'une conversation de pilotage.

## Arborescence

- `constitution/` : `PLAN.md`, `00-DECISIONS-CADRAGE.md`. Protégée.
- `sections/` : les livrables, `NN-titre-court.md` (noms dans `registres/NOMS-FICHIERS.md`).
- `registres/` : `CHANGELOG.md`, `REVISIONS-EN-ATTENTE.md`, `SIGNALEMENTS.md`, `NOMS-FICHIERS.md`, `EMPREINTES-CONSTITUTION.md` (conseil seulement).
- `generes/` : produits par `outils/generer.py`, jamais modifiés à la main.
- `pilotage/` : méthode, passation, consignes des agents, ouverture du conseil, briefs.
- `outils/` : `generer.py`, `config.json`, garde-fou de la constitution.

## Ce qui fait foi

- Le fond : `constitution/00-DECISIONS-CADRAGE.md`. Le découpage et les structures : `constitution/PLAN.md`. Les conventions : `sections/00-conventions.md`. La méthode de travail : `pilotage/METHODE-PILOTAGE.md`.
- Le texte des sections fait foi devant tout fichier généré.

## La constitution

- Personne ne la modifie en passant : seul le conseil, sur décision explicite de l'utilisateur. Exception : pendant la phase de cadrage du démarrage (jusqu'à la première écriture des empreintes), la conversation de démarrage l'écrit avec l'utilisateur.
- Une modification souhaitée s'inscrit dans `registres/REVISIONS-EN-ATTENTE.md` (question, raison, origine, état « À ÉTUDIER »). Si elle bloque, la section inscrit un point ouvert et le travail continue.
- Une demande de confirmation du garde-fou hors du conseil (et hors de la phase de cadrage) se refuse si l'action écrit dans la constitution ; si elle ne fait que lire, elle s'accepte, en signalant le faux positif.
- Si `python3 outils/generer.py --verifier` signale la constitution : ne rien corriger, prévenir le pilotage.

## Une conversation, un fichier, un objectif fermé

- Une conversation dédiée modifie un seul fichier, pour un objectif fermé (exceptions : seulement celles écrites dans le plan).
- Un point pour une autre section : « ⚠️ À NOTER POUR AUTRE SECTION : [section] — [point] », sans le développer.
- Questions de forme : tranchées seul et signalées. Structure : registre des révisions. Fond : à l'utilisateur, avec un exemple concret et une recommandation.
- Une conversation dédiée termine par son compte rendu complet dans un seul bloc de code Markdown.

## En début de session

1. `git pull`
2. `python3 outils/generer.py --verifier` (en erreur : régénérer, vérifier, committer ; sauf si c'est la constitution).

## Fichiers générés

Après toute modification d'une section, du plan ou de `registres/SIGNALEMENTS.md` : `python3 outils/generer.py`. Le pilotage committe `generes/` avec sa source. Un agent ne committe jamais `generes/` : il lance le script pour lire `generes/CONTROLES.md`, puis fait `git checkout -- generes/` avant son commit. Une erreur dans `generes/` se corrige dans sa source, ou dans le script.

Un identifiant se définit en gras en début de puce, de titre ou de cellule de tableau (« - **REG-10-01 — Titre.** … ») ; une simple citation ne se met jamais en gras à cet endroit.

## Commits

Messages en français, explicites, un commit par étape ; pousser sur `main` au fur et à mesure.

## Chercher

Un identifiant se cherche (`grep -rn "REG-06-14" sections constitution registres` ou `generes/INDEX-IDENTIFIANTS.md`) plutôt que de lire des sections entières.
