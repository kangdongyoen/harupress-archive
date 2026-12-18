#!/usr/bin/env python3
"""Build the free Claude Skill .md from data.json (English prompts only).

Run after build_data.py:
    python3 build_en_skill.py

Writes assets/skills/haru-press-ai-setup/SKILL.md and runs the dash / Korean /
forbidden-word checks on it.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data.json")
OUT_DIR = os.path.join(HERE, "assets", "skills", "haru-press-ai-setup")
OUT = os.path.join(OUT_DIR, "SKILL.md")

KOREAN_RE = re.compile(r"[\uac00-\ud7a3\u3131-\u318e]")
DASH_RE = re.compile(r"[\u2014\u2013\u2015\u2500]")
FORBIDDEN_RE = re.compile(r"시공|견적|발주|인테리어|현장|루센트|미수금|lucent", re.I)

HEAD = """---
name: haru-press-ai-setup
description: Use when the user wants a reusable ChatGPT or Claude setup instead of one-off answers: writing custom instructions once, giving each recurring job its own project, or saving a repeatable method as a SKILL.md file. Also carries 20 copy-paste prompts for prompt structure, building small tools, free AI stacks, writing and research.
---

# HARU PRESS AI Setup

One SKILL.md file for people who pay for ChatGPT or Claude and still start every task from an empty chat box. It bundles the three setup rules from the HARU PRESS English archive and the 20 English prompts that go with them.

Version 1.0. Archive page: https://kangdongyoen.github.io/harupress-archive/en.html (checked 2026-12-18).

## When to use this skill

- The user pays for ChatGPT Plus or Claude Pro and wants the tool to remember how they work.
- The user asks how to write custom instructions, how to organize projects, or how to create a Claude skill.
- The user wants a prompt that produces usable output on the first try for prompt design, small tools, free AI stacks, writing or research.

## How to use it

1. Read the three rules below and apply the one the user is missing.
2. Pick a prompt from the library by number and paste it into the chat, filling the lines after the final marker with the user's own material.
3. If the user's request repeats, turn the finished prompt into a SKILL.md file (Rule 3).

## Rule 1. Write your instructions once

ChatGPT: Settings, Personalization, Custom instructions. Up to 5,000 characters on Plus and Pro, 1,500 on Free and Go.
Claude: Settings, Your Claude, Instructions.

Write three lines:

- Your role: who you are and what you do.
- The answer format you want: structure, length, tone.
- The things it must never do: invented numbers, filler, guessing.

Starter block to paste:

```text
You are my working partner for [your work].
Answer in [format] and keep it under [length].
Ask one question when something is missing. Never invent numbers, names or sources: mark unknown values as [verify].
```

## Rule 2. One project per recurring job

Keep the brief, the files and the history in one place per recurring job: one project per client, one per weekly report, one per product line. Project instructions apply only inside that project.

Claude gives every account projects, up to five on the free plan. ChatGPT Plus has expanded projects.

## Rule 3. Save what worked as a file

A Claude skill is a folder with a SKILL.md file inside. Two frontmatter lines (name, description) tell the tool when to use it, and the body holds the method. The metadata stays in context at about 100 tokens per skill; the body loads only when it is triggered, under 5k tokens.

```text
my-skill/
  SKILL.md
```

Use Rule 1's three lines as the body. Write the description as "Use when the user ...".

## The 20 prompts

Each prompt has four blocks: Role, Input, Rules, Output. Paste the whole block, then replace the bracketed parts with your own material.

"""

TAIL = """
## Sources

- ChatGPT plans and custom instruction limits: openai.com/chatgpt/pricing and help.openai.com (checked 2026-12-18)
- Claude plans, projects and instructions: claude.com/pricing and support.claude.com (checked 2026-12-18)
- Skill format and token cost: platform.claude.com Agent Skills overview (checked 2026-12-18)

Free archive with all 20 English prompts: https://kangdongyoen.github.io/harupress-archive/en.html

(c) 2026 HARU PRESS
"""


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    prompts = [p for p in data["prompts"] if p["lang"] == "en"]
    if len(prompts) != 20:
        raise SystemExit("expected 20 English prompts, got %d" % len(prompts))

    parts = [HEAD]
    for i, p in enumerate(prompts, 1):
        parts.append("### %d. %s\n\nTag: %s\n\n```text\n%s\n```\n\n" % (i, p["title"], p["tag"], p["text"].rstrip()))
    parts.append(TAIL)
    doc = "".join(parts)

    problems = []
    if DASH_RE.search(doc):
        problems.append("dash-like chars: %r" % DASH_RE.findall(doc)[:5])
    if KOREAN_RE.search(doc):
        problems.append("korean chars: %r" % KOREAN_RE.findall(doc)[:5])
    if FORBIDDEN_RE.search(doc):
        problems.append("forbidden word hit")
    if doc.count("```") % 2 != 0:
        problems.append("unbalanced code fences")
    if problems:
        raise SystemExit("SKILL.md validation failed: " + "; ".join(problems))

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote %s (%d chars)" % (OUT, len(doc)))


if __name__ == "__main__":
    main()
