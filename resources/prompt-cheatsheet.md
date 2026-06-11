# Prompt Engineering Cheat Sheet

You don't need magic words. You need to give the model **enough context, a clear goal, and constraints** — then iterate.

## The 5-part prompt structure (R-C-T-C-F)
1. **Role / perspective** — "You are a senior Python developer reviewing my code."
2. **Context** — what you're doing, the relevant code/file, constraints, what you've tried.
3. **Task** — the one specific thing you want, stated clearly.
4. **Constraints** — must/never rules: language, style, length, "don't change the database schema."
5. **Format** — how you want the answer: "show a diff," "explain in 3 bullets first, then code."

> You won't always use all five. But when a prompt flops, it's usually missing one of them.

## Before → After

**❌ Weak:** "fix my code"

**✅ Strong:**
> You're helping a beginner. In `backend/main.py`, the `GET /transactions` endpoint returns an empty list even though `data/transactions.csv` has rows. Here's the function: \<paste\>. Explain in 2 bullets what's wrong, then show the corrected function. Don't change the database schema.

---

**❌ Weak:** "make a chart of the data"

**✅ Strong:**
> Using pandas + matplotlib on the dataframe `df` (columns: `category`, `amount`), write code to plot total spending per category as a horizontal bar chart, sorted descending. Add a title and axis labels. Briefly explain each line.

## The iterate-and-improve loop
1. Ask. 2. Read the result critically. 3. Tell it **what was wrong specifically** ("it used a deprecated function" / "I wanted SQLite, not Postgres"). 4. Repeat.
> The second and third prompts are where the quality comes from. Don't expect one-shot perfection.

## Normal vs. Extended Thinking ("thinking mode")
| Use **normal** when… | Turn on **extended thinking** when… |
|---|---|
| Quick edit, lookup, rename, simple explanation | Planning a multi-step change |
| You know roughly what you want | Debugging a confusing error |
| Speed matters | Designing an approach / weighing trade-offs |
| | Large refactor across files |

Rule of thumb: **fast model + normal mode by default; bigger model + thinking when you're stuck or designing.**

## Habits of good prompters
- **Give it the actual code/error**, don't describe it from memory.
- **Ask for a plan first** on anything non-trivial ("Outline your approach before writing code").
- **Make it explain its changes** — you stay the pilot.
- **Constrain it** ("smallest change that works," "don't add new dependencies").
- **Verify, always.** Run the code/tests. The model is confident even when wrong.
