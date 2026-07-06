# IT Society Bootcamp — Week 5 (July 6–12, 2026): Gearing Up with Generative AI

A 2-day introductory bootcamp on using LLMs in your daily work (SWE · Data Science · QA).

| **Dates** | Mon July 6 & Thu July 9 (2 sessions) |
| --- | --- |
| **Format** | Online, facilitator-led |
| **Facilitators** | 2 senior engineers + path mentors (SWE / DS / QA) |

---

## **What to expect**

This isn't an intense bootcamp. We go slowly, demo everything live, and you follow along — you don't need to be a strong coder already.

The tools we use are **Antigravity** (an AI-native code editor) with **Claude** as the model (more on which model when, in section 3).

The week is built around one shared project — **"PennyPilot,"** a small personal expense tracker. Everyone gets it running together, then each path extends the same app through its own lens: SWE builds features, Data Science analyzes the data, QA tests it.

Everything we use during the week — projects, setup guide, and resources — lives in one repo:
**https://github.com/osozero/it-society-bootcamp-ai-week** (clone it as part of pre-work; see section 4).

---

## **1. Who this is for**

This week is for you if you're one of:

- A new graduate entering tech,
- A professional between jobs or looking for a new role,
- A career changer moving into SWE, Data Science, or QA.

What you have in common: you want to use AI (mainly LLMs) in your day-to-day work and — just as important — be able to talk about it in interviews: your workflow, how you prompt, and where AI helps and where it doesn't.

**Assumed starting point:** you're comfortable with a computer, can install software, and have seen a little code. We do *not* assume professional engineering experience.

---

## **2. What you'll be able to do by the end**

By the end of Day 2, you'll be able to:

1. Explain in plain language how an LLM works, what a token / context window is, and why models hallucinate.
2. Choose the right model and "mode" (normal vs. extended thinking) for a task.
3. Write, iterate, and improve prompts using a repeatable structure.
4. Use Antigravity + Claude day-to-day: chat, inline edits, Plan mode, agent runs, and a CLAUDE.md / rules file.
5. Complete a real task end-to-end in your specialization with AI assistance.
6. Tell a personal "AI workflow" story for interviews.

---

## **3. The two models we use (and when)**

We use Claude inside Antigravity.

**Claude Sonnet 4.6 — the default daily driver.** Use it for everyday coding, edits, explanations, tests, and quick Q&A. It's fast, strong, and cost-effective — the right default for 90% of your work.

**Claude Opus 4.8 — bring it out for hard problems.** Use it for architecture and planning, tricky debugging, large refactors, and anything that calls for "think this through carefully." It has the highest reasoning quality but is slower, so use it deliberately.

**Extended thinking ("thinking mode").** Turn it on when a task needs multi-step reasoning — planning a change, debugging a confusing error, designing an approach. Leave it off for simple lookups and quick edits, where it just slows you down. We'll cover this hands-on on Day 1.

**Why Antigravity?** It's an AI-native editor that's friendly to beginners, works the same for SWE / DS / QA, and makes the AI workflow (chat, inline edits, Plan mode, rules files) visible and easy to learn. Everything you learn transfers to other tools (Claude Code, VS Code + Copilot, etc.).

---

## **4. Pre-work (complete before Day 1)**

Pre-work is light and required: two "golden" videos plus a setup checklist. You'll get the exact links and the setup guide (resources/SETUP.md) by email / Slack before the week starts.

### **4.1 Golden videos (watch before Day 1)**

These are the "watch this first" videos. Titles and creators are listed so you can find them on YouTube even if a link breaks.

**Required:**

1. **Andrej Karpathy — "Intro to Large Language Models"** (~1 hr). The single best beginner explanation of what an LLM is.
2. **Andrej Karpathy — "Software Is Changing (Again)" / "Software in the era of AI"** (YC AI Startup School talk, ~40 min). A big-picture view of how AI reshapes software work — where the "vibe coding" idea comes from. Sets up Day 2.

**Optional / for the curious:**

- **Anthropic — "Prompt engineering" course / docs** (Anthropic Academy). A great primer for the Day 1 prompt section.
- **A long-form podcast with an Anthropic leader** (e.g., Dario Amodei, or a research interview on Lex Fridman or Dwarkesh). Good background for the "where is the industry going" framing of the Day 1 panel.

### **4.2 Setup checklist (must be done before Day 1)**

See resources/SETUP.md for step-by-step. In short:

- [ ]  Install Antigravity (antigravity.google).
- [ ]  Sign in and confirm Claude models are selectable (Sonnet 4.6 + Opus 4.8).
- [ ]  Install Python 3.11+ and Git.
- [ ]  Clone the bootcamp repo: `git clone https://github.com/osozero/it-society-bootcamp-ai-week.git`
- [ ]  Run the one "smoke test" command in SETUP.md and paste the output in the channel, so we catch any problems before Day 1.

---

## **5. Day-by-day plan**

Day 1 runs **90 minutes** (Mon July 6, 18:00–19:30 PDT). Day 2 runs **2 hours** (Thu July 9, 18:00–20:00 PDT). All times are **Pacific (PDT)** — please convert to your own timezone. Sessions are relaxed and demo-heavy; expect to follow along live.

### **Day 1 — Mon July 6 · 18:00–19:30 PDT**

*AI Fundamentals & Prompt Engineering + Panel*

*Theme: What is this thing, and how do I talk to it well?*

**18:00–18:10 · Welcome & week map** Why this week, what you'll build, and how the 2 days connect.

