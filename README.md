# FirstStep job feed

The Python package in `jobfeed/` cleans and searches the 325 fictional listings in `data/jobs.json`.

Install pytest if needed with `python -m pip install pytest`, then run `python -m pytest -q`.

Start the JSON API and local static frontend with `python -m jobfeed.api`, then open `http://localhost:8000`. Search endpoint example: `http://localhost:8000/jobs?city=Pune&q=analyst`. The API accepts `fresher_only=false` to include all experience levels.

The static frontend is `index.html` and loads `data/jobs.json`; deploy both it and the `data/` folder to a static host. The Python API runs separately on a Python-capable host.
