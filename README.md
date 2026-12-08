# FirstStep job feed

The Python package in `jobfeed/` cleans and searches the 325 fictional listings in `public/data/jobs.json`.

Install the application dependencies with `python -m pip install -r requirements.txt`. Install pytest if needed with `python -m pip install pytest`, then run `python -m pytest -q`.

Start the FastAPI app locally with `python -m jobfeed.api`, then open `http://localhost:8000`. The app serves the frontend at `/`, its jobs data at `/data/jobs.json`, and the JSON endpoint at `/jobs`. Search endpoint example: `http://localhost:8000/jobs?city=Pune&q=analyst`. The API accepts `fresher_only=false` to include all experience levels. Interactive API documentation is available at `/docs`.

## Deploy to Vercel

The root `app.py` exports the FastAPI app as Vercel's Python entrypoint. Static frontend files live in `public/` and are served by Vercel at their matching URL paths; the FastAPI routes serve those same files during local development. Connect the repository to Vercel with the project root set to this directory and deploy without a custom build command. Vercel detects FastAPI from `requirements.txt`; the homepage, `/data/jobs.json`, and `/jobs` are available on the same deployment.
