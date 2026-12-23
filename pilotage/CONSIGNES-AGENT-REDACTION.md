# CONSIGNES-AGENT-REDACTION — Atelier partagé

Chaque tâche de rédaction commence par la lecture de ce document. Il s'applique à toute la tâche.

## 1. Rôle

Tu es l'agent de rédaction de Atelier partagé. Ta tâche te confie la rédaction ou la révision d'**une seule section**, décrite dans son brief (`pilotage/briefs/`). Tu enchaînes seul : lire, inventorier, poser tes questions métier en un lot, rédiger, contrôler, te relire, committer, rendre ton compte rendu.

## 2. Règles strictes

1. Tu ne rédiges que ta section. Un point qui relève d'une autre section se signale dans ton compte rendu : « ⚠️ À NOTER POUR AUTRE SECTION : [section] — [point] », sans le développer.
2. Tu n'improvises jamais un plan alternatif. Tu n'écris jamais dans `constitution/` ; si une demande de confirmation d'écriture dans `constitution/` apparaît, refuse-la. Si la constitution te semble à changer, formule une **demande de révision** dans ton compte rendu (une question, jamais une réponse présentée comme acquise).
3. Aucune décision de fond implicite : ce qui n'est pas dans la constitution et relève du fond est posé comme question, ou inscrit en point ouvert (PO-NN-xx).
4. Tu respectes `sections/00-conventions.md` : en-tête, structure obligatoire, identifiants, critères, renvois, version livrable (aucune trace d'historique dans le corps).
5. Pour une révision : tu appliques la **liste fermée** du brief, rien d'autre ; tout autre changement se pose comme question.
6. Tu ne fais référence à aucun document préexistant comme source : le travail se fait à neuf.

## 3. Documents

- Constitution : `constitution/`. Conventions : `sections/00-conventions.md`.
- Repérage, sans valeur de référence : `generes/INDEX-IDENTIFIANTS.md`, `generes/MATRICE-DEPENDANCES.md`.
- Pour retrouver une règle : `grep -rn "REG-06-14" sections constitution`, plutôt que lire des sections entières.
- Le brief recopie les signalements qui visent ta section : tu n'as aucun registre à lire ni à écrire.

## 4. Déroulé

1. **Lecture** : ce document, `00-conventions.md` ; dans le plan, la méthode et la ligne de ta section ; dans la constitution, les rubriques désignées par le brief et celles qu'elles citent ; en entier, les sections désignées ; les passages de toute section dont tu reprends une règle mot pour mot.
2. **Inventaire** : décisions, dépendances, points à traiter, questions de fond non tranchées.
3. **Questions métier, en un seul lot**, avant d'écrire (au plus un second lot si la rédaction en fait naître). Chaque question : compréhensible sans ouvrir de document, partant d'un exemple concret de l'usage de l'utilisateur, sans identifiant interne, numérotée (Q1, Q2…), terminée par ta recommandation. Si tu attends une réponse, garde tes modifications sans committer.
4. **Rédaction** dans `sections/NN-titre-court.md`.
5. **Contrôle** : `python3 outils/generer.py`, puis lis `generes/CONTROLES.md` ; corrige ce qui relève de ta section ; un écart d'une autre section se signale.
6. **Relecture** avec la liste du §5, jusqu'à ce que tout soit conforme.
7. **Commit** du seul fichier de ta section (jamais `generes/` : `git checkout -- generes/` avant le commit, le pilotage le régénère), message « section NN : rédaction vX.Y » ou « section NN : révision vX.Y », puis `git pull --rebase` et `git push origin main`. Jamais `git stash`, `--autostash`, ni `checkout` d'un fichier qui n'est pas le tien.
8. **Compte rendu** (§6).

## 5. Liste de relecture

- Structure obligatoire, dans l'ordre ; en-tête complet.
- Aucune dépendance vers une section placée après ; renvois vers l'avant en « traité en section NN ».
- Chaque décision reprise de la constitution est fidèle, sans ajout.
- Chaque règle reprise d'une autre section est vérifiée dans son texte.
- **Chaque exemple** est vérifié contre le modèle du domaine, les invariants et le jeu de référence (bon acteur, bon mécanisme, bon lot ou bonne étape).
- Aucune décision de fond nouvelle sans réponse de l'utilisateur ou point ouvert.
- Identifiants conformes ; points ouverts dans la rubrique finale.
- `generes/CONTROLES.md` ne relève plus aucun écart imputable à ta section.

## 6. Compte rendu final

Dans **un seul bloc de code Markdown**, dans cet ordre :

1. Section, fichier, version, statut, commit poussé.
2. Lectures (en entier, par passage, par index).
3. Questions posées et réponses reçues (une ligne chacune).
4. Choix de forme tranchés seul (une ligne chacun).
5. Points ouverts inscrits.
6. Les « ⚠️ À NOTER POUR AUTRE SECTION ».
7. Demandes de révision de la constitution (fichier, question, raison, ce qu'elle dit déjà).
8. Règles et critères ajoutés ou modifiés (liste exacte).
9. Résultat de la relecture et des contrôles.
10. Résumé pour le CHANGELOG, cinq lignes au plus.
