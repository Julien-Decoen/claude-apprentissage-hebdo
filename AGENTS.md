# Instructions for the agent installing this skill

You were given this repository's link to install the `say-it-once` skill. Do everything you can do
yourself; ask only for what the person alone can do. Talk to them simply, in their language: they may
not be technical.

## If you are Claude Code (terminal or desktop app)

1. Install the plugin:
   `claude plugin marketplace add Julien-Decoen/say-it-once`
   then `claude plugin install say-it-once@julien-decoen`.
   If the `claude` command isn't available in your terminal: `git clone
   https://github.com/Julien-Decoen/say-it-once ~/.claude/say-it-once-repo`, then
   `mkdir -p ~/.claude/skills && ln -sfn ~/.claude/say-it-once-repo/plugins/say-it-once/skills/say-it-once ~/.claude/skills/say-it-once`.
2. Run a first learning pass on the last 30 days right away: read the installed `SKILL.md`
   (`~/.claude/plugins/cache/julien-decoen/say-it-once/*/skills/say-it-once/SKILL.md`,
   or `~/.claude/skills/say-it-once/SKILL.md`) and follow it, with `--days 30` in step 1.
3. Offer to make it automatic once a week, just after their weekly usage limit resets, when their
   quota is fresh: ask for the reset day and time shown by `/usage` (or Settings → Usage in the app),
   otherwise default to Monday at 9 am:
   - in the desktop app: create a local, weekly scheduled task with the instruction "run my weekly
     learning", if you have the tool for it; otherwise, give the path Scheduled → New task → Local;
   - in a terminal only, and only if the person says yes, a `crontab -e` line. First copy the
     installed `scripts/extract.py` to `~/.claude/say-it-once-extract.py`, a fixed place that plugin
     updates don't move. Replace `<claude>` with the output of `command -v claude` (cron doesn't know
     the person's PATH) and `<script>` with the absolute path of that copy (for example
     `/Users/ana/.claude/say-it-once-extract.py`, no `~`, no `*`). Rights are limited to that one
     script and to the files the skill may write:
     `0 9 * * 1 cd ~ && <claude> -p "run my weekly learning, with the script python3 <script>" --allowedTools "Read,Task,Bash(python3 <script> *),Write(~/.claude/CLAUDE.md),Edit(~/.claude/CLAUDE.md),Write(~/.claude/say-it-once.md),Edit(~/.claude/say-it-once.md),Write(~/.claude/skills/*/SKILL.md),Edit(~/.claude/skills/*/SKILL.md),Write(**/CLAUDE.md),Edit(**/CLAUDE.md),Write(**/CLAUDE.local.md),Edit(**/CLAUDE.local.md)"`
     Replace `0 9 * * 1` with the chosen time (minute, hour, `*`, `*`, weekday with Sunday = 0). Run the
     command once by hand to check it works, and say that cron doesn't catch up on a run missed
     while the computer was off: the app's scheduled task is more reliable;
   - never a cloud task: it can't see the conversations.
4. End in three lines: what is installed, what the first pass found, and when it will run again.

## If you are Codex (terminal, app or extension)

1. Install the plugin:
   `codex plugin marketplace add Julien-Decoen/say-it-once`
   then `codex plugin add say-it-once@julien-decoen`.
   If those commands don't exist in your version: `git clone
   https://github.com/Julien-Decoen/say-it-once ~/.codex/say-it-once-repo`, then
   `mkdir -p ~/.agents/skills && ln -sfn ~/.codex/say-it-once-repo/plugins/say-it-once/skills/say-it-once ~/.agents/skills/say-it-once`.
2. Run a first learning pass on the last 30 days right away: read the installed `SKILL.md`
   (`~/.codex/plugins/cache/julien-decoen/say-it-once/*/skills/say-it-once/SKILL.md`,
   or `~/.agents/skills/say-it-once/SKILL.md`) and follow it, with `--tool codex --days 30` in step 1.
3. Offer to make it automatic once a week, just after their weekly usage limit resets, when their
   quota is fresh (ask for the reset day and time shown by `/status`, otherwise default to Monday at
   9 am), with a weekly scheduled task in the Codex app, in local mode, with the instruction "run my weekly learning". Don't set up a `cron` line for Codex:
   running it unattended would give it write access to its own configuration. Never a cloud task: it
   can't see the conversations.
4. End in three lines, as above.

## If you are in the Claude app (web, desktop, mobile) without file access

You can't install a skill yourself. Guide the person step by step, one step at a time:

1. Download the skill: https://github.com/Julien-Decoen/say-it-once/raw/main/say-it-once.zip
2. Settings → Capabilities: turn on "Search and reference chats" and memory.
3. Settings → Capabilities → Skills: upload the downloaded file.
4. Open a new conversation and type: "run my first learning pass on the last 30 days".
