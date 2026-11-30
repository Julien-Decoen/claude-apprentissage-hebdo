# Apprentissage hebdo : un Claude qui apprend de vos corrections

Un skill Claude pour PM (et tous ceux qui travaillent beaucoup avec Claude).

Une fois par semaine, Claude relit vos conversations, repère les moments où vous l'avez corrigé,
repris ou avez dû réexpliquer, et améliore seul sa configuration pour ne plus refaire la même erreur.

- **Il ajoute au plus 3 règles par semaine**, au bon endroit : votre profil, un projet ou un skill.
- **Il vérifie la semaine suivante** si elles ont servi : il réécrit celles qui ne marchent pas et
  retire celles qui sont inutiles.
- **Il ne touche jamais à vos propres règles**, seulement à celles qu'il a ajoutées (marquées
  « appris le … »).
- **Tout est noté** dans `apprentissages.md` : vous pouvez tout relire et tout annuler.

## Installer

**App Claude (web, bureau)**
1. Paramètres → Capacités : activez « Rechercher et référencer les conversations » et la mémoire.
2. Paramètres → Capacités → Skills : importez [`apprentissage-hebdo.zip`](apprentissage-hebdo.zip).

**Claude Code** : copiez le dossier [`apprentissage-hebdo/`](apprentissage-hebdo) dans `~/.claude/skills/`.

## Lancer

Écrivez : « fais mon apprentissage de la semaine ». Le meilleur moment est le début de votre nouveau
cycle de tokens.

## Le rendre automatique

Créez une tâche planifiée **locale** et hebdomadaire dans l'app Claude de bureau, avec la consigne
« fais mon apprentissage de la semaine » :

- **Claude Code dans l'app de bureau** : Scheduled → New task → Local. Elle lit vos conversations sur
  votre ordinateur ; elle tourne quand l'app est ouverte, sinon au lancement suivant.
- **Cowork** : tâche planifiée hebdomadaire. Faites d'abord un essai à la main pour vérifier qu'elle
  voit vos conversations.
- **Terminal seul** : une ligne de `crontab -e` :
  `0 9 * * 1 cd ~ && claude -p "fais mon apprentissage de la semaine" --allowedTools "Read,Write,Edit,Bash(python3 *),Task"`

Évitez une tâche **cloud** : elle tourne sur une autre machine et ne voit pas vos conversations.

## Ce qui reste sur votre machine

Dans Claude Code, `scripts/extraire.py` lit vos conversations en local (`~/.claude/projects/`), sans
dépendance et sans rien envoyer ailleurs. Il ne garde que les messages que vous avez tapés.

## Licence

MIT. Retours et améliorations bienvenus en issue ou en PR.
