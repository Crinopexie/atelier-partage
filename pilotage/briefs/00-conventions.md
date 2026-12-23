# Brief — section 00 : Conventions du document (rédaction v1.0)

- Pilotage v1, 23/12/2026. Modèle : **Sonnet**.
- Lis d'abord, en entier : `pilotage/CONSIGNES-AGENT-REDACTION.md` et `sections/00-conventions.md` (le modèle à adapter).

## Tâche

Adapter le modèle et rédiger la section 00 « Conventions du document », fichier `sections/00-conventions.md`, version 1.0, statut EN COURS.

## Lectures

- `constitution/PLAN.md` : en entier (la 00 sert à toutes les sections).
- `constitution/00-DECISIONS-CADRAGE.md` : en entier.
- `outils/config.json` et `registres/NOMS-FICHIERS.md`.

## Dépendances

- Dépend de : —. Référencé par : toutes les sections.

## Contenu attendu

Thèmes du plan : qui fait foi, rédaction, mots employés, versions, en-tête, statuts, dépendances, structures, identifiants, jeu d'exemples commun.

Adaptations décidées (le projet est un document, pas un logiciel) :

- Retirer le commentaire « MODÈLE » et tous les passages entre crochets.
- Retirer les invariants (convention 2.8, préfixe INV, mention dans les critères de propagation et les statuts). La ligne d'en-tête « Invariants référencés » reste, à « aucun ».
- Retirer ce qui est propre au logiciel (unités monétaires en entiers, interface, paramètres).
- Glossaire : dans la 00, comme une convention (« mots employés » : définition, termes à ne pas employer). Seulement les mots qui prêtent à confusion (atelier partagé, client, artisan, frère, utilisateur, SARL, association, structure qui porte l'atelier…).
- Montants : dire dans la convention de rédaction comment les écrire (euros, HT ou TTC toujours précisé, par mois ou par an) et comment distinguer une donnée constatée d'une hypothèse.
- Structures obligatoires : 00 comme au modèle ; sections 01 à 12 en « chapitre de document » (Objet du chapitre → contenu → ce que le lecteur doit retenir → liste de contrôle), suivies de « Points ouverts ».
- Identifiants : REG-NN-xx et PO-NN-xx. Pas de critères d'acceptation : la liste de contrôle en tient lieu (le préfixe CA reste déclaré dans `outils/config.json`, que tu ne modifies pas).
- Version livrable : préciser que la version remise n'a ni historique, ni en-têtes, ni points ouverts.
- Jeu d'exemples commun : court. Les rôles réels (le frère, l'utilisateur) et quelques clients fictifs présentés comme tels (un particulier débutant, un professionnel, un artisan à l'année, un groupe de musique, une entreprise). Aucun chiffre qui ressemble à un prix ou à un volume décidé.

## Identifiants

PO-00-01 et suivants au besoin.

## Signalements ouverts qui visent cette section

Aucun.

## Particularités

- La 00 ne décide rien sur le fond (offres, prix, statut, machines) : elle fixe la manière d'écrire.
- Aucun nom de personne.
- Il ne devrait pas y avoir de question métier : si tu en as une, pose-la en un seul lot avant d'écrire ; sinon, rédige.
- La section doit rester courte : elle est relue par toutes les conversations suivantes.

## Fin

Compte rendu du §6 des consignes, dans un seul bloc de code Markdown.
