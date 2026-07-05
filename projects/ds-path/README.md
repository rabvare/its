# 📊 Data Science Path — Customer Churn Analysis (half-baked)

Play **data scientist**: take a messy customer dataset and go from raw CSV to a working churn model,
with Claude as your pair. You'll work in the notebook `churn_analysis.ipynb`.

> The loop we practice: **load → clean → explore → model → sanity-check**, asking AI to write *and explain* each step — then verifying the output yourself.

## Setup
From inside this folder (`ds-path`):
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Then open `churn_analysis.ipynb` **in Antigravity** (it opens notebooks). Select the `.venv` Python as the kernel and run the first cell.

## The dataset — `data/customers.csv` (300 rows)
| column | meaning |
|---|---|
| `customer_id` | unique id |
| `age` | customer age |
| `city` | city (⚠️ messy: inconsistent casing/whitespace) |
| `plan` | `free` / `plus` / `premium` (⚠️ messy casing) |
| `tenure_months` | months as a customer |
| `monthly_income` | ⚠️ has missing values |
| `monthly_spend` | average monthly spend |
| `transactions_per_month` | activity level |
| `churned` | **target**: 1 = left, 0 = stayed |

It's deliberately messy so you get real cleaning practice.

## What you'll do (TODOs are in the notebook)
1. **Clean** — fix `city`/`plan` inconsistencies, handle missing `monthly_income`.
2. **Explore** — churn rate overall and by plan/city; how tenure & spend relate to churn; at least one chart.
3. **Model** — a simple LogisticRegression/RandomForest to predict `churned`; report accuracy + classification report.
4. **Reflect** — what drives churn, where AI helped, where you had to check its work.

Each notebook cell has a **starter prompt** to paste into Claude.

## Driving it well
- Ask Claude to **explain each line** the first time it uses something new (pandas/scikit-learn).
- Use **Plan mode / Opus 4.8** when designing the modeling step.
- **Sanity-check numbers:** the data has class imbalance (~16% churn) — ask Claude what that means for "accuracy."

## Definition of done
- Notebook runs top to bottom without errors.
- You have a cleaned dataframe, at least one EDA chart, and a model with a reported metric.
- You can explain your findings and your AI workflow out loud (your interview story).

## Files
```
churn_analysis.ipynb   ← your half-baked notebook (the TODOs live here)
data/customers.csv     ← the messy dataset
requirements.txt
CLAUDE.md
```
