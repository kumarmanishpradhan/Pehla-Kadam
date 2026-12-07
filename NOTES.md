Fixed city aliases to match regardless of case, parsed the lowest experience number, and made duplicate detection case-insensitive.
Added `search()` with city/role filters, fresher filtering, normalized cities, and newest-first ordering.
Added a standard-library HTTP endpoint at `/jobs` and a mobile-first static page with city and role filters.
The static page reads `data/jobs.json`, so it can be deployed independently; the API requires a Python host.
No existing tests or project data were changed.
