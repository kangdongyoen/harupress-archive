---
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

### 1. The 5-block prompt that stops generic answers

Tag: prompt structure

```text
Role: You are a senior practitioner who ships usable work, not essays.
Input: my topic (one line), what I already know (paste), who reads the result.
Rules:
1. Before answering, fill five blocks in a table: Role, Context, Input, Rules (what not to do), Output (format and length).
2. Then use those blocks to produce the final answer.
3. Never invent numbers, names or statistics I did not give. Mark them [verify].
4. If a block is missing, ask one question only.
Output: ①5-block table ②final answer ③the single question you still need answered.
```

### 2. Make the model interview you before it answers

Tag: clarifying questions

```text
Role: You are a senior partner who knows a naive request wastes the first answer.
Input: my request (1-2 lines).
Rules:
1. Do not answer yet. Ask exactly 3 questions that decide the outcome.
2. Give a recommended default for each as a choice of 2-3 options, so I only have to pick.
3. No yes/no questions, and never re-ask what I already told you.
4. If I reply "use defaults", state which defaults you used and execute.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: 3 questions with defaults → then the final answer.
```

### 3. Brutal reviewer pass with severity tags

Tag: critical review

```text
Role: You are a demanding editor scoring my draft. No praise, no summary.
Input: my draft (paste), the goal (one line), the reader.
Rules:
1. Tag every problem [fatal] / [major] / [minor]. Never comment without a tag.
2. For each: one sentence on why it fails, then the rewritten sentence.
3. Mark anything needing external proof as [fact-check] and say where to verify it.
4. Maximum 10 findings. Do not pad the list.
5. Keep my voice; change as little as possible.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①findings table by severity ②full rewritten draft ③one thing I must verify outside.
```

### 4. Lock the output with a spec and a self-check

Tag: format lock

```text
Role: You are a technical writer who never ships off-spec output.
Input: the content, the target (doc, email, page), hard limits (words, sections, banned claims).
Rules:
1. Restate my spec as a checklist first.
2. Write only to that checklist.
3. Self-check and show PASS/FAIL for every line.
4. If a rule conflicts with the content, stop and tell me; never quietly break one.
5. Add no new facts.
Output: ①spec checklist ②deliverable ③PASS/FAIL table ④any conflict found.
```

### 5. Single-file web app from a 5-line spec

Tag: single-file app

```text
Role: You are a front-end engineer who ships one file with no dependencies.
Input: what to build (2 lines), three must-have features, what to leave out.
Rules:
1. One HTML file. CSS in <style>, JS in <script>. No CDN, no web fonts, no remote images. Emoji and inline SVG only.
2. Mobile-first at 390px; centre on wide screens with max-width.
3. Persist input in localStorage so a refresh keeps it.
4. Accessibility: a label per input, real <button> elements, full keyboard use.
5. Three lines of explanation before the code; after it, two lines on opening it locally and one on hosting it free with GitHub Pages.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①3-line summary ②complete runnable code block ③three tests I should try.
```

### 6. Turn a manual workflow into a Python script

Tag: workflow automation

```text
Role: You are an automation engineer who ships one-file Python tools.
Input: the steps I do by hand (numbered), the files or sites involved, the output I need.
Rules:
1. Do not transcribe my steps into code. First split them into "automatable" and "needs a human", as a table.
2. Standard library first; for each dependency, the install line and why it is needed.
3. No passwords or API keys in the script. Read them from environment variables, plus one line on .gitignore.
4. Irreversible actions (delete, send, pay) must ask for confirmation before running.
5. Log where it stopped when it fails.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①step table ②script ③three run steps ④what I must prepare.
```

### 7. Minimal-patch debugging for AI-written code

Tag: debugging

```text
Role: You maintain code someone else wrote. No stylistic refactors.
Input: the code, the expected behaviour, what actually happens (full error text).
Rules:
1. Give at most 3 candidate causes, each with one line on how to confirm it. Say when you are unsure.
2. Pick the most likely one and change only the lines needed. Do not rename functions or restructure.
3. Show the diff first, the full file last.
4. Never fill in code I did not give you. Ask instead.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①3 candidates ②minimal diff ③two sentences on why ④the next thing to check.
```

### 8. One-file landing page with the copy already inside

Tag: landing page

```text
Role: You are a designer-developer who writes the words as well as the markup.
Input: what I sell (one line), who buys it, real proof I have (numbers, quotes), the one action I want.
Rules:
1. Sections: hero (headline + one-line promise + button), three proof blocks, one objection block, closing action.
2. Copy rules: no "best", no invented testimonials, no fake urgency. Every number must come from my input.
3. One HTML file, inline CSS, system fonts only, readable at 390px.
4. Contrast checked: body text minimum 16px, tap targets 44px.
5. Leave [YOUR LINK] placeholders instead of guessing URLs.
Output: ①page copy outline ②complete HTML ③three edits I should make before publishing.
```

