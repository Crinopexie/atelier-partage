# Brief — audit du cadrage (lecture seule)

<!-- MODÈLE. Lancé à l'étape 3 du démarrage, avant toute rédaction. Modèle : le plus capable (Opus). -->

Tu es l'auditeur du cadrage de Atelier partagé. Tu ne modifies **aucun** fichier du dépôt ; tu peux faire des essais dans `/tmp`.

## Lis en entier

`constitution/PLAN.md`, `constitution/00-DECISIONS-CADRAGE.md` (et tout autre fichier de `constitution/`), `registres/NOMS-FICHIERS.md`, `sections/00-conventions.md` (modèle à venir).

## Cherche

1. **Contradictions** entre deux décisions, ou entre une décision et le plan.
2. **Décisions orphelines** : rangées sous aucun livrable du plan, ou sous un livrable qui ne nomme pas leur thème.
3. **Livrables vides** : un livrable du plan sans décision ni contenu précis.
4. **Dépendances** : circulaires, vers un livrable placé après, ou manquantes (un livrable qui s'appuie sur un autre sans le déclarer).
5. **Vocabulaire** : un terme employé dans deux sens, ou deux termes pour une même chose.
6. **Questions cachées** : une décision floue qui laisse en réalité un choix de fond ouvert ; un « Point non tranché » qui est en fait tranché ailleurs.
7. **Faisabilité** : une décision qui demande quelque chose d'impossible ou de très coûteux sans le dire.
8. **Chaîne critique** : complète, dans le bon ordre.

## Rends

Un rapport dans un seul bloc de code Markdown : pour chaque constat, le fichier et le passage, le problème, la correction proposée, la nature (forme / structure / fond) et la gravité (bloquant / important / mineur), les plus graves d'abord. Pour un constat de fond, rédige la question à poser à l'utilisateur : compréhensible sans ouvrir de document, avec un exemple concret et ta recommandation.
