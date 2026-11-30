# Apprentissage hebdo

**Un skill Claude qui apprend de vos corrections, pour ne plus avoir à dire deux fois la même chose.**

« Non, plus court. » « Je t'ai déjà dit qu'on vouvoie le client. » « Repars de mon template. »
Si vous travaillez tous les jours avec Claude, vous corrigez sans doute les mêmes choses d'une semaine
à l'autre. Chaque correction est une règle qui manque quelque part.

Une fois par semaine, ce skill relit vos conversations, repère ces corrections et ajoute lui-même la
règle au bon endroit. La semaine suivante, il vérifie qu'elle a servi.

## Ce que ça donne

Le compte rendu d'une semaine ressemble à ça :

```
## Semaine du 24/11
- Ajoutée : « Dans un compte rendu, les décisions d'abord, puis les actions, puis le reste
  (appris le 2026-11-24) » → projet Comités
- Ajoutée : « Je suis PM chez <entreprise> ; le produit est … » → profil
- Réécrite : « Sois concis » → « 5 lignes au plus, sauf si je demande le détail »
  — parce que « encore trop long », redit le 20/11
- Retirée : « Toujours proposer 3 options » — inutile, jamais redemandé
- En attente : tickets Jira demandés 4 fois avec la même trame (vu 4 fois)
  → candidat pour un skill
```

## Comment il travaille

1. **Il relit** les conversations des 7 derniers jours.
2. **Il repère trois signaux** : vos corrections (« non », « pas comme ça », « recommence »), le
   contexte que vous redonnez d'une conversation à l'autre, et les tâches que vous redemandez avec les
   mêmes consignes.
3. **Il juge les règles déjà apprises** : il garde celles qui ont réglé le problème, réécrit celles qui
   n'ont pas marché, retire celles qui ne servent à rien.
4. **Il ajoute au plus 3 règles**, chacune à un seul endroit : votre profil, un projet ou un skill.
   Pourquoi 3 : chaque règle est relue dans toutes vos conversations, et trop de règles se diluent.
5. **Il note tout** dans `apprentissages.md`.

**Garde-fous :**
- Il ne touche jamais aux règles que vous avez écrites vous-même, seulement à celles qu'il a ajoutées
  (marquées « appris le … »).
- Si une nouvelle règle contredit l'une des vôtres, il ne l'enregistre pas et vous pose la question.
- Tout est noté : vous pouvez tout relire et tout annuler.

## Installer (2 minutes)

**App Claude (web, bureau)**
1. Paramètres → Capacités : activez « Rechercher et référencer les conversations » et la mémoire.
2. Paramètres → Capacités → Skills : importez [`apprentissage-hebdo.zip`](apprentissage-hebdo.zip).

**Claude Code** : copiez le dossier [`apprentissage-hebdo/`](apprentissage-hebdo) dans `~/.claude/skills/`.

Puis écrivez : « fais mon apprentissage de la semaine ». Le bon moment est le début de votre nouveau
cycle de tokens.

## Le rendre automatique

Créez une tâche planifiée **locale** et hebdomadaire dans l'app Claude de bureau, avec la consigne
« fais mon apprentissage de la semaine » :

- **Claude Code dans l'app de bureau** : Scheduled → New task → Local. Elle tourne quand l'app est
  ouverte, sinon au lancement suivant.
- **Cowork** : tâche planifiée hebdomadaire. Faites d'abord un essai à la main pour vérifier qu'elle
  voit vos conversations.
- **Terminal seul** : une ligne de `crontab -e` :
  `0 9 * * 1 cd ~ && claude -p "fais mon apprentissage de la semaine" --allowedTools "Read,Write,Edit,Bash(python3 *),Task"`

Évitez une tâche **cloud** : elle tourne sur une autre machine et ne voit pas vos conversations.

**Dans l'app Claude**, il enregistre dans la mémoire. Il ne peut pas modifier les instructions de
votre profil ou d'un projet : pour celles-là, il vous donne le texte à coller.

## Vos données

Dans Claude Code, [`scripts/extraire.py`](apprentissage-hebdo/scripts/extraire.py) lit vos
conversations sur votre ordinateur (`~/.claude/projects/`) et ne garde que les messages que vous avez
tapés. Pas de dépendance, rien n'est envoyé ailleurs. Dans l'app, il passe par la recherche de
conversations de Claude.

## D'où ça vient

J'utilise une version plus complète de cette routine chaque semaine pour mes propres outils, et c'est
l'étape qui rapporte le plus. Pendant la formation PM de [Noé](https://www.noe.pm), un échange sur
la confiance qu'on peut accorder aux résultats de l'IA m'a donné envie d'en faire une version simple à
installer, en cadeau pour la promo.

Vous l'avez essayé ? Une issue pour dire ce qui a marché ou coincé m'aide beaucoup.

---

Julien Decoen, Product Engineer full-stack | IA & Automatisation. Je cherche où l'IA fait vraiment
gagner du temps dans un métier, et je le construis. [juliendecoen.com](https://www.juliendecoen.com)

Licence MIT.
