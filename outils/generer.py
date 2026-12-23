#!/usr/bin/env python3
"""Produit les fichiers de generes/ à partir des sections, du plan et des registres.

    python3 outils/generer.py               écrit les fichiers de generes/
    python3 outils/generer.py --verifier    n'écrit rien ; sort en erreur (code 1) si un
                                            fichier généré n'est plus à jour, ou si la
                                            constitution a changé sans que le conseil
                                            ait mis à jour ses empreintes
    python3 outils/generer.py --empreintes  (conseil seulement) réécrit les empreintes

Bibliothèque standard seulement. Le texte des sections fait foi : si une règle
d'analyse se trompe, on corrige ce script, jamais une section.

Sources :
- outils/config.json : préfixes d'identifiants, option « citations_avant » ;
- registres/NOMS-FICHIERS.md : numéro et fichier de chaque section ;
- constitution/PLAN.md : colonne « Dépend de » des tableaux du plan (facultatif) ;
- sections/*.md : en-tête standard, identifiants définis et cités ;
- registres/SIGNALEMENTS.md : signalements ouverts ;
- registres/EMPREINTES-CONSTITUTION.md : empreintes SHA-256 de tous les constitution/*.md.

Un identifiant se définit en gras en début de puce, de titre ou de cellule de tableau
(« - **REG-10-01 — Titre.** … ») ; une simple citation ne se met jamais en gras à cet endroit.

Produit : INDEX-IDENTIFIANTS.md, MATRICE-DEPENDANCES.md, ETAT.md, CONTROLES.md.
"""
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
GENERES = RACINE / "generes"
SECTIONS = RACINE / "sections"
CONSTITUTION = RACINE / "constitution"
REGISTRES = RACINE / "registres"
CONFIG = json.loads((RACINE / "outils" / "config.json").read_text(encoding="utf-8"))
PREFIXES = CONFIG["prefixes"]
CHAMPS_ENTETE = ["Section", "Titre", "Fichier", "Version", "Statut", "Date de validation",
                 "Dépend de", "Référencé par", "Invariants référencés", "Points ouverts traités"]
if "INV" not in PREFIXES:
    CHAMPS_ENTETE.remove("Invariants référencés")
STATUTS = {"À RÉDIGER", "EN COURS", "VALIDÉE", "À REVÉRIFIER"}
CITATIONS_AVANT = CONFIG.get("citations_avant", False)
ENTETE_GENERE = "Généré le {date} par `outils/generer.py` — ne pas modifier à la main : corriger la source, puis relancer le script."
RE_LIGNE_DATE = re.compile(r"^Généré le \d\d/\d\d/\d{4} par ")

P = "|".join(sorted(PREFIXES, key=len, reverse=True))
RE_ID = re.compile(rf"(?<![\w-])((?:{P})-\d\d(?:\d|-\d{{2,3}})?)(?![\w-]|-\d)")
RE_PLAGE = re.compile(rf"(?<![\w-])((?:{P})-(?:\d\d-)?)(\d{{2,3}}) à \1(\d{{2,3}})(?![\w-])")
RE_DEF = re.compile(rf"^\s*(?:[-*]\s+|#+\s+|\|\s*)?\*\*((?:{P})-\d\d(?:\d|-\d{{2,3}})?)\b")
RE_ENTETE = re.compile(r"^- \*\*([^*]+?)\s*\*\*\s*:\s*(.*)$")
RE_DEP = re.compile(r"(\d\d)\s*\(v(\d+)\.(\d+)\)")


def lire(chemin):
    return chemin.read_text(encoding="utf-8") if chemin.exists() else ""


def lignes_tableau(texte):
    for ligne in texte.splitlines():
        if ligne.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", ligne):
            yield [c.strip() for c in ligne.strip().strip("|").split("|")]


def sections_connues():
    """{numéro: fichier} d'après registres/NOMS-FICHIERS.md."""
    res = {}
    for cellules in lignes_tableau(lire(REGISTRES / "NOMS-FICHIERS.md")):
        if len(cellules) >= 2 and re.fullmatch(r"\d\d", cellules[0]):
            res[cellules[0]] = cellules[1].strip("`")
    return dict(sorted(res.items()))


