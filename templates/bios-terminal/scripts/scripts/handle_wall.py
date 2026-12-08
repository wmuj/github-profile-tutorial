#!/usr/bin/env python3
"""
Interactive GitHub Issues handler for WMUJ BIOS Terminal Profile.
Supported Issue titles:
  - term:sign | <message>     -> Append message to /var/log/wall
  - term:theme:cyan           -> Switch terminal accent to Cyber Cyan
  - term:theme:lemon          -> Switch terminal accent to Acid Lemon
  - term:theme:matrix         -> Switch terminal accent to Matrix Green
  - term:theme:violet         -> Switch terminal accent to Quantum Violet
"""

from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATE_FILE = ROOT / "data" / "terminal_state.json"
VALID_THEMES = {"cyan", "lemon", "matrix", "violet"}


def clean(s: str, limit: int = 56) -> str:
    s = re.sub(r"[\r\n\t]+", " ", s).strip()
    s = re.sub(r"[<>]", "", s)
    return s[:limit]


def main() -> None:
    title = os.environ.get("ISSUE_TITLE", "").strip()
    body = os.environ.get("ISSUE_BODY", "").strip()
    author = os.environ.get("ISSUE_AUTHOR", "visitor").strip()
    date_label = dt.datetime.now(dt.timezone.utc).strftime("%b %d")

    if STATE_FILE.exists():
        state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    else:
        state = {"theme": "cyan", "themed_by": "wmuj", "wall": []}

    lower = title.lower()
    reply = ""

    if lower.startswith("term:theme:"):
        target = lower.split("term:theme:", 1)[1].strip().split()[0]
        if target in VALID_THEMES:
            state["theme"] = target
            state["themed_by"] = author
            wall = state.get("wall", [])
            wall.insert(0, {"user": author, "msg": f"switched terminal accent -> {target}", "date": date_label})
            state["wall"] = wall[:6]
            reply = f"⚡ Thanks @{author}! Terminal accent switched to **`{target}`** and synced live."
        else:
            reply = f"Unknown theme `{target}`. Choose one of: `cyan`, `lemon`, `matrix`, `violet`."
    elif lower.startswith("term:sign"):
        parts = title.split("|", 1)
        raw = parts[1].strip() if len(parts) > 1 and parts[1].strip() else body
        msg = clean(raw) or "hello from github!"
        wall = state.get("wall", [])
        wall.insert(0, {"user": author, "msg": msg, "date": date_label})
        state["wall"] = wall[:6]
        reply = f"👋 Signed `/var/log/wall` as @{author}: `{msg}`. Refresh the profile in a few seconds!"
    else:
        sys.exit(0)

    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as fh:
            fh.write(f"reply={reply}\n")
    print(f"[ok] {reply}")


if __name__ == "__main__":
    main()
