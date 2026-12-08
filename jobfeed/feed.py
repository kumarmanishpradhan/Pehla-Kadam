"""Tiny job feed for freshers. Read the public jobs data, clean it, and filter it."""
import json
import re
from pathlib import Path

DEFAULT_DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "public"
    / "data"
    / "jobs.json"
)

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path=None):
    if path is None:
        path = DEFAULT_DATA_PATH
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            normalize_city(j["city"]).casefold(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs and return the newest matching posts first."""
    filtered = dedupe(jobs)
    if fresher_only:
        filtered = [job for job in filtered if is_fresher(job)]
    if city:
        city_key = normalize_city(city).casefold()
        filtered = [
            job
            for job in filtered
            if normalize_city(job["city"]).casefold() == city_key
        ]
    if role_contains:
        role_key = role_contains.strip().casefold()
        filtered = [
            job for job in filtered if role_key in job["title"].casefold()
        ]

    return sorted(
        (dict(job, city=normalize_city(job["city"])) for job in filtered),
        key=lambda job: job.get("posted_on", ""),
        reverse=True,
    )
