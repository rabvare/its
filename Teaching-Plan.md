# IT Society Bootcamp — Week 5: Gearing up with Generative AI
### A 3-Day Introductory Week on Using LLMs in Your Daily Work (SWE · Data Science · QA)

**Dates:** July 6 – July 8 (Mon–Wed) · **Format:** In-person / hybrid, facilitator-led
**Intensity:** Light introductory week (≈3 hours of live session per day + optional pre-work)
**Owner / Facilitators:** 2 senior engineers + path mentors (SWE / DS / QA)

---

## 0. TL;DR for facilitators

- **Goal:** By Friday, every participant can (1) explain at a high level what an LLM is and isn't, (2) prompt it well, (3) drive a real coding/analysis/testing task inside an AI-native IDE, and (4) talk confidently about their AI workflow in a job interview.
- **The tools we standardize on:** **Cursor** (IDE) + **Claude** as the model. Default daily model **Claude Sonnet 4.6**; switch to **Claude Opus 4.8** for hard planning/architecture/debugging.
- **The spine of the week:** one shared half-baked project — **"PennyPilot," a personal expense tracker** — that everyone gets running together, then each path extends through its own lens (SWE builds features, DS analyzes the data, QA tests it).
- **The vibe:** not an intense bootcamp. We go slowly, demo live, and let people follow along. Nobody should feel they need to be a strong coder already.

---

## 1. Who this week is for

Participants are one of:
- **New graduates** entering tech,
- **Professionals** between jobs / looking for a new role,
- **Career changers** moving into **SWE, Data Science, or QA**.

What they share: they want to *use* AI (mainly LLMs) in their day-to-day work and, crucially, be able to **talk about it in interviews** — their workflow, how they prompt, where AI helps and where it doesn't.

**Assumed starting point:** comfortable with a computer, can install software, has seen a little code. We do **not** assume professional engineering experience.

---

## 2. Learning outcomes

By the end of the week a participant can:

1. Explain in plain language how an LLM works, what a token / context window is, and why models hallucinate.
2. Choose the right model and "mode" (normal vs. extended thinking) for a task.
3. Write, iterate, and improve prompts using a repeatable structure.
4. Use **Cursor + Claude** day-to-day: chat, inline edits, **Plan mode**, agent runs, and a **CLAUDE.md / rules** file.
5. Complete a real task end-to-end in their specialization with AI assistance.
6. Articulate a personal "AI workflow" story for interviews.

---

## 3. The two models we use (and when)

We standardize on **Claude** inside **Cursor**.

| Model | Use it for | Why |
|---|---|---|
| **Claude Sonnet 4.6** *(default daily driver)* | Everyday coding, edits, explanations, tests, quick Q&A | Fast, strong, cost-effective — the right default for 90% of work |
| **Claude Opus 4.8** *(bring out for hard problems)* | Architecture & planning, tricky debugging, large refactors, "think this through carefully" | Highest reasoning quality; slower/pricier, so use deliberately |

> **Extended thinking ("thinking mode"):** turn it on when the task needs multi-step reasoning (planning a change, debugging a confusing error, designing an approach). Leave it off for simple lookups and quick edits — it's slower and you don't need it. We teach this explicitly on Day 2.

> **Why Cursor?** It's an AI-native IDE that's friendly to beginners, works the same for SWE/DS/QA, and makes the AI workflow (chat, inline, Plan mode, rules files) visible and teachable. Everything we teach transfers to other tools (Claude Code, VS Code + Copilot, etc.).

---

## 4. Pre-work (assign 3–4 days before Day 1)

Pre-work is **light and required**. Two "golden" videos + a setup checklist. Send this as an email/Slack message with the setup guide in `resources/SETUP.md`.

### 4.1 Golden videos (watch before Day 1)

> These are the canonical "watch this first" videos. Titles + creators given so participants can find them on YouTube even if a link rots.

1. **⭐ Andrej Karpathy — "Intro to Large Language Models" (~1 hr).** The single best beginner explanation of what an LLM is. *(Required.)*
2. **⭐ Andrej Karpathy — "Software Is Changing (Again)" / "Software in the era of AI"** (YC AI Startup School talk, ~40 min). Big-picture view of how AI reshapes software work — coined the *"vibe coding"* idea. *(Required — sets up Day 2.)*

**Optional / for the curious:**
- **Anthropic — "Prompt engineering" course / docs** (Anthropic Academy). Great primer for Day 1's prompt section.
- **A long-form podcast with an Anthropic leader (e.g., Dario Amodei or a CTO/research interview on Lex Fridman / Dwarkesh).** Good for the "where is the industry going" framing of the Day 1 panel. *(Optional — recommend to those who want the panel context.)*

> Facilitator note: confirm the exact current links the week before and paste them into the pre-work message. Don't rely on this doc for live URLs.

### 4.2 Setup checklist (must be done before Day 1)

