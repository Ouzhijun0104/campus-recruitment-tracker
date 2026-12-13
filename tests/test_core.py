from datetime import date

from campus_tracker.core import due_soon, filter_jobs, major_matches, rank_jobs
from campus_tracker.models import Job

TODAY = date(2026, 12, 13)


def job(**kw):
    base = dict(company="Acme", title="Trainee", city="苏州")
    base.update(kw)
    return Job(**base)


def test_unrestricted_major_matches_everyone():
    assert major_matches(job(majors=[]), "国际经济与贸易")


def test_major_match_is_substring_friendly():
    assert major_matches(job(majors=["经济与贸易类"]), "经济与贸易")
    assert not major_matches(job(majors=["化工工艺"]), "国际经济与贸易")


def test_filter_drops_expired_and_wrong_major():
    jobs = [
        job(company="A", majors=["国际经济与贸易"], deadline=date(2026, 12, 20)),
        job(company="B", majors=["化工"], deadline=date(2026, 12, 20)),
        job(company="C", majors=[], deadline=date(2026, 12, 1)),
    ]
    kept = filter_jobs(jobs, major="国际经济与贸易", today=TODAY)
    assert [j.company for j in kept] == ["A"]


def test_rank_by_city_priority_then_deadline():
    jobs = [
        job(company="Chengdu", city="成都", deadline=date(2026, 12, 14)),
        job(company="SuzhouLate", city="苏州", deadline=date(2027, 1, 1)),
        job(company="SuzhouSoon", city="苏州", deadline=date(2026, 12, 15)),
    ]
    ranked = rank_jobs(jobs, ["苏州", "成都"], today=TODAY)
    assert [j.company for j in ranked] == ["SuzhouSoon", "SuzhouLate", "Chengdu"]


def test_due_soon_only_open_and_within_window():
    jobs = [
        job(company="Soon", deadline=date(2026, 12, 16)),
        job(company="Far", deadline=date(2027, 2, 1)),
        job(company="Applied", deadline=date(2026, 12, 14), status="applied"),
    ]
    assert [j.company for j in due_soon(jobs, 7, today=TODAY)] == ["Soon"]
