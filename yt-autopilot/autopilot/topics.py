"""Topic queue stored in topics.csv (topic, angle, status, output)."""
import csv

from .config import S

FIELDS = ["topic", "angle", "status", "output"]


def load():
    if not S.TOPICS_CSV.exists():
        return []
    with open(S.TOPICS_CSV, newline="", encoding="utf-8") as fh:
        return [{k: (row.get(k) or "") for k in FIELDS} for row in csv.DictReader(fh)]


def save(rows):
    S.TOPICS_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(S.TOPICS_CSV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def pending(rows=None):
    return [r for r in (rows if rows is not None else load()) if r["status"] in ("", "pending")]


def add(items):
    rows = load()
    have = {r["topic"].lower() for r in rows}
    for it in items:
        if it["topic"].lower() not in have:
            rows.append({"topic": it["topic"], "angle": it.get("angle", ""), "status": "pending", "output": ""})
    save(rows)
    return rows


def mark(topic, status, output=""):
    rows = load()
    for r in rows:
        if r["topic"] == topic:
            r["status"], r["output"] = status, output
    save(rows)
