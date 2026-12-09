"""FastAPI application exposing the job search API."""
from fastapi import FastAPI

from jobfeed.feed import load, search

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


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("jobfeed.api:app", host="0.0.0.0", port=8000)
