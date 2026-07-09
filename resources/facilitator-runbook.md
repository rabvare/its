# Facilitator Runbook

Keep it light. Demo more than you lecture. Let silences happen while people try things.

## Before Day 1
- [ ] Confirm Claude **Sonnet 4.6** + **Opus 4.8** are selectable on every participant's Antigravity (check the channel for everyone's smoke-test screenshot).
- [ ] Paste live video/setup links into `pre-work-and-videos.md`.
- [ ] Confirm the 2 panelists + moderator; share the panel guide (Teaching-Plan §6) with them.
- [ ] Pre-run every project's setup yourself on a clean machine.

## Per-day setup
- [ ] Big screen mirrors *your* Antigravity. Increase font size (Cmd/Ctrl + `=`).
- [ ] Have the project pack open and a fresh terminal ready.
- [ ] Keep `prompt-cheatsheet.md` and `CLAUDE.md.template` open in tabs to reference live.

## Live-demo discipline (so people can follow)
- Narrate the *prompt*, not just the result: "Notice I gave it the error text and asked for a plan first."
- Always **review the diff out loud** before accepting. Model the "you're the pilot" mindset.
- When the model is wrong (it will be), don't hide it — debug it live. That's the most valuable moment.

## Common failure modes & fixes
| Symptom | Fix |
|---|---|
| `uvicorn: command not found` | Virtualenv not activated. `source .venv/bin/activate` then reinstall reqs. |
| `/docs` page blank / connection refused | Server not running, or wrong folder. Run from `common-expense-tracker/`. |
| Claude models greyed out in Antigravity | Account/billing seat issue — fix before the session, not during. |
| Participant overwhelmed by a huge AI diff | Teach "smallest change" + Plan mode; revert and ask again with tighter constraints. |
| Notebook kernel errors (DS path) | `pip install -r requirements.txt` in the ds-path venv; select the right kernel in Antigravity. |
| macOS: `Symbol not found: _XML_...` / `pyexpat` crash on `venv` or `pip` | Broken Homebrew Python ↔ libexpat (often after `brew upgrade`). `brew reinstall expat python@3.13`, **or** install Python 3.12 from python.org; then `rm -rf .venv && python3 -m venv .venv` and reinstall. If still broken, prefix the venv/pip/uvicorn commands with `DYLD_LIBRARY_PATH=/opt/homebrew/opt/expat/lib`. Or have them paste the error into Claude and follow `SETUP.md → Troubleshooting`. Full steps there. |

## Day 2 path mentoring
- One mentor per path (SWE / DS / QA), floating.
- Nudge people to **ask the model to explain** rather than blindly accept.
- Save the last 25 min for share-back — protect it; it's where the interview story gets rehearsed.

## Pacing reminders
- This is **not** an intense bootcamp. If a block runs long, cut scope, not breaks.
- Every participant should leave Day 2 with *something that runs* in their path. Prioritize that over "finishing all TODOs."