See `resources/SETUP.md` for step-by-step. In short:
- [ ] Install **Cursor** (cursor.com).
- [ ] Sign in and confirm **Claude** models are selectable (Sonnet 4.6 + Opus 4.8).
- [ ] Install **Python 3.11+** and **Git**.
- [ ] Clone / download the **bootcamp project pack** (this folder).
- [ ] Run the one "smoke test" command in SETUP.md and paste the output in the channel so we catch problems before Day 1.

---

## 5. Day-by-day plan

> Each day is ~3 hours with two breaks. Times are suggestions — adjust to your cohort. Keep energy light; favor live demos and "everyone try it now" moments over lecturing.

---

### 📅 Day 1 — AI Fundamentals & Prompt Engineering + Panel
**Theme:** *What is this thing, and how do I talk to it well?*

| Time | Block | What happens |
|---|---|---|
| 0:00–0:15 | **Welcome & week map** | Why this week, what they'll build, how the 3 days connect. Set the "not intense, follow along" tone. |
| 0:15–0:55 | **LLM fundamentals (facilitator-led)** | Plain-language mental model: prediction over tokens, context window, training vs. inference, why hallucinations happen, strengths vs. limits. Reference the Karpathy video everyone watched. |
| 0:55–1:05 | ☕ Break | |
| 1:05–1:55 | **Prompt engineering intro (hands-on)** | The anatomy of a good prompt; iterate-and-improve loop; role/context/constraints/examples; when to use **extended thinking**. Live "bad prompt → good prompt" makeovers, then participants try on their own with the cheat sheet (`resources/prompt-cheatsheet.md`). |
| 1:55–2:05 | ☕ Break | |
| 2:05–2:55 | **🎤 Panel: "How we actually use LLMs"** | 2 senior engineers, moderated. How they use LLMs daily, how the industry is adopting them, how the SWE/DS/QA roles are changing, and where it's heading. (Full panel guide in §6.) |
| 2:55–3:00 | **Wrap + Day 2 preview** | Tease the PennyPilot project and "vibe coding." Remind them no setup issues should remain. |

**Day 1 takeaways:** a working mental model of LLMs + a repeatable prompting structure + an inspiring, realistic picture of the profession.

---

### 📅 Day 2 — Vibe Coding (Tooling deep dive + first hands-on)
**Theme:** *Driving an AI-native IDE — and building something real together.*

| Time | Block | What happens |
|---|---|---|
| 0:00–0:10 | **Recap & framing** | "Vibe coding" defined honestly: you describe intent, the AI drafts, you review/steer. You're the pilot, not a passenger. |
| 0:10–0:50 | **Cursor tour (facilitator-led, everyone follows)** | Chat vs. inline edit (Cmd/Ctrl+K) vs. agent; selecting the model (Sonnet 4.6 default, Opus 4.8 for hard tasks); **Plan mode**; reading and accepting diffs; **extended thinking** toggle and when to use it. |
| 0:50–1:20 | **CLAUDE.md / project rules** | Why a rules file matters; live-write a simple `CLAUDE.md`: "I'm a beginner; explain changes; prefer small steps; for X do Y, never do Z." Use the template in `resources/CLAUDE.md.template`. |
| 1:20–1:30 | ☕ Break | |
| 1:30–2:50 | **🛠️ Hands-on: get PennyPilot running & fix the first TODOs (everyone, together)** | Open the **common-expense-tracker** half-baked project. Facilitator drives; participants follow on their own machines. Use Plan mode to scope a small change, then let Claude implement it, review the diff, run the app. (Project + guided steps in §7 and the project README.) |
| 2:50–3:00 | **Wrap + path preview** | Tomorrow: finish the common core, then split into SWE / DS / QA. Ask people to pick a path. |

**Day 2 takeaways:** fluent enough in Cursor + Claude to make a real change safely, plus a personal `CLAUDE.md`.

---

### 📅 Day 3 — Hands-on practices with AI Tools (common core → specialized paths)
**Theme:** *Do real work in your role, with AI.*

| Time | Block | What happens |
|---|---|---|
| 0:00–0:10 | **Recap & goals for today** | Everyone finishes the shared core, then goes deep in their path. |
| 0:10–0:50 | **Finish the common core (together)** | Complete the remaining must-have PennyPilot TODOs so everyone has a working baseline app. |
| 0:50–1:00 | ☕ Break | |
| 1:00–2:30 | **🚆 Split into paths (mentor per path)** | Participants open their path's half-baked project and work through it with AI. Mentors float. <br>• **SWE** → `projects/swe-path` (build new features on PennyPilot) <br>• **Data Science** → `projects/ds-path` (clean + analyze + model the customers dataset) <br>• **QA** → `projects/qa-path` (write tests, find the seeded bugs) |
| 2:30–2:55 | **Share-back / mini-demos** | A few volunteers per path show what they built and *how they prompted*. This rehearses the interview story. |
| 2:55–3:00 | **Close the week** | Recap outcomes, point to "keep going" resources, collect feedback. |

