# IT Society Bootcamp — Week 5 (July 6–12, 2026): Gearing Up with Generative AI

A 2-day introductory bootcamp on using LLMs in your daily work (SWE · Data Science · QA).

|  |  |
| --- | --- |
| **Dates** | Mon July 6 & Thu July 9 (2 sessions) |
| **Format** | Online, facilitator-led |
| **Owner / Facilitators** | 2 senior engineers + path mentors (SWE / DS / QA) |

---

## **0. TL;DR for facilitators**

**Goal.** By the end of Day 2, every participant can:

1. Explain at a high level what an LLM is and isn't,
2. Prompt it well,
3. Drive a real coding / analysis / testing task inside an AI-native IDE, and
4. Talk confidently about their AI workflow in a job interview.

**The tools we standardize on.** Antigravity (IDE) + Claude as the model. Default daily model is Claude Sonnet 4.6; switch to Claude Opus 4.8 for hard planning, architecture, and debugging.

**The spine of the week.** One shared half-baked project — "PennyPilot," a personal expense tracker — that everyone gets running together, then each path extends through its own lens (SWE builds features, DS analyzes the data, QA tests it).

**The vibe.** Not an intense bootcamp. We go slowly, demo live, and let people follow along. Nobody should feel they need to be a strong coder already.

---

## **1. Who this week is for**

Participants are one of:

- New graduates entering tech,
- Professionals between jobs / looking for a new role,
- Career changers moving into SWE, Data Science, or QA.

What they share: they want to use AI (mainly LLMs) in their day-to-day work and, crucially, be able to talk about it in interviews — their workflow, how they prompt, where AI helps and where it doesn't.

**Assumed starting point:** comfortable with a computer, can install software, has seen a little code. We do *not* assume professional engineering experience.

---

## **2. Learning outcomes**

By the end of the week, a participant can:

1. Explain in plain language how an LLM works, what a token / context window is, and why models hallucinate.
2. Choose the right model and "mode" (normal vs. extended thinking) for a task.
3. Write, iterate, and improve prompts using a repeatable structure.
4. Use Antigravity + Claude day-to-day: chat, inline edits, Plan mode, agent runs, and a CLAUDE.md / rules file.
5. Complete a real task end-to-end in their specialization with AI assistance.
6. Articulate a personal "AI workflow" story for interviews.

---

## **3. The two models we use (and when)**

We standardize on Claude inside Antigravity.

**Claude Sonnet 4.6 — the default daily driver.** Use it for everyday coding, edits, explanations, tests, and quick Q&A. It's fast, strong, and cost-effective — the right default for 90% of work.

**Claude Opus 4.8 — bring it out for hard problems.** Use it for architecture and planning, tricky debugging, large refactors, and anything that calls for "think this through carefully." It has the highest reasoning quality but is slower and pricier, so use it deliberately.

**Extended thinking ("thinking mode").** Turn it on when the task needs multi-step reasoning — planning a change, debugging a confusing error, designing an approach. Leave it off for simple lookups and quick edits; it's slower and you don't need it. We teach this explicitly on Day 2.

**Why Antigravity?** It's an AI-native IDE that's friendly to beginners, works the same for SWE / DS / QA, and makes the AI workflow (chat, inline, Plan mode, rules files) visible and teachable. Everything we teach transfers to other tools (Claude Code, VS Code + Copilot, etc.).

---

## **4. Pre-work (assign 3–4 days before Day 1)**

Pre-work is light and required: two "golden" videos plus a setup checklist. Send it as an email / Slack message with the setup guide in resources/SETUP.md.

### **4.1 Golden videos (watch before Day 1)**

These are the canonical "watch this first" videos. Titles and creators are given so participants can find them on YouTube even if a link rots.

**Required:**

1. **Andrej Karpathy — "Intro to Large Language Models"** (~1 hr). The single best beginner explanation of what an LLM is.
2. **Andrej Karpathy — "Software Is Changing (Again)" / "Software in the era of AI"** (YC AI Startup School talk, ~40 min). A big-picture view of how AI reshapes software work — coined the "vibe coding" idea. Sets up Day 2.

**Optional / for the curious:**

- **Anthropic — "Prompt engineering" course / docs** (Anthropic Academy). A great primer for Day 1's prompt section.
- **A long-form podcast with an Anthropic leader** (e.g., Dario Amodei or a CTO / research interview on Lex Fridman or Dwarkesh). Good for the "where is the industry going" framing of the Day 1 panel — recommend it to those who want the panel context.

**Facilitator note:** confirm the exact current links the week before and paste them into the pre-work message. Don't rely on this doc for live URLs.

### **4.2 Setup checklist (must be done before Day 1)**

See resources/SETUP.md for step-by-step. In short:

- [ ]  Install Antigravity (antigravity.google).
- [ ]  Sign in and confirm Claude models are selectable (Sonnet 4.6 + Opus 4.8).
- [ ]  Install Python 3.11+ and Git.
- [ ]  Clone / download the bootcamp project pack (this folder).
- [ ]  Run the one "smoke test" command in SETUP.md and paste the output in the channel so we catch problems before Day 1.

