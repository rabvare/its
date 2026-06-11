# IT Society Bootcamp — Week 5: Gearing up with Generative AI 🤖

A **3-day introductory week** teaching new grads, job-seekers, and career-changers (aiming for
**SWE / Data Science / QA**) how to use **LLMs in their daily work** — and how to talk about it in interviews.

**Tools we standardize on:** **Cursor** (IDE) + **Claude** (default **Sonnet 4.6**, **Opus 4.8** for hard tasks).
**Vibe:** light and hands-on, facilitator-led. Not an intense bootcamp.

---

## 📑 Start here
1. **`Teaching-Plan.md`** — the full week plan (audience, outcomes, day-by-day schedule, panel guide). *This is the master document.*
2. **`resources/`** — everything you hand to participants and facilitators.
3. **`projects/`** — the half-baked, build-with-AI projects.

## 🗓️ The week at a glance
| Day | Theme | What happens |
|---|---|---|
| **Day 1** | AI Fundamentals & Prompt Engineering | How LLMs work, prompting, **+ a panel** with 2 senior engineers |
| **Day 2** | Vibe Coding | Cursor + Claude deep dive, Plan mode, CLAUDE.md, start the shared project |
| **Day 3** | Hands-on with AI Tools | Finish the shared project, then split into **SWE / DS / QA** paths |

## 🧩 The projects — *one app, three lenses*
Everyone gets **PennyPilot** (an expense tracker) running, then extends it in their specialty.

| Folder | For | What you do |
|---|---|---|
| `projects/common-expense-tracker` | **Everyone** (Day 2–3) | Get the FastAPI app running; finish its `# TODO` endpoints with AI |
| `projects/swe-path` | **SWE** | Add real features: budgets, monthly summary, validation |
| `projects/ds-path` | **Data Science** | Clean + explore + model a churn dataset in a Jupyter notebook |
| `projects/qa-path` | **QA** | Write pytest tests for a buggy build and **find the seeded bugs** |

Each project folder has its own `README.md` (goals, setup, TODOs, **starter prompts**) and a `CLAUDE.md`.

## 📚 Resources
| File | What it's for |
|---|---|
| `resources/SETUP.md` | Pre-Day-1 environment setup + smoke test |
| `resources/pre-work-and-videos.md` | The two **golden videos** to watch first (+ optional list) |
| `resources/prompt-cheatsheet.md` | The prompt structure, before/after examples, thinking-mode guide |
| `resources/CLAUDE.md.template` | Starter rules file to drop into any project |
| `resources/facilitator-runbook.md` | Minute-by-minute facilitator checklist + fixes |

## ✅ Pre-work for participants (before Day 1)
1. Watch the 2 golden videos (`resources/pre-work-and-videos.md`).
2. Do the setup + smoke test (`resources/SETUP.md`) and post your screenshot in the channel.

> **Facilitators:** read `Teaching-Plan.md` end-to-end, then `resources/facilitator-runbook.md`.
> The QA answer key (spoilers) is in `projects/qa-path/_FACILITATOR_ANSWER_KEY.md` — don't share it with participants.

---
*All projects were tested on Python 3.11+ and run as described. Confirm live video links and Claude model access before Day 1.*