**18:10–18:35 · LLM fundamentals** A plain-language mental model: prediction over tokens, context window, training vs. inference, why hallucinations happen, and strengths vs. limits. Builds on the Karpathy video.

**18:35–19:05 · Prompt engineering intro (hands-on)** The anatomy of a good prompt; the iterate-and-improve loop; role / context / constraints / examples; when to use extended thinking. We'll do live "bad prompt → good prompt" makeovers, then you'll try your own with the cheat sheet (resources/prompt-cheatsheet.md).

**19:05–19:27 · Panel: "How we actually use LLMs"** Two senior engineers talk through how they use LLMs daily, how the industry is adopting them, how the SWE / DS / QA roles are changing, and where it's heading.

**19:27–19:30 · Wrap + Day 2 preview** A preview of the PennyPilot project and "vibe coding." Make sure any setup issues are resolved before Day 2.

*Day 1 takeaways:* a working mental model of LLMs, a repeatable prompting structure, and a realistic picture of the profession.

### **Day 2 — Thu July 9 · 18:00–20:00 PDT**

*Hands-on Practice with AI Tools (common core → specialized paths)*

*Theme: Do real work in your role, with AI.*

**18:00–18:10 · Recap & goals for today** Everyone finishes the shared core, then goes deep in their path.

**18:10–18:45 · Finish the common core (together)** Complete the remaining must-have PennyPilot TODOs so everyone has a working baseline app.

**18:45–18:50 · Break**

**18:50–19:40 · Split into paths** You'll open your path's starter project and work through it with AI. Mentors float between participants to help.

- **SWE** → projects/swe-path (build new features on PennyPilot)
- **Data Science** → projects/ds-path (clean + analyze + model the customers dataset)
- **QA** → projects/qa-path (write tests, find the seeded bugs)

**19:40–19:55 · Share-back / mini-demos** A few volunteers per path show what they built and how they prompted. This is good practice for the interview story.

**19:55–20:00 · Close the week** Recap, "keep going" resources, and feedback.

*Day 2 takeaways:* a finished, demoable project in your specialization, plus a spoken, interview-ready AI-workflow story.

---

## **6. The projects (build-with-AI)**

All projects live in projects/. Each has its own README with goals, setup, the exact TODOs, and starter prompts you can paste into Claude.

**One app, three lenses.** Everyone gets PennyPilot running on Day 2. Then each path extends the same world: SWE adds features, Data Science analyzes a related dataset, QA tests the app.

### **6.1 common-expense-tracker — "PennyPilot"**

A tiny personal expense tracker: FastAPI backend + SQLite + a minimal HTML/JS frontend, seeded from data/transactions.csv. It's intentionally incomplete: one endpoint works, several are left as clearly marked TODOs. You'll use Plan mode + Claude to implement them, review the diffs, and run the app. It's introduced and built on Day 2.

### **6.2 swe-path — Build features on PennyPilot**

A feature spec + stub endpoints (# TODO) to extend the tracker: budgets per category, a monthly summary endpoint, and input validation. You'll scope with Plan mode, implement with Claude, and verify by running the app.

### **6.3 ds-path — Analyze & model a customers dataset**

A starter Jupyter notebook + a deliberately messy data/customers.csv (300 rows, missing values, inconsistent labels). TODO cells walk you from load → clean → EDA → a simple churn model with pandas / scikit-learn. You'll use Claude to write and explain each step.

### **6.4 qa-path — Test PennyPilot & hunt seeded bugs**

A starter pytest suite (test files with # TODOs) plus a "release-candidate" build of the app containing 3 intentionally seeded defects. You'll write tests with Claude, run them, and find / triage the bugs — the core QA-with-AI loop.

Each project is intentionally incomplete: enough scaffolding and instructions to follow along successfully, with the interesting parts left for you + AI to complete.

---

## **7. How you'll show what you learned (lightweight)**

No exams. Success = a working project + the ability to talk about it. By the end of Day 2, you should be able to answer, in about 2 minutes:

1. What did you build, and what was your role vs. the AI's?
2. Show one prompt that didn't work and how you fixed it.
3. When did you *not* trust the AI, and what did you do instead?

Mentors will give you quick feedback during share-back. Optionally, write a one-paragraph "my AI workflow" summary to keep as a takeaway.

---

## **8. Resources (in resources/)**

- **SETUP.md** — environment setup + smoke test (do before Day 1).
- **prompt-cheatsheet.md** — the prompt structure + before/after examples + thinking-mode guide.
- **CLAUDE.md.template** — a starter rules file to copy into any project.
- **pre-work-and-videos.md** — the golden videos + optional list (with the live links).

---

## **9. Schedule**

- **Day 1 — AI Fundamentals & Prompt Engineering + Panel**

    *Mon July 6, 2026 · 18:00 – 19:30 PDT · Erdem and Sukru*

- **Day 2 — Hands-on Practice with AI Tools (common core → specialized paths)**

    *Thu July 9, 2026 · 18:00 – 20:00 PDT · Erdem, Mustafa, Samet*

    Common Expense Tracker for all paths ⇒ Samet

    Breakout rooms:

    - Erdem ⇒ QA
    - Mustafa ⇒ DS
    - Samet ⇒ SWE

    Projects: [https://github.com/osozero/it-society-bootcamp-ai-week/tree/main/projects](https://github.com/osozero/it-society-bootcamp-ai-week/tree/main/projects)
