# FirstStep job feed

The Python package in `jobfeed/` cleans and searches the 325 fictional listings in `data/jobs.json`.

Install the application dependencies with `python -m pip install -r requirements.txt`. Install pytest if needed with `python -m pip install pytest`, then run `python -m pytest -q`.

Start the FastAPI app locally with `python -m jobfeed.api`. Search endpoint example: `http://localhost:8000/jobs?city=Pune&q=analyst`. The API accepts `fresher_only=false` to include all experience levels. Interactive API documentation is available at `/docs`.

## Deploy to Vercel

The root `app.py` exports the FastAPI app as Vercel's Python entrypoint. The project is API-only: Vercel serves the JSON API and `/docs`; there is no frontend. Connect the repository to Vercel with the project root set to this directory and no custom build command.
