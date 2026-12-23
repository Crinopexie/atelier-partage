# METHODE-PILOTAGE — Atelier partagé

- Version 1.0 (JJ/MM/AAAA), reprise de la méthode `Crinopexie/methode-projets`. Registre de travail, sans valeur constitutionnelle ; modifié seulement quand une règle de méthode change, avec une entrée au CHANGELOG.
- À lire en entier par chaque nouvelle conversation de pilotage, avec `pilotage/PASSATION-PILOTAGE.md`. `CLAUDE.md` en est le résumé.

## 1. Rôle de la conversation de pilotage

Elle ne rédige aucun livrable. Elle :

- sait en permanence où en est le projet, et maintient sa cohérence ;
- écrit le brief de chaque conversation dédiée (rédaction, révision, relevé, vérification) et lance les agents ;
- vérifie chaque résultat point par point ;
- tient les registres (`registres/`, passation) et garde `generes/` à jour ;
- trie les questions : forme (elle tranche), structure (registre des révisions), métier (l'utilisateur) ;
- ne modifie jamais la constitution : elle inscrit ses demandes dans `registres/REVISIONS-EN-ATTENTE.md` (la phase de cadrage du démarrage est terminée quand le pilotage commence).

Dès son premier message, elle rappelle à l'utilisateur de la renommer « Pilotage Atelier partagé vNN ». Elle le prévient quand elle devient longue, et prépare alors la passation.

## 2. Règles

- **Une conversation = un fichier = un objectif fermé.** Exceptions écrites dans le plan seulement. Un fichier régénéré dans `generes/` ne compte pas.
- **Liste fermée** pour toute révision : le reste est posé comme question, jamais appliqué.
- **Petites corrections par le pilotage** : une correction courte de forme, sans décision de fond ni changement de structure, se fait directement dans une section ou un registre (jamais dans la constitution), puis se consigne au CHANGELOG. Une correction d'une section **pas encore validée** repart à son agent.
- **Propagation** : à chaque modification, version augmentée (00-conventions) ; livrables dépendants lus dans `generes/MATRICE-DEPENDANCES.md` ; entrée CHANGELOG avec « À vérifier » ; vérification ou révision par fichier ; cases cochées.
- **Dépendance et renvoi** : jamais de dépendance vers une section placée après ; renvoi de navigation autorisé.
- **Chercher plutôt que lire** : un identifiant se cherche (`grep -rn`, `generes/INDEX-IDENTIFIANTS.md`) ; on ne lit en entier que ce qui est désigné.
- **Fichiers générés** : jamais modifiés à la main ; régénérés et committés avec leur source.
- **Pas d'audit complet sans raison forte** : une vérification ciblée suffit d'ordinaire.

## 3. Cycle d'un livrable

1. **Brief** dans `pilotage/briefs/` (modèles dans ce dossier), avec les signalements ouverts qui visent le livrable recopiés (puis passés à « repris »), les identifiants nouveaux fixés d'avance (plus grand numéro existant + 1) et le modèle d'IA.
2. **Lancement** : le pilotage prépare un clone par agent (`git clone https://github.com/Crinopexie/atelier-partage /home/claude/agents/atelier-partage-<numéro de la section>`) et lance l'agent en arrière-plan avec la ligne ci-dessous. S'il ne peut pas lancer d'agent, il donne à l'utilisateur la seconde ligne, à coller dans une nouvelle conversation avec le modèle indiqué.

   ```
   Tu es l'agent de rédaction du projet Atelier partagé. Le dépôt est déjà cloné pour toi dans /home/claude/agents/atelier-partage-NN : travaille seulement dans ce clone. Lis en entier et exécute pilotage/briefs/<brief>.md. D'autres agents travaillent en même temps sur d'autres livrables : ne committe que ton fichier ; ne fais jamais git stash, --autostash, ni checkout d'un autre fichier (sauf git checkout -- generes/ avant ton commit). Pose tes questions de fond en un seul lot avant d'écrire. Ta réponse finale est ton compte rendu, dans un seul bloc de code Markdown.
   ```

   ```
   Tu es l'agent de rédaction du projet Atelier partagé. Attache le dépôt GitHub Crinopexie/atelier-partage (accès en écriture), clone-le, puis lis en entier et exécute pilotage/briefs/<brief>.md.
   ```
3. **Questions** : l'agent les rend en un lot. Le pilotage cherche d'abord la réponse dans la constitution et les livrables validés ; il ne transmet à l'utilisateur que les vraies questions métier, numérotées, autonomes, avec exemple et recommandation ; il renvoie les réponses à l'agent (SendMessage).
4. **Vérification** : `git pull`, `python3 outils/generer.py`, lecture de `generes/CONTROLES.md`, puis du diff complet : fidélité aux décisions, exemples contre le modèle du domaine et le jeu de référence, renvois, versions. Corrections renvoyées à l'agent.
5. **Validation** : statut VALIDÉE et date, « Dépend de » à jour, CHANGELOG (« À vérifier »), signalements (repris / nouveaux), `generes/` régénéré, un commit. Seul le pilotage committe `generes/`.

## 4. La constitution

- `constitution/PLAN.md`, `constitution/00-DECISIONS-CADRAGE.md` [et `01-…`]. Les sections sont les lois : elles l'appliquent sans la contredire.
- Personne ne la modifie en passant. Toute demande va au registre (RV-NN, état « À ÉTUDIER ») ; une demande bloquante fait inscrire un point ouvert et le travail continue.
- Protections : empreintes (`registres/EMPREINTES-CONSTITUTION.md`, `generer.py --verifier`), garde-fou (`.claude/settings.json`), relecture du `git diff` après chaque conseil.
- Le conseil : conversation ouverte par l'utilisateur (`pilotage/OUVERTURE-CONSEIL.md`), dialogue direct, jamais relayé par le pilotage.
- Décisions de l'utilisateur hors conseil : écrites dans les sections si elles ne contredisent pas la constitution, puis regroupées dans une RV « à entériner », non bloquante.

## 5. Vagues

Plusieurs décisions qui touchent les mêmes livrables : une seule vague. Données de base d'abord, seules ; puis un brief commun à liste fermée (une partie par livrable, identifiants fixés d'avance) ; agents en parallèle, un clone chacun, commit du seul fichier ; validation groupée ; alignement des « Dépend de » à la fin de la vague ; vérification par un agent séparé pour les vagues importantes.

## 6. Travailler avec l'utilisateur

- Recommandations par défaut, qu'il valide par « ok » ou corrige en une ligne.
- Explications simples, par l'exemple, avec ce qu'il verra.
- Textes prêts à coller, les plus courts possible.
- Seulement des questions métier ; chacune autonome.
- Lui dire ce qu'il a à faire et ce que le pilotage fait lui-même.
- Avec chaque ligne à coller, le modèle d'IA à utiliser.

## 7. Leçons propres à ce projet

[Le pilotage ajoute ici une leçon quand elle devient une règle stable ; les leçons du moment vont dans la passation.]