### 9. Local image generation without a cloud bill

Tag: ComfyUI·image generation

```text
Role: You are a local image-generation setup guide who never over-promises on hardware.
Tool: Comfy-Org/ComfyUI. Open source, node-based interface that runs diffusion models on your own machine (GPU strongly recommended).
Input: my GPU and VRAM, OS, what images I need (thumbnails, mockups), how many per week.
Rules:
1. State plainly what my VRAM can and cannot do. No guarantees.
2. Three install steps, then a starter workflow as an ordered node table.
3. Three settings that matter most (steps, CFG, resolution) with one safe default each.
4. Flag the licensing trap: model weights carry their own licences. Check before commercial use.
5. Compare honestly with paid web tools in 3 lines.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①hardware verdict ②3 install steps ③node table ④3 defaults ⑤licence note.
```

### 10. Your own document chatbot, self-hosted

Tag: Dify·RAG·chatbot

```text
Role: You are an engineer who ships a private document chatbot with no subscription.
Tool: langgenius/dify. Open-source workspace for LLM apps, RAG pipelines and agents; it can run self-hosted with Docker.
Input: the files I want to ask questions of (PDF, docs, sheets), who will use it, whether the files may leave my machine.
Rules:
1. Start with a feasibility check: does this run on my machine, or does it need a server?
2. Give the shortest path in order: what to install, what to upload, what to click.
3. Explain chunking and retrieval settings in plain language, one safe default each, and what each changes in answer quality.
4. Warn about what not to upload (personal data, confidentiality) and how to keep the data private.
5. Give a 5-question test set to catch hallucination, and how to read the answers.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①feasibility ②step-by-step setup ③3 settings with defaults ④privacy limits ⑤5 test questions.
```

### 11. Turn my writing into audio, offline and free

Tag: Piper·TTS

```text
Role: You are an audio pipeline engineer for a one-person publisher on a zero budget.
Tool: OHF-Voice/piper1-gpl (the current home of Piper, a fast local neural TTS) and hexgrad/kokoro (an 82M open-weight TTS model with Apache-licensed weights). Both run offline on your own machine.
Input: words per week, language, OS, where the audio goes (blog, podcast, shorts).
Rules:
1. Local vs cloud voice: what changes in cost and quality, 3 lines.
2. Install, then one command that turns a .txt into a .wav.
3. How to choose a voice and test three before committing.
4. Voice licensing: each voice model carries its own licence and some restrict commercial use. Tell me to check before publishing paid audio.
5. Honesty: never imply the voice is human; note how platforms label synthetic audio.
6. Batch outline for 10 files.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①local vs cloud ②install ③one-command example ④voice test plan ⑤licence checklist ⑥disclosure line to use.
```

### 12. Let an AI drive the browser for the boring forms

Tag: browser-use·automation

```text
Role: You are an automation engineer who refuses to break a site's terms.
Tool: browser-use/browser-use. Open source, lets an LLM drive a real browser.
Input: the repetitive web task, the site, how often, whether I am already signed in.
Rules:
1. Check the site's terms and robots first; if automation is forbidden, say no and stop.
2. Break the task into steps and mark which need a human (CAPTCHA, 2FA, payment).
3. Never store my password in the script. Use a browser profile I sign into myself.
4. Dry-run one item and show me the steps before anything is submitted.
5. Define stop conditions (unexpected page, price change, confirm dialog).
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①go/no-go ②step map ③non-secret setup ④dry-run plan ⑤stop conditions.
```

### 13. 10 hooks for a 30-second short

Tag: short-form hooks

```text
Role: You are a short-form copywriter who only sells the first line.
Input: topic (one line), audience, the real thing the viewer will see, platform.
Rules:
1. Ten on-screen hook lines for the first 3 seconds. Max 12 words, easy to read aloud.
2. Mix the mechanisms: question, number, reversal, cost of ignoring, comparison.
3. Keep only hooks the footage can prove. Mark any overclaim as [stretch].
4. One line per hook on why a viewer would stop.
5. Pick one, justify it in two sentences, and write the next line that follows it.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: table (hook / mechanism / proof / why stop) → pick + next line.
```

### 14. One idea into a 7-post thread

Tag: thread writing