def dependances_plan():
    """{numéro: [numéros]} d'après la colonne « Dépend de » des tableaux du plan."""
    res, col = {}, None
    for cellules in lignes_tableau(lire(CONSTITUTION / "PLAN.md")):
        if "Dépend de" in cellules:
            col = cellules.index("Dépend de")
        elif not re.fullmatch(r"\d\d", cellules[0]):
            col = None
        elif col is not None and len(cellules) > col:
            res[cellules[0]] = re.findall(r"\b\d\d\b", cellules[col])
    return res


def section_proprietaire(ident):
    pre, reste = ident.split("-", 1)
    if PREFIXES[pre]["section"] is not None:
        return PREFIXES[pre]["section"]
    return reste.split("-")[0]


def identifiants_cites(texte):
    trouves = set(RE_ID.findall(texte))
    for debut, a, b in RE_PLAGE.findall(texte):
        largeur = len(a)
        for n in range(int(a), int(b) + 1):
            trouves.add(f"{debut}{n:0{largeur}d}")
    return trouves


def analyser_section(num, fichier):
    texte = lire(SECTIONS / fichier)
    info = {"num": num, "fichier": fichier, "existe": bool(texte), "entete": {},
            "definis": {}, "cites": set(), "deps": {}}
    if not texte:
        return info
    corps = []
    for i, ligne in enumerate(texte.splitlines()):
        m = RE_ENTETE.match(ligne)
        if i < 30 and m and m.group(1) in CHAMPS_ENTETE:
            info["entete"][m.group(1)] = m.group(2).strip()
        else:
            corps.append(ligne)
    info["doubles"] = []
    for ligne in corps:
        m = RE_DEF.match(ligne)
        if m:
            enonce = re.sub(r"\*\*", "", ligne.split(m.group(1), 1)[1]).strip(" .—-:|")
            if m.group(1) in info["definis"]:
                info["doubles"].append(m.group(1))
            info["definis"].setdefault(m.group(1), enonce[:90])
    info["cites"] = identifiants_cites("\n".join(corps)) - set(info["definis"])
    for d, x, y in RE_DEP.findall(info["entete"].get("Dépend de", "")):
        info["deps"][d] = (int(x), int(y))
    return info


def version(info):
    m = re.match(r"(\d+)\.(\d+)", info["entete"].get("Version", ""))
    return (int(m.group(1)), int(m.group(2))) if m else None