---

## **5. Day-by-day plan**

Day 1 runs **90 minutes** (Mon July 6, 18:00–19:30 PDT). Day 2 runs **2 hours** (Thu July 9, 18:00–20:00 PDT). All times below are the real session clock in **Pacific (PDT)** — please convert to your own timezone. Keep energy light; favor live demos and "everyone try it now" moments over lecturing.

### **Day 1 — Mon July 6 · 18:00–19:30 PDT**

*AI Fundamentals & Prompt Engineering + Panel*

*Theme: What is this thing, and how do I talk to it well?*

**18:00–18:10 · Welcome & week map** Why this week, what they'll build, how the 2 days connect. Set the "not intense, follow along" tone.

**18:10–18:35 · LLM fundamentals (facilitator-led)** Plain-language mental model: prediction over tokens, context window, training vs. inference, why hallucinations happen, strengths vs. limits. Reference the Karpathy video everyone watched.

**18:35–19:05 · Prompt engineering intro (hands-on)** The anatomy of a good prompt; the iterate-and-improve loop; role / context / constraints / examples; when to use extended thinking. Live "bad prompt → good prompt" makeovers, then participants try on their own with the cheat sheet (resources/prompt-cheatsheet.md).

**19:05–19:27 · Panel: "How we actually use LLMs"** 2 senior engineers, moderated. How they use LLMs daily, how the industry is adopting them, how the SWE / DS / QA roles are changing, and where it's heading. (Full panel guide in section 6.)

**19:27–19:30 · Wrap + Day 2 preview** Tease the PennyPilot project and "vibe coding." Remind them no setup issues should remain.

*Day 1 takeaways:* a working mental model of LLMs, a repeatable prompting structure, and an inspiring, realistic picture of the profession.

### **Day 2 — Thu July 9 · 18:00–20:00 PDT**

*Hands-on Practice with AI Tools (common core → specialized paths)*

*Theme: Do real work in your role, with AI.*

The common session is built around **five "AI moves"** — different ways to use AI, not just "write my code." Full details + the planted-bug answer key: `projects/common-expense-tracker/README.md` and `_FACILITATOR_ANSWER_KEY.md`.

**18:00–18:07 · Recap & goals for today** Frame the day as *a day in a new codebase*: understand → build → test → debug, then go deep in your path.

**18:07–18:17 · Antigravity & CLAUDE.md quick-start (everyone follows)** A fast tour of the AI-native workflow: chat vs. inline edit vs. agent; selecting the model (Sonnet 4.6 default, Opus 4.8 for hard tasks); Plan mode; reading and accepting diffs; the extended-thinking toggle. Live-write a simple CLAUDE.md from resources/CLAUDE.md.template.

**18:17–18:29 · Move 0 — Understand the codebase (everyone)** Point AI at PennyPilot: summarize it + the tech stack, trace the request flow, draw the call flow (Mermaid), find the unfinished TODOs. Stress: **verify the summary against the real files** — AI can describe code that isn't there.

**18:29–19:00 · Moves 1 + 2 — Build each TODO, then test it with AI** For each TODO: build with Plan mode (Move 1), then have AI write & run a `pytest` test (Move 2). **TODO #3 (`/summary`) hides a gotcha** (income leaking into the per-category breakdown) that a good AI-written test catches — the payoff of "don't trust, verify." *(Answer key has the details.)*

**19:00–19:05 · Break**

**19:05–19:20 · Move 3 — Debug from a log (everyone)** Users report `GET /transactions/{id}` sometimes 500s. Participants get 60 seconds to find it by hand in `logs/pennypilot.log` (~680 noisy lines with decoy warnings/errors), fail, then hand the log to AI → root cause + file/line → fix (404) → reproduce → add a regression test.

**19:20–19:50 · Split into paths (mentor per path)** Participants open their path's starter project and work through it with AI. Mentors float between participants.

