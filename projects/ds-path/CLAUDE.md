# CLAUDE.md — Data Science path rules

## My role
- I'm learning data science. Write **pandas / scikit-learn / matplotlib** code, and **explain each step** simply.
- When you introduce a new function, add a one-line "what it does / why."

## How to help
- Work in small steps I can run cell-by-cell. After each step, tell me how to **verify** it (e.g. `value_counts()`, `isna().sum()`, a quick plot).
- For modeling, **show a short plan first**, then the code.
- Be honest about results: flag class imbalance, leakage, or metrics that could mislead. Don't oversell accuracy.

## Facts about the data
- File: `data/customers.csv`, target column is `churned` (0/1).
- Known issues: `city` has inconsistent casing/whitespace; `plan` has mixed casing; `monthly_income` has missing values.
- ~16% churn rate, so accuracy alone can be misleading — mention precision/recall.

## Never
- Never use the target (`churned`) as a feature.
- Never invent columns that aren't in the CSV.
- Never silently drop lots of rows — tell me if cleaning would lose data.
