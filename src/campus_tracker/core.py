from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from .models import Job


def load_jobs(path: str | Path) -> list[Job]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [Job.from_dict(item) for item in data]


def major_matches(job: Job, major: str) -> bool:
    """True when the posting accepts the major (empty list = unrestricted)."""
    if not job.majors:
        return True
    return any(major in m or m in major for m in job.majors)


def filter_jobs(
    jobs: list[Job],
    *,
    major: str = "",
    cities: list[str] | None = None,
    today: date | None = None,
    include_expired: bool = False,
) -> list[Job]:
    today = today or date.today()
    result = []
    for job in jobs:
        if major and not major_matches(job, major):
            continue
        if cities and job.city not in cities:
            continue
        if not include_expired and job.is_expired(today):
            continue
        result.append(job)
    return result


def rank_jobs(jobs: list[Job], city_priority: list[str], today: date | None = None) -> list[Job]:
    """Sort by city priority first, then by nearest deadline."""
    today = today or date.today()

    def key(job: Job):
        city_rank = city_priority.index(job.city) if job.city in city_priority else len(city_priority)
        left = job.days_left(today)
        return (city_rank, left if left is not None else 10_000)

    return sorted(jobs, key=key)


def due_soon(jobs: list[Job], within_days: int = 7, today: date | None = None) -> list[Job]:
    today = today or date.today()
    soon = [
        job
        for job in jobs
        if job.status == "open"
        and (left := job.days_left(today)) is not None
        and 0 <= left <= within_days
    ]
    return sorted(soon, key=lambda j: j.days_left(today))
