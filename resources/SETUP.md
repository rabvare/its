# Pre-Work Setup (do this BEFORE Day 1)

Should take ~20–30 minutes. If you get stuck, post the error in the channel — we'd rather fix it before Day 1 than during it.

## 1. Install Antigravity (our IDE)
- Download from **https://antigravity.google** and install.
- Open it, create/sign in to an account.
- Open **Settings → Models** and confirm you can select **Claude Sonnet 4.6** and **Claude Opus 4.8**.
  - If you don't see them, tell a facilitator — you may need to be added to the bootcamp's billing/seat.

## 2. Install Python 3.11+ and Git
- **Python:** https://www.python.org/downloads/ (3.11 or newer). On macOS you can also use `brew install python`.
- **Git:** https://git-scm.com/downloads (macOS: `brew install git`).

Verify in a terminal:
```bash
python3 --version   # should print 3.11 or higher
git --version
```

## 3. Get the bootcamp project pack
Clone the repo (everything for the week lives here):

```bash
git clone https://github.com/osozero/it-society-bootcamp-ai-week.git
cd it-society-bootcamp-ai-week
```

Open this folder in Antigravity (**File → Open Folder**).

## 4. Smoke test (proves your environment works)
Open a terminal **inside** `projects/common-expense-tracker` and run:

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
python3 -m uvicorn backend.main:app --reload
```

Then open **http://127.0.0.1:8000/docs** in your browser. You should see an interactive API page.
Stop the server with **Ctrl+C**.

✅ **Paste a screenshot of the `/docs` page (or any error) into the channel.** That's how we confirm you're ready.

## 5. Watch the two golden videos
See `pre-work-and-videos.md`. ~1.5 hours total. Required before Day 1.
