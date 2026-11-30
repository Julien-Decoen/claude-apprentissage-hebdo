#!/usr/bin/env python3
"""Extract your own messages from the last N days of conversations, Claude Code or Codex.

Reads the conversations saved on this computer and keeps only what you typed (no AI
answers, no tool results, no sub-agents), per session, in chronological order.
Nothing leaves the machine. No dependencies.

    python3 extract.py                    # Claude Code, last 7 days
    python3 extract.py --tool codex       # Codex
    python3 extract.py --days 30 --max 400

Claude Code: ~/.claude/projects/*/*.jsonl
Codex:       ~/.codex/sessions/**/*.jsonl and ~/.codex/archived_sessions/*.jsonl
             (or $CODEX_HOME instead of ~/.codex)
"""
import argparse
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

NOISE = ("<command-", "<local-command", "<system-reminder>", "Caveat:", "[Request interrupted",
         "<task-notification", "This session is being continued",
         "<environment_context>", "<user_instructions>", "<turn_aborted>")
# Claude Code writes a refused tool call, with the reason the user typed, as an error
# tool_result that starts with this sentence. Anything else in a tool_result is
# third-party content (a page, a file, a command output) and is never kept.
REFUSAL_START = "The user doesn't want to proceed with this tool use"
REFUSAL_REASON = "the user said:"


def when(ts):
    """ISO timestamp → local datetime; None if missing or unreadable."""
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone()
    except (AttributeError, ValueError):
        return None


def texts(content):
    if isinstance(content, str):
        return [content]
    if not isinstance(content, list):
        return []
    return [b.get("text", "") for b in content
            if isinstance(b, dict) and b.get("type") in ("text", "input_text")]


def refusals(content):
    """Reason the user typed when refusing an action (Claude Code)."""
    reasons = []
    for b in content if isinstance(content, list) else []:
        if not (isinstance(b, dict) and b.get("type") == "tool_result" and b.get("is_error")):
            continue
        for t in texts(b.get("content")):
            if not t.startswith(REFUSAL_START):
                continue
            i = t.find(REFUSAL_REASON)
            if i >= 0 and t[i + len(REFUSAL_REASON):].strip():
                reasons.append("[refused] " + t[i + len(REFUSAL_REASON):].strip())
    return reasons


def read(f):
    with f.open(encoding="utf-8", errors="replace") as stream:
        for raw in stream:
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            if isinstance(d, dict):
                yield d


def claude(f):
    """(timestamp, text) of the typed messages, and the session's folder."""
    msgs, folder = [], ""
    for d in read(f):
        if d.get("type") != "user" or d.get("isSidechain") or d.get("isMeta") or d.get("isCompactSummary"):
            continue
        origin = d.get("origin")
        if isinstance(origin, dict) and origin.get("kind", "human") != "human":
            continue
        folder = folder or d.get("cwd") or ""
        content = (d.get("message") or {}).get("content", "")
        for t in texts(content) + refusals(content):
            msgs.append((d.get("timestamp"), t))
    return msgs, folder or f.parent.name


def codex(f):
    """Codex writes a typed message as `user_message`; recent versions of the app as
    `item_completed` of a `UserMessage`. A session can mix both: keep both, without
    duplicates (same text in the same minute)."""
    msgs, seen, folder = [], set(), ""
    for d in read(f):
        p = d.get("payload") or {}
        if d.get("type") == "session_meta":
            folder = folder or p.get("cwd") or ""
        if d.get("type") != "event_msg":
            continue
        if p.get("type") == "user_message":
            found = [p.get("message") or ""]
        elif p.get("type") == "item_completed" and (p.get("item") or {}).get("type") == "UserMessage":
            found = texts(p["item"].get("content"))
        else:
            continue
        for t in found:
            key = ((d.get("timestamp") or "")[:16], t.strip())
            if key not in seen:
                seen.add(key)
                msgs.append((d.get("timestamp"), t))
    return msgs, folder


def root(tool):
    if tool == "claude":
        return Path.home() / ".claude" / "projects"
    return Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")


def files(tool, since):
    r = root(tool)
    patterns = ([r.glob("*/*.jsonl")] if tool == "claude"
                else [r.glob("sessions/**/*.jsonl"), r.glob("archived_sessions/*.jsonl")])
    found = {}
    for pattern in patterns:
        for f in pattern:
            try:
                mtime = f.stat().st_mtime
            except OSError:
                continue
            if mtime >= since:
                found[f] = mtime
    return sorted(found, key=found.get)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--tool", choices=("claude", "codex"), default="claude")
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--max", type=int, default=600, help="characters kept per message")
    a = p.parse_args()
    if not root(a.tool).is_dir():
        print(f"Folder not found: {root(a.tool)}. No {a.tool} conversations on this computer.")
        sys.exit(2)
    since = time.time() - a.days * 86400
    found = files(a.tool, since)
    reader = claude if a.tool == "claude" else codex
    total, unreadable = 0, 0
    for f in found:
        try:
            msgs, folder = reader(f)
        except OSError:
            unreadable += 1
            continue
        lines = []
        for ts, t in msgs:
            t = t.strip()
            moment = when(ts)
            if not t or t.startswith(NOISE) or (moment is not None and moment.timestamp() < since):
                continue
            stamp = moment.strftime("%Y-%m-%d %H:%M") if moment else "?"
            lines.append(f"  [{stamp}] {t[:a.max]}")
        if lines:
            name = f.stem[-8:] if a.tool == "codex" else f.stem[:8]
            print(f"\n## Session {name} — folder {folder or '?'}")
            print("\n".join(lines))
            total += len(lines)
    extra = f", {unreadable} unreadable" if unreadable else ""
    print(f"\n{total} message(s) in {len(found)} file(s){extra}, {a.tool}, last {a.days} days.")


if __name__ == "__main__":
    main()
