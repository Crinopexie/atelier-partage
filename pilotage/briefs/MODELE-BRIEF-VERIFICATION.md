# Brief — vérification séparée de [la section NN | la vague E00NN] (lecture seule)

<!-- MODÈLE. Après un livrable à fort enjeu ou une vague importante, par un agent qui n'a pas vu le travail se faire. Modèle : le plus capable (Opus). -->

Tu vérifies un travail que tu n'as pas fait. Tu ne modifies **aucun** fichier ; tu peux recalculer par script dans `/tmp`.

## Périmètre

- Section(s) : NN (vX.Y), MM… ; différences à vérifier : `git diff <commit-avant> <commit-après> -- sections/`.
- Ce qui était demandé : [brief(s) dans `pilotage/briefs/…`].

## Vérifie

1. Chaque changement demandé est fait, **en entier** (lis le diff, pas seulement l'en-tête), et rien d'autre n'a changé.
2. Chaque décision reprise de la constitution est fidèle, sans ajout ni restriction.
3. Chaque exemple et chaque critère : cohérent avec le modèle du domaine, les invariants et le jeu de référence (bon acteur, bon mécanisme, bon lot) ; chiffres **recalculés**.
4. Renvois : identifiants existants, jamais vers une section placée après ; deux sections révisées le même jour ne donnent pas deux valeurs différentes au même cas.
5. Version : X si un sens a changé, Y sinon.
6. Vocabulaire du glossaire.

## Rends

Un rapport dans un seul bloc de code Markdown : pour chaque écart, la section, le passage, le problème, la correction proposée (texte prêt à remplacer si c'est court), la gravité ; et la liste de ce qui a été vérifié sans écart.
