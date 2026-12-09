Fixed city aliases to match regardless of case, parsed the lowest experience number, and made duplicate detection case-insensitive.
Added `search()` with city/role filters, fresher filtering, normalized cities, and newest-first ordering.
Exposed the search as a FastAPI `GET /jobs` endpoint and kept the listings in `data/jobs.json`.
Removed frontend files and static-file routes so this project now serves only the API and its documentation.