**Day 3 takeaways:** a finished, demoable artifact in their specialization + a told-out-loud AI workflow story.

---

## 6. Panel guide (Day 1) — "How we actually use LLMs"

**Format:** ~45 min. 2 senior engineers + 1 moderator. Conversational, not slides. The moderator keeps it concrete ("show a real example") and grounded ("where does it fail you?").

**Suggested arc & questions:**

*Warm-up (5 min)*
- Who are you, what do you build, and where does an LLM show up in your week?

*Daily workflow (12 min)*
- Walk us through the last real task where an LLM genuinely helped. What did you ask, and what did you *not* trust it with?
- What's in your prompt when it works well? What does a bad prompt look like?
- When do you reach for the "think harder" / bigger model vs. the fast one?

*Industry & how the roles are changing (12 min)*
- How is your team / company actually adopting these tools? What changed in the last year?
- For someone entering SWE / DS / QA *today*, what's different about the job vs. 3 years ago?
- What's overhyped, and what's underrated?

*The future (10 min)*
- Where do you think this goes for our three roles in the next 2–3 years? What stays human?
- What should a newcomer learn deeply anyway, AI or not?

*Advice for interviews (6 min)*
- If a candidate told you "here's how I use AI in my workflow," what would impress you — and what would be a red flag?

**Moderator tips:** keep answers concrete with real examples; cut off abstract speculation; pull in audience questions in the last 8 minutes.

---

## 7. The projects (half-baked, build-with-AI)

All projects live in `projects/`. Each has its own README with goals, setup, the exact TODOs, and **starter prompts** participants can paste into Claude. The design intentionally connects everything:

> **One app, three lenses.** Everyone gets **PennyPilot** running (Day 2 + start of Day 3). Then each path extends the *same world*: SWE adds features, DS analyzes a related dataset, QA tests the app.

### 7.1 `common-expense-tracker` — "PennyPilot" (Day 2 + Day 3 morning)
A tiny **personal expense tracker**: **FastAPI** backend + **SQLite** + a minimal HTML/JS frontend, seeded from `data/transactions.csv`. It's *half-baked on purpose*: one endpoint works, several are left as clearly-marked `TODO`s. Participants use Plan mode + Claude to implement them, review the diffs, and run the app. **This is the project introduced in the second session, as planned.**

### 7.2 `swe-path` — Build features on PennyPilot (Day 3)
A half-baked feature spec + stub endpoints (`# TODO`) to extend the tracker: budgets per category, a monthly summary endpoint, and input validation. Participants scope with Plan mode, implement with Claude, and verify by running the app.

### 7.3 `ds-path` — Analyze & model a customers dataset (Day 3)
A half-baked **Jupyter notebook** + a deliberately messy `data/customers.csv` (300 rows, missing values, inconsistent labels). TODO cells walk from load → clean → EDA → a simple churn model with pandas / scikit-learn. Participants use Claude to write and explain each step.

### 7.4 `qa-path` — Test PennyPilot & hunt seeded bugs (Day 3)
A half-baked **pytest** suite (test files with `# TODO`s) plus a short "bug bounty" list of intentionally seeded defects in a copy of the app. Participants write tests with Claude, run them, and find/triage the bugs — the core QA-with-AI loop.

> Each path is genuinely "half-baked": enough scaffolding and instructions to follow successfully, with the interesting parts left for the participant + AI to complete.

---

## 8. Assessment & "interview story" (lightweight)

No exams. Success = a working artifact + the ability to narrate it. On Day 3, each participant should be able to answer, in 2 minutes:

1. **What did you build, and what was your role vs. the AI's?**
2. **Show me one prompt that didn't work and how you fixed it.**
3. **When did you *not* trust the AI, and what did you do instead?**

Mentors give quick verbal feedback during share-back. Optionally collect a one-paragraph "my AI workflow" write-up as a takeaway artifact.

---

## 9. Resources (in `resources/`)

- `SETUP.md` — environment setup + smoke test (do before Day 1).
- `prompt-cheatsheet.md` — the prompt structure + before/after examples + thinking-mode guide.
- `CLAUDE.md.template` — starter rules file to copy into any project.
- `pre-work-and-videos.md` — the golden videos + optional list (with space for live links).
- `facilitator-runbook.md` — minute-by-minute checklist, common failure modes, and fixes.

---

## 10. Notes, assumptions & things to confirm

- **Stack choice:** Python + FastAPI + pandas/pytest, because it's the common denominator across SWE/DS/QA and beginner-friendly. Swap if your cohort is JS-heavy.
- **Model availability:** assumes Claude Sonnet 4.6 and Opus 4.8 are selectable in Cursor on the accounts you provide. Confirm seat/billing before Day 1.
- **Timing:** built for ~3h/day. If you have full days, expand the Day 3 path work and add a second share-back.
- **Live links:** paste current video/setup URLs into `pre-work-and-videos.md` the week of.
