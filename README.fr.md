# Say it once

*[Read in English](README.md)*

**Un skill pour Claude et Codex qui apprend de vos corrections, pour que vous n'ayez à dire les choses qu'une fois.**

« Non, plus court. » « Je t'ai déjà dit qu'on vouvoie le client. » « Repars de mon template. »
Si vous travaillez tous les jours avec Claude ou Codex, vous corrigez sans doute les mêmes choses
d'une semaine à l'autre. Chaque correction est une règle qui manque quelque part.

Une fois par semaine, ce skill relit vos conversations, repère ces corrections et ajoute lui-même la
règle au bon endroit. La semaine suivante, il vérifie qu'elle a servi.

## Ce que ça donne

Le compte rendu d'une semaine ressemble à ça :

```
## Week of 2026-11-24
- Added: « Dans un compte rendu, les décisions d'abord, puis les actions, puis le reste
  (learned 2026-11-24) » → projet Comités
- Added: « Je suis PM chez <entreprise> ; le produit est … » → profil
- Rewritten: « Sois concis » → « 5 lignes au plus, sauf si je demande le détail »
  — parce que « encore trop long », redit le 2026-11-20
- Removed: « Toujours proposer 3 options » — inutile, jamais redemandé
- Pending: tickets Jira demandés 4 fois avec la même trame (vu 4 fois)
  → candidat pour un skill
```

Les règles et le compte rendu sont écrits dans votre langue ; seuls les titres du journal et la
marque « learned » restent en anglais, pour qu'il les retrouve d'une semaine à l'autre.

## Comment il travaille

1. **Il relit** les conversations depuis son dernier passage (7 jours, 30 la première fois).
2. **Il repère trois signaux** : vos corrections (« non », « pas comme ça », « recommence »), le
   contexte que vous redonnez d'une conversation à l'autre, et les tâches que vous redemandez avec les
   mêmes consignes.
3. **Il juge les règles déjà apprises** : il garde celles qui ont réglé le problème, réécrit celles qui
   n'ont pas marché, retire celles qui ne servent à rien.
4. **Il ajoute au plus 3 règles**, chacune à un seul endroit : votre profil, un projet ou un skill.
   Pourquoi 3 : chaque règle est relue dans toutes vos conversations, et trop de règles se diluent.
5. **Il note tout** dans `say-it-once.md`.

**Garde-fous :**
- Il ne touche jamais aux règles que vous avez écrites vous-même, seulement à celles qu'il a ajoutées
  (marquées « learned … »).
- Une règle ne naît que de mots que vous avez tapés : jamais d'un mail collé, d'une page web ni des
  réponses de l'IA.
- Si une nouvelle règle contredit l'une des vôtres, il ne l'enregistre pas et vous pose la question.
- Tout est noté : vous pouvez tout relire et tout annuler.

## Installer

### Le plus simple : en un message

Dans **Claude Code** ou **Codex** (terminal ou app de bureau), collez :

```
Installe le skill say-it-once en suivant https://github.com/Julien-Decoen/say-it-once/blob/main/AGENTS.md, lance un premier apprentissage, puis programme-le chaque semaine.
```

L'assistant installe le skill, fait un premier apprentissage sur vos 30 derniers jours, et vous
propose de le programmer chaque semaine, juste après la réinitialisation de votre quota, quand il
est frais.

### En une commande

- **Claude Code** : `/plugin install say-it-once --marketplace Julien-Decoen/say-it-once`
  (versions plus anciennes : `/plugin marketplace add Julien-Decoen/say-it-once`, puis
  `/plugin install say-it-once@julien-decoen`).
- **Codex** : `codex plugin marketplace add Julien-Decoen/say-it-once`, puis
  `codex plugin add say-it-once@julien-decoen`.

Les mises à jour arrivent avec `claude plugin marketplace update julien-decoen` ou
`codex plugin marketplace upgrade julien-decoen`.

### À la main, dans l'app Claude (web, bureau)

