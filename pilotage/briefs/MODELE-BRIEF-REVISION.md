# Brief — révision courte : section(s) NN[, MM…] (<objet>)

<!-- MODÈLE de brief de révision, pour une section ou une vague (une partie par section, un agent par section, en parallèle). -->

- Pilotage vNN, JJ/MM/AAAA. Modèle : **Sonnet** (liste fermée). Plan de la vague : CHANGELOG E00NN.
- Lis d'abord : `pilotage/CONSIGNES-AGENT-REDACTION.md` (en entier) et `sections/00-conventions.md`, 2.4 (versions).
- **Un seul fichier par agent** : la section qui t'est confiée. Statut EN COURS pendant la révision ; date de validation inchangée ; ne touche pas « Dépend de » (le pilotage l'aligne).
- Version : X+1.0 si une règle ou un critère change de sens, sinon Y+1.
- Sources : signalements recopiés ci-dessous ; décisions de l'utilisateur ci-dessous ; constitution, rubriques [..] (rien de ce que tu écris ne doit la contredire).

## Signalements recopiés

- GNNN : [recopié du registre].

## Décisions de l'utilisateur (JJ/MM/AAAA), communes

1. [Décision, avec un exemple concret.]
2. …

## Liste fermée par section

- **NN (vX.0 ; règles nouvelles à partir de REG-NN-xx, critères à partir de CA-NN-yy)** : [changements, un par puce ; rien d'autre].
- **MM (…)** : …

## Fin

Les questions de fond ne se tranchent pas : pose-les dans ton compte rendu (question, exemple, recommandation) et réalise le reste. Lance `python3 outils/generer.py` pour voir les écarts de ta section, puis `git checkout -- generes/` si d'autres agents travaillent en même temps : ne committe que ta section. `git pull --rebase`, `git push origin main`. Donne la liste exacte des règles et critères modifiés ou ajoutés, et le compte rendu du §6 des consignes, dans un seul bloc de code Markdown.
