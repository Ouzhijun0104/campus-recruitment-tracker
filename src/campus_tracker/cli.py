from __future__ import annotations

import argparse
from datetime import date

from .core import due_soon, filter_jobs, load_jobs, rank_jobs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="campus-tracker", description=__doc__)
    parser.add_argument("file", help="JSON file with job postings")
    parser.add_argument("--major", default="", help="your major, e.g. 国际经济与贸易")
    parser.add_argument("--cities", default="", help="comma-separated city priority, e.g. 苏州,成都,重庆")
    parser.add_argument("--due-within", type=int, default=7, help="highlight deadlines within N days")
    args = parser.parse_args(argv)

    today = date.today()
    cities = [c.strip() for c in args.cities.split(",") if c.strip()]
    jobs = filter_jobs(load_jobs(args.file), major=args.major, today=today)
    jobs = rank_jobs(jobs, cities, today=today)

    print(f"{len(jobs)} open postings")
    for job in jobs:
        left = job.days_left(today)
        when = f"{left} days left" if left is not None else "no deadline"
        print(f"- [{job.city}] {job.company} · {job.title} ({when}) {job.url}")

    soon = due_soon(jobs, within_days=args.due_within, today=today)
    if soon:
        print(f"\nDue within {args.due_within} days:")
        for job in soon:
            print(f"! {job.company} · {job.title} — {job.deadline}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