def empreintes_actuelles():
    """Tous les fichiers .md de constitution/, fins de ligne ramenées à LF (copies Windows)."""
    return {chemin.name: hashlib.sha256(chemin.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
            for chemin in sorted(CONSTITUTION.glob("*.md"))}


def empreintes_enregistrees():
    res = {}
    for cellules in lignes_tableau(lire(REGISTRES / "EMPREINTES-CONSTITUTION.md")):
        if len(cellules) >= 2 and re.fullmatch(r"[0-9a-f]{64}", cellules[1].strip("`")):
            res[cellules[0].strip("`")] = cellules[1].strip("`")
    return res


def signalements_ouverts():
    res = []
    for cellules in lignes_tableau(lire(REGISTRES / "SIGNALEMENTS.md")):
        if len(cellules) >= 5 and re.fullmatch(r"G\d+", cellules[0]) and cellules[4].strip("*` ").lower() == "ouvert":
            res.append((cellules[0], re.findall(r"\b\d\d\b", cellules[2])))
    return res


def produire():
    connues = sections_connues()
    plan = dependances_plan()
    infos = {n: analyser_section(n, f) for n, f in connues.items()}
    date = datetime.date.today().strftime("%d/%m/%Y")
    tete = ENTETE_GENERE.format(date=date)

    definitions = {}
    for n, info in infos.items():
        for ident, enonce in info["definis"].items():
            definitions.setdefault(ident, []).append((n, enonce))
    citations = {}
    for n, info in infos.items():
        for ident in info["cites"]:
            citations.setdefault(ident, set()).add(n)

    # INDEX
    index = ["# Index des identifiants", "", tete, "",
             "| Identifiant | Défini en | Début de l'énoncé | Cité par |", "|---|---|---|---|"]
    for ident in sorted(definitions, key=lambda i: (i.split("-")[0], [int(x) for x in i.split("-")[1:]])):
        n, enonce = definitions[ident][0]
        cite = ", ".join(sorted(citations.get(ident, set()) - {n})) or "—"
        index.append(f"| {ident} | {n} | {enonce.replace('|', '/')} | {cite} |")

    # MATRICE
    referencants = {n: set() for n in infos}
    for n, info in infos.items():
        for d in set(info["deps"]) | set(plan.get(n, [])):
            referencants.setdefault(d, set()).add(n)
    matrice = ["# Matrice des dépendances", "", tete, "",
               "| Section | Dépend de (plan) | Dépend de (en-tête) | Référencé par |", "|---|---|---|---|"]
    for n in infos:
        en_tete = ", ".join(f"{d} (v{x}.{y})" for d, (x, y) in sorted(infos[n]["deps"].items())) or "—"
        matrice.append(f"| {n} | {', '.join(plan.get(n, [])) or '—'} | {en_tete} | "
                       f"{', '.join(sorted(referencants.get(n, set()))) or '—'} |")

    # ETAT
    etat = ["# État des sections", "", tete, "",
            "| Section | Fichier | Version | Statut | Date de validation |", "|---|---|---|---|---|"]
    for n, info in infos.items():
        e = info["entete"]
        etat.append(f"| {n} | {info['fichier']} | {e.get('Version', '—')} | "
                    f"{e.get('Statut', 'À RÉDIGER' if not info['existe'] else '—')} | {e.get('Date de validation', '—')} |")

    # CONTROLES
    ecarts = []
    actuelles, enregistrees = empreintes_actuelles(), empreintes_enregistrees()
    if not enregistrees:
        ecarts.append("- **Constitution** : aucune empreinte enregistrée ; lancer `python3 outils/generer.py --empreintes` à la fin du cadrage.")
    else:
        for nom in sorted(set(actuelles) | set(enregistrees)):
            if enregistrees.get(nom) != actuelles.get(nom):
                ecarts.append(f"- **Constitution** : `{nom}` a changé (ou a été ajouté ou retiré) sans mise à jour des empreintes par le conseil.")
    for n in sorted(set(plan) - set(connues)):
        ecarts.append(f"- **Section du plan absente de `registres/NOMS-FICHIERS.md`** : {n}.")
    for n in sorted(set(connues) - set(plan)):
        if plan:
            ecarts.append(f"- **Section de `NOMS-FICHIERS.md` absente des tableaux du plan** : {n}.")
    for n, info in infos.items():
        for ident in info.get("doubles", []):
            ecarts.append(f"- **Défini deux fois** : {ident} dans la {n}.")
    for ident, defs in sorted(definitions.items()):
        if len(defs) > 1:
            ecarts.append(f"- **Défini deux fois** : {ident} en {', '.join(d for d, _ in defs)}.")
        proprio = section_proprietaire(ident)
        if defs[0][0] != proprio:
            ecarts.append(f"- **Mal placé** : {ident} est défini en {defs[0][0]}, sa section est {proprio}.")
    for ident, ns in sorted(citations.items()):
        proprio = section_proprietaire(ident)
        if ident not in definitions and infos.get(proprio, {}).get("existe"):
            ecarts.append(f"- **Cité mais jamais défini** : {ident} (cité par {', '.join(sorted(ns))}).")
        for n in sorted(ns):
            if proprio > n and proprio in infos and not CITATIONS_AVANT:
                ecarts.append(f"- **Citation vers l'avant** : la {n} cite {ident} par son identifiant ; "
                              f"la {proprio} est placée après (écrire « traité en section {proprio} »).")
    for n, info in infos.items():
        if not info["existe"]:
            continue
        manquants = [c for c in CHAMPS_ENTETE if c not in info["entete"]]
        if manquants:
            ecarts.append(f"- **En-tête incomplet** : {n}, champs absents : {', '.join(manquants)}.")
        statut = info["entete"].get("Statut")
        if statut and statut not in STATUTS:
            ecarts.append(f"- **Statut inconnu** : {n}, « {statut} » (statuts : {', '.join(sorted(STATUTS))}).")
        for d, (x, y) in info["deps"].items():
            if d > n:
                ecarts.append(f"- **Dépendance vers l'avant** : la {n} dépend de la {d}, placée après.")
            if d not in infos or not infos[d]["existe"]:
                ecarts.append(f"- **Dépend d'une section non rédigée** : la {n} dépend de la {d}.")
            elif info["entete"].get("Statut") == "VALIDÉE" and infos[d]["entete"].get("Statut") not in ("VALIDÉE", "À REVÉRIFIER"):
                ecarts.append(f"- **Dépend d'une section non validée** : la {n}, validée, dépend de la {d} ({infos[d]['entete'].get('Statut', '—')}).")
            v = version(infos[d]) if d in infos else None
            if v and v[0] != x:
                ecarts.append(f"- **À revérifier** : la {n} a lu la {d} en v{x}.{y} ; la {d} est en v{v[0]}.{v[1]} (sens changé).")
            elif v and v[1] != y:
                ecarts.append(f"- Pour information : la {n} a lu la {d} en v{x}.{y} ; la {d} est en v{v[0]}.{v[1]} (forme).")
        if plan.get(n) is not None and set(plan[n]) != set(info["deps"]):
            ecarts.append(f"- **Dépendances différentes du plan** : {n}, plan {', '.join(plan[n]) or '—'}, "
                          f"en-tête {', '.join(sorted(info['deps'])) or '—'}.")
        if "INV" in PREFIXES:
            cites_inv = {i for i in info["cites"] if i.startswith("INV-")}
            declares = set(RE_ID.findall(info["entete"].get("Invariants référencés", "")))
            if cites_inv != declares and n != PREFIXES["INV"]["section"]:
                ecarts.append(f"- **Invariants référencés inexacts** : {n}, cités {', '.join(sorted(cites_inv)) or 'aucun'}, "
                              f"déclarés {', '.join(sorted(declares)) or 'aucun'}.")
    for g, visees in signalements_ouverts():
        redigees = [v for v in visees if infos.get(v, {}).get("existe")]
        if redigees:
            ecarts.append(f"- Signalement ouvert visant une section déjà rédigée : {g} ({', '.join(redigees)}).")
    controles = ["# Contrôles", "", tete, ""] + (ecarts or ["Aucun écart."])

    return {"INDEX-IDENTIFIANTS.md": index, "MATRICE-DEPENDANCES.md": matrice,
            "ETAT.md": etat, "CONTROLES.md": controles}


def sans_date(texte):
    return "\n".join(l for l in texte.splitlines() if not RE_LIGNE_DATE.match(l))


def main():
    if "--empreintes" in sys.argv:
        lignes = ["# EMPREINTES-CONSTITUTION", "",
                  "Écrites par le seul conseil (`python3 outils/generer.py --empreintes`), après une décision appliquée.", "",
                  "| Fichier | SHA-256 |", "|---|---|"]
        lignes += [f"| `{nom}` | `{emp}` |" for nom, emp in empreintes_actuelles().items()]
        (REGISTRES / "EMPREINTES-CONSTITUTION.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")
        print("Empreintes de la constitution réécrites.")
        return 0
    fichiers = produire()
    if "--verifier" in sys.argv:
        erreur = False
        if not empreintes_enregistrees():
            print("ERREUR : aucune empreinte de la constitution ; lancer --empreintes à la fin du cadrage, puis le script.")
            erreur = True
        elif empreintes_actuelles() != empreintes_enregistrees():
            print("ERREUR : la constitution a changé sans mise à jour des empreintes par le conseil.")
            erreur = True
        for nom, lignes in fichiers.items():
            if sans_date(lire(GENERES / nom)) != sans_date("\n".join(lignes) + "\n"):
                print(f"generes/{nom} n'est plus à jour : lancer python3 outils/generer.py.")
                erreur = True
        if not erreur:
            print("generes/ est à jour.")
        return 1 if erreur else 0
    GENERES.mkdir(exist_ok=True)
    for nom, lignes in fichiers.items():
        (GENERES / nom).write_text("\n".join(lignes) + "\n", encoding="utf-8")
    nb = len(fichiers["CONTROLES.md"]) - 4
    print(f"generes/ écrit ; {nb if fichiers['CONTROLES.md'][-1] != 'Aucun écart.' else 0} écart(s) dans CONTROLES.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
