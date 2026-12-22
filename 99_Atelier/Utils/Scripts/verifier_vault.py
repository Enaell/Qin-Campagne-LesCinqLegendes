#!/usr/bin/env python3
"""Vérifie le vault : liens, notes vides, propriétés, Souffle vital. Lecture seule.
Usage : python3 verifier_vault.py [texte à chercher dans les chemins]"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
# Notes contenant volontairement des exemples de liens
EXEMPTES = ("AGENTS.md", "CLAUDE.md", "README.md", "99_Atelier/Utils/", "99_Atelier/Conventions/", "99_Atelier/Rapport", "99_Atelier/Proposition", "99_Atelier/A trier/", "99_Atelier/A trier/arborescence.md")

fichiers = []
for dossier, sous, noms in os.walk(RACINE):
    sous[:] = [d for d in sous if d not in (".git", ".obsidian", ".trash")]
    for n in noms:
        fichiers.append(os.path.relpath(os.path.join(dossier, n), RACINE).replace(os.sep, "/"))

textes = {}
for f in fichiers:
    if f.endswith(".md"):
        with open(os.path.join(RACINE, f), encoding="utf-8", errors="replace") as h:
            textes[f] = h.read()

index = {}
for f in fichiers:
    morceaux = f.lower().split("/")
    for i in range(len(morceaux)):
        cle = "/".join(morceaux[i:])
        index.setdefault(cle, f)
        if cle.endswith(".md"):
            index.setdefault(cle[:-3], f)

wiki = re.compile(r"\[\[([^\]\n]+?)\]\]")
md = re.compile(r"(?<!\[)\[[^\]\n]*\]\((<[^>\n]+>|(?:[^()\n]|\([^()\n]*\))+)\)")
filtre = sys.argv[1] if len(sys.argv) > 1 else ""
resultats = collections.defaultdict(list)

for f, t in sorted(textes.items()):
    if filtre not in f or f.startswith(EXEMPTES):
        continue
    if not t.strip():
        resultats["Notes vides"].append(f)
        continue
    if not t.startswith("---"):
        resultats["Sans propriétés"].append(f)
    corps = re.sub(r"```.*?```|`[^`\n]*`", "", t, flags=re.S)
    cibles = [x.split("|")[0].rstrip("\\") for x in wiki.findall(corps)]
    cibles += [u.strip("<>").replace("%20", " ") for u in md.findall(corps)
               if not u.startswith(("http", "mailto:"))]
    for c in cibles:
        nom = c.split("#")[0].strip()
        if not nom:
            continue
        but = index.get(nom.lower())
        if but is None:
            resultats["Liens cassés"].append(f"{f} -> {nom}")
        elif but in textes and not textes[but].strip():
            resultats["Liens vers une note vide"].append(f"{f} -> {nom}")
    for ligne in t.splitlines():
        m = re.search(r"Souffle vital[^\d\n]*(\d+)\D*?\(?\s*(\d+(?:\s*/\s*\d+){4})\b", ligne)
        if m:
            total, cases = int(m[1]), [int(x) for x in m[2].split("/")]
            if sum(cases) != total:
                resultats["Souffle vital incohérent"].append(f"{f} : {total} annoncé, {sum(cases)} en cases")

for titre in ("Liens cassés", "Liens vers une note vide", "Notes vides",
              "Souffle vital incohérent", "Sans propriétés"):
    liste = resultats[titre]
    print(f"\n## {titre} : {len(liste)}")
    if titre != "Sans propriétés" or filtre:
        print("\n".join(liste))