- **SWE** → projects/swe-path (build features on PennyPilot **+ Move 4: review a teammate's PR** in `swe-path/review/`)
- **Data Science** → projects/ds-path (clean + analyze + model the customers dataset)
- **QA** → projects/qa-path (write tests, find the seeded bugs)

**19:50–19:57 · Share-back / mini-demos** A few volunteers per path show what they built and how they prompted. This rehearses the interview story.

**19:57–20:00 · Close the week** Recap outcomes, point to "keep going" resources, collect feedback.

*Day 2 takeaways:* a finished, demoable artifact in their specialization, plus a spoken, interview-ready AI-workflow story.

---

## **6. Panel guide (Day 1) — "How we actually use LLMs"**

**Format:** ~22 min (fits the Day 1 panel slot). 2 senior engineers. Conversational, not slides. The moderator keeps it concrete ("show a real example") and grounded ("where does it fail you?").

**Warm-up (3 min)**

- Who are you, what do you build, and where does an LLM show up in your week?

**Daily workflow (7 min)**

- Walk us through the last real task where an LLM genuinely helped. What did you ask, and what did you *not* trust it with?
- What's in your prompt when it works well? What does a bad prompt look like?
- When do you reach for the "think harder" / bigger model vs. the fast one?

**Industry & how the roles are changing (6 min)**

- How is your team / company actually adopting these tools? What changed in the last year?
- For someone entering SWE / DS / QA today, what's different about the job vs. 3 years ago?
- What's overhyped, and what's underrated?

**The future (3 min)**

- Where do you think this goes for our three roles in the next 2–3 years? What stays human?
- What should a newcomer learn deeply anyway, AI or not?

**Advice for interviews (3 min)**

- If a candidate told you "here's how I use AI in my workflow," what would impress you — and what would be a red flag?

**Moderator tips:** keep answers concrete with real examples; cut off abstract speculation; pull in a couple of audience questions in the last 2–3 minutes.

---

## **7. The projects (half-baked, build-with-AI)**

All projects live in projects/. Each has its own README with goals, setup, the exact TODOs, and starter prompts participants can paste into Claude. The design intentionally connects everything:

**One app, three lenses.** Everyone gets PennyPilot running (Day 2). Then each path extends the same world: SWE adds features, DS analyzes a related dataset, QA tests the app.

### **7.1 common-expense-tracker — "PennyPilot"**

A tiny personal expense tracker: FastAPI backend + SQLite + a minimal HTML/JS frontend, seeded from data/transactions.csv. It's intentionally incomplete: some endpoints work, several are TODOs. But it's more than a fill-in-the-blanks exercise — the common session runs it through **five AI moves** (understand a new codebase → build → test your own change → debug a bug from a huge noisy log → review a teammate's PR). Two gotchas are planted (an income-leak in `/summary` that AI-written tests catch, and a buried 500 in the log) — see `_FACILITATOR_ANSWER_KEY.md`.

### **7.2 swe-path — Build features on PennyPilot**

A half-baked feature spec + stub endpoints (# TODO) to extend the tracker: budgets per category, a monthly summary endpoint, and input validation. Participants scope with Plan mode, implement with Claude, and verify by running the app. Also home to **Move 4 — review a teammate's PR** (`swe-path/review/summary_proposal.py`), a deliberately flawed `/summary` for practicing AI-assisted code review + human judgment.

### **7.3 ds-path — Analyze & model a customers dataset**

A half-baked Jupyter notebook + a deliberately messy data/customers.csv (300 rows, missing values, inconsistent labels). TODO cells walk from load → clean → EDA → a simple churn model with pandas / scikit-learn. Participants use Claude to write and explain each step.

### **7.4 qa-path — Test PennyPilot & hunt seeded bugs**

A half-baked pytest suite (test files with # TODOs) plus a "release-candidate" build of the app containing 3 intentionally seeded defects. Participants write tests with Claude, run them, and find / triage the bugs — the core QA-with-AI loop. (A facilitator answer key is included, kept out of participants' hands.)

Each path is genuinely "half-baked": enough scaffolding and instructions to follow successfully, with the interesting parts left for the participant + AI to complete.

---

## **8. Assessment & "interview story" (lightweight)**

No exams. Success = a working artifact + the ability to narrate it. On Day 2, each participant should be able to answer, in 2 minutes:

1. What did you build, and what was your role vs. the AI's?
2. Show me one prompt that didn't work and how you fixed it.
3. When did you *not* trust the AI, and what did you do instead?

Mentors give quick verbal feedback during share-back. Optionally, collect a one-paragraph "my AI workflow" write-up as a takeaway artifact.

---

## **9. Resources (in resources/)**

- **SETUP.md** — environment setup + smoke test (do before Day 1).
- **prompt-cheatsheet.md** — the prompt structure + before/after examples + thinking-mode guide.
- **CLAUDE.md.template** — starter rules file to copy into any project.
- **pre-work-and-videos.md** — the golden videos + optional list (with space for live links).
- **facilitator-runbook.md** — minute-by-minute checklist, common failure modes, and fixes.

---

## **10. Notes, assumptions & things to confirm**

- **Stack choice:** Python + FastAPI + pandas/pytest, because it's the common denominator across SWE / DS / QA and beginner-friendly. Swap if your cohort is JS-heavy.
- **Model availability:** assumes Claude Sonnet 4.6 and Opus 4.8 are selectable in Antigravity on the accounts you provide.
- **Live links:** paste current video / setup URLs into pre-work-and-videos.md the week of.

## **11. Schedule**

- **Day 1 — AI Fundamentals & Prompt Engineering + Panel:**
    
    *July 6, 2026 18:00 – 19:30 PDT. Erdem and Sukru*
    
- **Day 2 — Hands-on Practice with AI Tools (common core → specialized paths):**
    
    *July 9, 2026 18:00 – 20:00 PDT. Erdem, Mustafa, Samet*
    
    Common Expense Tracker for all paths ⇒ Samet 
    
    Breakout rooms:
    
    Erdem ⇒ QA
    
    Mustafa ⇒ DS
    
    Samet ⇒ SWE
    
    Link for the projects [https://github.com/osozero/it-society-bootcamp-ai-week/tree/main/projects](https://github.com/osozero/it-society-bootcamp-ai-week/tree/main/projects)