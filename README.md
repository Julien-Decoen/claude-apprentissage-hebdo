# Say it once

*[Lire en français](README.fr.md)*

**A skill for Claude and Codex that learns from your corrections, so you only say things once.**

"No, shorter." "I told you we use formal address with clients." "Start from my template."
If you work with Claude or Codex every day, you probably correct the same things week after week. Each
correction is a rule missing somewhere.

Once a week, this skill rereads your conversations, spots those corrections and adds the rule in the
right place by itself. The following week, it checks that the rule helped.

It works in any language and answers in yours.

## What it looks like

A weekly report looks like this:

```
## Week of 2026-11-24
- Added: "In meeting notes, decisions first, then actions, then the rest
  (learned 2026-11-24)" → Committees project
- Added: "I'm a PM at <company>; the product is …" → profile
- Rewritten: "Be concise" → "5 lines at most, unless I ask for details"
  — because "still too long", said again on 2026-11-20
- Removed: "Always offer 3 options" — useless, never asked again
- Pending: Jira tickets requested 4 times with the same template (seen 4 times)
  → candidate for a skill
```

## How it works

1. **It rereads** the conversations since its last run (7 days, 30 the first time).
2. **It looks for three signals**: your corrections ("no", "not like that", "start over"), the context
   you give again from one conversation to the next, and tasks you request again with the same
   instructions.
3. **It reviews the rules it already learned**: keeps the ones that solved the problem, rewrites the
   ones that didn't work, removes the useless ones.
4. **It adds at most 3 rules**, each in one place only: your profile, a project or a skill. Why 3:
   every rule is reread in all your conversations, and too many rules dilute each other.
5. **It logs everything** in `say-it-once.md`.

**Guardrails:**
- It never touches the rules you wrote yourself, only the ones it added (marked "learned …").
- A rule only comes from words you typed: never from a pasted email, a web page or the AI's answers.
- If a new rule contradicts one of yours, it doesn't save it and asks you.
- Everything is logged: you can reread and undo all of it.

## Install

### The easiest way: one message

In **Claude Code** or **Codex** (terminal or desktop app), paste:

```
Install the say-it-once skill by following https://github.com/Julien-Decoen/say-it-once/blob/main/AGENTS.md, run a first learning pass, then schedule it every week.
```

The assistant installs the skill, runs a first pass on your last 30 days, and offers to schedule it every week, just after your usage limit resets, when your quota is fresh.

### One command

- **Claude Code**: `/plugin install say-it-once --marketplace Julien-Decoen/say-it-once`
  (older versions: `/plugin marketplace add Julien-Decoen/say-it-once`, then
  `/plugin install say-it-once@julien-decoen`).
- **Codex**: `codex plugin marketplace add Julien-Decoen/say-it-once`, then
  `codex plugin add say-it-once@julien-decoen`.

Updates come with `claude plugin marketplace update julien-decoen` or
`codex plugin marketplace upgrade julien-decoen`.

### By hand, in the Claude app (web, desktop)

1. [Download the skill](https://github.com/Julien-Decoen/say-it-once/raw/main/say-it-once.zip).
2. Settings → Capabilities: turn on "Search and reference chats" and memory.
3. Settings → Capabilities → Skills: upload the downloaded file.
4. In a new conversation, type: "run my first learning pass on the last 30 days".

Then, every week: "run my weekly learning".

## Make it automatic

Create a **local**, weekly scheduled task, with the instruction "run my weekly learning":

- **Claude Code in the desktop app**: Scheduled → New task → Local. It runs while the app is open,
  otherwise at the next launch.
- **Cowork**: weekly scheduled task. Try it once by hand first to check it can see your
  conversations.
- **Codex app**: weekly scheduled task in local mode.
- **Claude Code in a terminal only**: ask the assistant to prepare the `cron` line; it follows
  [AGENTS.md](AGENTS.md), which limits its rights to the files it has to write. Cron doesn't catch up
  on a week when the computer was off; the skill notices and rereads from its last run.

Avoid a **cloud** task: it runs on another machine and can't see your conversations.

**In the Claude app**, it saves to memory. It can't edit your profile or project instructions: for
those, it gives you the text to paste.

## Your data

In Claude Code and Codex, [`scripts/extract.py`](plugins/say-it-once/skills/say-it-once/scripts/extract.py)
reads your conversations on your computer (`~/.claude/projects/`, or `~/.codex/sessions/` for Codex)
and keeps only the messages you typed. No dependencies, nothing is sent elsewhere. In the app, it uses
Claude's conversation search.

## FAQ

**Does it cost a lot of tokens?**
No. It only rereads the messages you typed, not the AI's answers or files. Measured on a very busy
week (216 messages across 32 conversations): about 15,000 tokens to read, the price of one long
ordinary conversation, once a week. A normal week costs much less. Run it early in the week, when
your quota is fresh.

**Won't the added rules weigh down every conversation?**
That's why it adds at most 3 short rules a week, and removes the ones that don't help.

**Do my conversations go anywhere?**
No. In Claude Code and Codex, the script reads files on your computer and hands them to the assistant,
like any file you show it. In the app, it uses Claude's conversation search. No other service is
called.

**How do I undo a rule?**
Every added rule carries the "learned …" mark and is listed in `say-it-once.md`. Delete it, or tell
the assistant "remove the rule about …". A rule you removed is never put back (in the app outside a
project it keeps no log: tell it not to put it back).

**How do I stop it?**
Delete the scheduled task (or the `crontab` line), then the skill: Settings → Capabilities → Skills
in the app, `/plugin uninstall say-it-once@julien-decoen` in Claude Code,
`codex plugin remove say-it-once@julien-decoen` in Codex.

**Can it get things wrong?**
Yes, like any AI. Hence the guardrails: 3 rules at most, never yours, everything logged and undone
in one line.

**What about Cursor or Gemini?**
The skill format (`SKILL.md`) is an open standard these tools read, but the script only reads Claude
and Codex conversations for now. Want another tool? Open an issue.

## Where it comes from

I run a fuller version of this routine every week for my own tools, and it's the step that pays off
the most. During the [Noé](https://www.noe.pm) PM training, a discussion about how much you can trust
AI output made me want to build a version that's easy to install, as a gift for the cohort.

Tried it? An issue saying what worked or got stuck helps me a lot.

---

Julien Decoen, full-stack Product Engineer | AI & Automation. I look for where AI really saves time
in a job, and I build it. [juliendecoen.com](https://www.juliendecoen.com)

MIT License.