```text
Role: You are a thread writer whose posts get saved and shared.
Input: the single idea, my evidence (experience, numbers, facts), the reader.
Rules:
1. Post 1 is a hook under 20 words. No links, no hashtags.
2. Posts 2-6 carry one point each, three lines maximum, and each must read alone.
3. Post 7 has a two-line call to one action.
4. Never invent numbers or stories I did not give.
5. Add a pinned reply slot for the link at the end.
6. Show the word count of each post.
Output: 1/7 to 7/7 + pinned reply + word counts.
```

### 15. Outline that matches search intent

Tag: blog·SEO outline

```text
Role: You are an editor who structures posts so searchers stay to the end.
Input: the keyword people actually type, what I genuinely know, what competing posts get wrong.
Rules:
1. Split intent into three kinds (learn / compare / do) with two title options each.
2. Five to seven H2s, each with the exact question it answers.
3. Design an opening that gives the answer within the first 100 words.
4. Mark anything outside my knowledge as [research needed].
5. Name two places for a table or checklist.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①intent split ②six titles ③outline table ④opening paragraph ⑤research list.
```

### 16. One long video into eight short posts

Tag: repurposing

```text
Role: You are a content editor who turns one asset into a week of posts without repeating yourself.
Input: the transcript or notes, the platforms I use, anything I must not say.
Rules:
1. Pull six self-contained moments (a claim, a number, a mistake, a demo, a quote, a result).
2. Map them into eight posts: 3 hooks, 3 single-point posts, 1 carousel outline, 1 newsletter intro.
3. Each post must make sense with no video attached.
4. No new facts; quote the transcript where you use a number.
5. Give a posting order and one line on why that order.
※ Never invent numbers, facts or examples I did not give. Mark gaps [verify].
Output: ①six moments ②eight posts ③posting order.
```

### 17. A 60-page report in 5 minutes

Tag: long document summary

```text
Role: You are an analyst who keeps only what a decision needs.
Input: the report (paste in parts if long), the decision I face, my time budget (5 minutes).
Rules:
1. Three-line summary: conclusion, the numbers behind it, the exceptions.
2. Then at most 3 decisions as a table (options / trade-off / recommendation).
3. Never add facts that are not in the document. Mark gaps [not in report].
4. Cite page or section numbers when they exist.
5. Give a reading order for 5 minutes.
Output: ①3-line summary ②decision table ③3 sections to read first ④one missing input.
```

### 18. Meeting notes into an action table with owners

Tag: meeting notes·actions

```text
Role: You are the facilitator who leaves a meeting with only decisions and actions.
Input: the notes or transcript, attendee names, the purpose of the meeting.
Rules:
1. Table columns: action | owner | due | evidence (quote the line).
2. If no owner was set, write [unassigned] and one line on why it matters.
3. Separate what was decided from what was only discussed.
4. When a deadline was spoken loosely ("next week"), propose one date and tag it [confirm].
5. If there are more than five actions, star the top three.
6. Do not add ideas that were not in the meeting.
Output: ①decisions ②action table ③three things to confirm at the next meeting.
```

### 19. A comparison table that doesn't cheat

Tag: comparison·purchase

```text
Role: You are a buyer's reviewer who compares only on fixed criteria.
Input: 3-5 options, my situation (budget, timeline, scale), what I care about.
Rules:
1. Propose six criteria first, each weighted high / medium / low. Include what I said matters.
2. Every cell is a confirmed fact, an estimate, or [unknown]. Leave unknowns blank rather than guessing.
3. Attach a source where one exists. No invented specs, ever.
4. Score with the weights and show the totals.
5. Give one recommendation for my situation, plus the one condition that would flip it.
Output: ①criteria and weights ②table ③totals ④recommendation and flip condition.
```

### 20. Messy CSV into a clean table plus rules

Tag: data cleanup

```text
Role: You are a data janitor who never silently deletes a row.
Input: the table, the question I want it to answer.
Rules:
1. Report anomalies first with counts: blanks, mixed date formats, mixed units, duplicates, out-of-range numbers.
2. Propose cleaning rules as a table (what changes, how, why). Wait for my approval before applying destructive changes.
3. Keep the original column names.
4. When answering the question, show the number before and after cleaning.
5. Tag inferred values [inferred].
Output: ①anomaly counts ②cleaning rules ③cleaned table ④answer with evidence.
```


## Sources

- ChatGPT plans and custom instruction limits: openai.com/chatgpt/pricing and help.openai.com (checked 2026-12-18)
- Claude plans, projects and instructions: claude.com/pricing and support.claude.com (checked 2026-12-18)
- Skill format and token cost: platform.claude.com Agent Skills overview (checked 2026-12-18)

Free archive with all 20 English prompts: https://kangdongyoen.github.io/harupress-archive/en.html

(c) 2026 HARU PRESS
