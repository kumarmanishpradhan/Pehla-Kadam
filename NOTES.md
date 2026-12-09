# Pehla Kadam Job Feed API

## Current implementation
- FastAPI backend serves job listings from `data/jobs.json`.
- In `jobfeed/feed.py`, experience ranges use their lowest number (0–1 years, or Fresher/Intern, qualifies); city aliases/case are normalized and duplicates are keyed by company, title, and city.
- The `search()` function in `jobfeed/feed.py` filters by city, case-insensitive role-title substring (`q`), and `fresher_only`, then sorts newest first.
- `GET /jobs` exposes these filters; `/docs` provides interactive API docs. Vercel loads the app from root `app.py`; there is no frontend.

## Start locally
Install dependencies with `python -m pip install -r requirements.txt`, then run `python -m jobfeed.api`. Explore at `http://localhost:8000/docs` or try `/jobs?city=Pune&q=analyst`.
