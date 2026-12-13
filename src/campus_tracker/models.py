from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class Job:
    company: str
    title: str
    city: str
    majors: list[str] = field(default_factory=list)
    deadline: date | None = None
    url: str = ""
    status: str = "open"  # open | applied | skipped | expired

    @classmethod
    def from_dict(cls, raw: dict) -> "Job":
        deadline = raw.get("deadline")
        return cls(
            company=raw["company"],
            title=raw["title"],
            city=raw.get("city", ""),
            majors=list(raw.get("majors", [])),
            deadline=date.fromisoformat(deadline) if deadline else None,
            url=raw.get("url", ""),
            status=raw.get("status", "open"),
        )

    def days_left(self, today: date) -> int | None:
        if self.deadline is None:
            return None
        return (self.deadline - today).days

    def is_expired(self, today: date) -> bool:
        left = self.days_left(today)
        return left is not None and left < 0
