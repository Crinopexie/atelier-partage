#!/usr/bin/env python3
"""Garde-fou de la constitution (hook PreToolUse, déclaré dans .claude/settings.json).

Lit sur l'entrée standard l'appel d'outil au format JSON des hooks. Si l'appel écrit,
déplace ou supprime un fichier de constitution/, répond « ask » : la personne doit
confirmer elle-même. Sinon, ne répond rien et laisse l'appel suivre son cours.

Limites connues : il ne voit pas une écriture faite par un interpréteur (python, node…),
un chemin Windows (constitution\\), un joker, un `cd constitution` suivi d'une commande,
ni les clones des agents hors du projet. La vraie protection reste les empreintes
(`outils/generer.py --verifier`) et la relecture du `git diff` après chaque conseil.

Bibliothèque standard seulement.
"""
import json
import os
import re
import sys

MESSAGE = "Constitution : seul le Conseil constitutionnel la modifie, sur décision explicite de l'utilisateur."

OUTILS_FICHIER = {"Write", "Edit", "MultiEdit", "NotebookEdit"}

# Commandes et formes shell qui écrivent, déplacent ou suppriment un fichier.
ECRITURE_SHELL = re.compile(
    r"""(?x)
    (?:^|[\s;&|(`])(?:rm|rmdir|unlink|mv|cp|install|ln|touch|truncate|tee|dd|shred|chmod|chown|
        rsync|patch|pandoc|ed|ex|vi|vim|nano)\b
    | \bsed\b[^|;&]*\s-[a-zA-Z]*i
    | \bgit\s+(?:rm|mv|checkout|restore|reset|apply|stash|clean|am|cherry-pick|revert|merge|rebase|pull)\b
    | (?<![0-9&])>>?\s*["']?[^\s;&|]*constitution/ | \bof=[^\s;&|]*constitution/
    """
)


def vise_constitution(chemin, racine):
    if not chemin:
        return False
    chemin = os.path.normpath(os.path.join(racine, chemin)) if not os.path.isabs(chemin) else os.path.normpath(chemin)
    cible = os.path.join(os.path.normpath(racine), "constitution")
    return chemin == cible or chemin.startswith(cible + os.sep)


def commande_vise_constitution(commande):
    # Un chemin de fichier de la constitution contient toujours « constitution/ » ;
    # le mot seul (« la constitution », « Conseil constitutionnel ») ne suffit pas.
    if "constitution/" not in commande:
        return False
    return bool(ECRITURE_SHELL.search(commande))


def main():
    try:
        appel = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0
    outil = appel.get("tool_name", "")
    entree = appel.get("tool_input", {}) or {}
    racine = os.environ.get("CLAUDE_PROJECT_DIR") or appel.get("cwd") or os.getcwd()
    alerte = False
    if outil in OUTILS_FICHIER:
        alerte = vise_constitution(entree.get("file_path") or entree.get("notebook_path"), racine)
    elif outil == "Bash":
        alerte = commande_vise_constitution(entree.get("command", ""))
    if alerte:
        json.dump({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": MESSAGE,
        }}, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
