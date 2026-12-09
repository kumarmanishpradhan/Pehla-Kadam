"""FastAPI application for the job feed and its frontend."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from jobfeed.feed import DEFAULT_DATA_PATH, load, search

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_ROOT = PROJECT_ROOT / "public"

app = FastAPI(title="Pehla Kadam Job Feed")


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True,
):
    return search(
        load(),
        city=city,
        role_contains=q,
        fresher_only=fresher_only,
    )


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(PUBLIC_ROOT / "index.html")


@app.get("/data/jobs.json", include_in_schema=False)
def jobs_data():
    return FileResponse(DEFAULT_DATA_PATH)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("jobfeed.api:app", host="0.0.0.0", port=8000)