1. [Téléchargez le skill](https://github.com/Julien-Decoen/say-it-once/raw/main/say-it-once.zip).
2. Paramètres → Capacités : activez « Rechercher et référencer les conversations » et la mémoire.
3. Paramètres → Capacités → Skills : importez le fichier téléchargé.
4. Dans une nouvelle conversation, écrivez : « fais mon premier apprentissage sur les 30 derniers jours ».

Ensuite, chaque semaine : « fais mon apprentissage de la semaine ».

## Le rendre automatique

Créez une tâche planifiée **locale** et hebdomadaire, avec la consigne « fais mon apprentissage de
la semaine » :

- **Claude Code dans l'app de bureau** : Scheduled → New task → Local. Elle tourne quand l'app est
  ouverte, sinon au lancement suivant.
- **Cowork** : tâche planifiée hebdomadaire. Faites d'abord un essai à la main pour vérifier qu'elle
  voit vos conversations.
- **App Codex** : tâche planifiée hebdomadaire en mode local.
- **Claude Code en terminal seul** : demandez à l'assistant de préparer la ligne `cron` ; il suit
  [AGENTS.md](AGENTS.md), qui limite ses droits aux fichiers qu'il doit écrire. Cron ne rattrape pas
  une semaine où l'ordinateur était éteint ; le skill le remarque et relit alors depuis son dernier passage.

Évitez une tâche **cloud** : elle tourne sur une autre machine et ne voit pas vos conversations.

**Dans l'app Claude**, il enregistre dans la mémoire. Il ne peut pas modifier les instructions de
votre profil ou d'un projet : pour celles-là, il vous donne le texte à coller.

## Vos données

Dans Claude Code et Codex, [`scripts/extract.py`](plugins/say-it-once/skills/say-it-once/scripts/extract.py)
lit vos conversations sur votre ordinateur (`~/.claude/projects/`, ou `~/.codex/sessions/` pour Codex) et ne garde que les messages que vous avez
tapés. Pas de dépendance, rien n'est envoyé ailleurs. Dans l'app, il passe par la recherche de
conversations de Claude.

## Questions fréquentes

**Est-ce que ça coûte cher en tokens ?**
Non. Il ne relit que les messages que vous avez tapés, ni les réponses de l'IA ni les fichiers.
Mesuré sur une semaine très chargée (216 messages dans 32 conversations) : environ 15 000 tokens à
lire, soit le prix d'une longue conversation ordinaire, une fois par semaine. Une semaine normale
coûte bien moins. Lancez-le en début de semaine, quand votre quota est frais.

**Les règles ajoutées ne vont-elles pas alourdir chaque conversation ?**
C'est pour ça qu'il en ajoute au plus 3 par semaine, courtes, et qu'il retire celles qui ne servent
pas.

**Mes conversations partent-elles quelque part ?**
Non. Dans Claude Code et Codex, le script lit les fichiers sur votre ordinateur et les passe à l'assistant, comme
n'importe quel fichier que vous lui montrez. Dans l'app, il utilise la recherche de conversations de
Claude. Aucun autre service n'est appelé.

**Comment annuler une règle ?**
Chaque règle ajoutée porte la marque « learned … » et figure dans `say-it-once.md`. Supprimez-la,
ou dites à l'assistant « retire la règle sur … ». Une règle que vous avez retirée n'est jamais remise (dans l'app hors projet, il n'a pas de
journal : dites-lui de ne pas la remettre).

**Comment l'arrêter ?**
Supprimez la tâche planifiée (ou la ligne `crontab`), puis le skill : Paramètres → Capacités → Skills
dans l'app, `/plugin uninstall say-it-once@julien-decoen` dans Claude Code,
`codex plugin remove say-it-once@julien-decoen` dans Codex.

**Peut-il se tromper ?**
Oui, comme toute IA. D'où les garde-fous : 3 règles au plus, jamais les vôtres, tout est noté et
s'annule en une ligne.

**Et avec Cursor ou Gemini ?**
Le format du skill (`SKILL.md`) est un standard ouvert que ces outils lisent, mais le script ne sait
lire que les conversations de Claude et de Codex pour l'instant. Vous voulez un autre outil ? Ouvrez
une issue.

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
