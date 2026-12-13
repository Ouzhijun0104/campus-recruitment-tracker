# campus-recruitment-tracker

A small, dependency-free Python tool for final-year students tracking campus
recruitment （校招） postings. I built it during my own 2027 campus-recruitment
season, when I was following 50+ employers across several cities and kept
losing track of which postings accepted my major and which deadlines were
about to close.

## What it does

- **Major matching** — keep only postings that accept your major
  (postings with no major restriction match everyone).
- **City-priority ranking** — sort by your preferred cities first
  (for me: 苏州 > 四川 > 重庆）, then by nearest deadline.
- **Deadline alerts** — list open postings closing within the next N days.
- **Expiry filtering** — expired postings drop out automatically.

## Usage

```bash
PYTHONPATH=src python3 -m campus_tracker.cli examples/jobs.json \
  --major 国际经济与贸易 --cities 苏州,成都,重庆 --due-within 7
```

Input is a JSON list; see `examples/jobs.json` for the format
(`company`, `title`, `city`, `majors`, `deadline`, `url`, `status`).

## Development

```bash
PYTHONPATH=src python3 -m pytest tests/
```

## Roadmap

- CSV import/export for spreadsheet-based job lists
- Per-posting application status history (applied / assessment / interview)
- A daily digest mode suitable for cron + chat-bot delivery

## License

MIT
