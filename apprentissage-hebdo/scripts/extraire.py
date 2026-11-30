#!/usr/bin/env python3
"""Extrait vos messages des conversations Claude Code des N derniers jours.

Lit ~/.claude/projects/*/*.jsonl en local, ne garde que ce que vous avez tapé
(ni les résultats d'outils, ni les réponses de Claude, ni les sous-agents),
et l'affiche par session, en ordre chronologique. Rien ne sort de la machine.

    python3 extraire.py            # 7 derniers jours
    python3 extraire.py --jours 14 --max 400
"""
import argparse
import json
import time
from pathlib import Path

BRUIT = ("<command-", "<local-command", "<system-reminder>", "Caveat:", "[Request interrupted")


def textes(contenu):
    if isinstance(contenu, str):
        return [contenu]
    return [b.get("text", "") for b in contenu if isinstance(b, dict) and b.get("type") == "text"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--jours", type=int, default=7)
    p.add_argument("--max", type=int, default=600, help="caractères gardés par message")
    a = p.parse_args()
    limite = time.time() - a.jours * 86400
    racine = Path.home() / ".claude" / "projects"
    fichiers = sorted((f for f in racine.glob("*/*.jsonl") if f.stat().st_mtime >= limite),
                      key=lambda f: f.stat().st_mtime)
    total = 0
    for f in fichiers:
        lignes = []
        for brut in f.open(encoding="utf-8", errors="replace"):
            try:
                d = json.loads(brut)
            except ValueError:
                continue
            if d.get("type") != "user" or d.get("isSidechain") or d.get("isMeta"):
                continue
            for t in textes(d.get("message", {}).get("content", "")):
                t = t.strip()
                if t and not t.startswith(BRUIT):
                    ts = (d.get("timestamp") or "")[:16].replace("T", " ")
                    lignes.append(f"  [{ts}] {t[:a.max]}")
        if lignes:
            print(f"\n## Session {f.stem[:8]} — projet {f.parent.name}")
            print("\n".join(lignes))
            total += len(lignes)
    print(f"\n{total} message(s) dans {len(fichiers)} fichier(s), {a.jours} derniers jours.")


if __name__ == "__main__":
    main()
