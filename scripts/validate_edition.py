#!/usr/bin/env python3
"""Check edition records offline. This is not a fact-checker or browser test."""
from __future__ import annotations

import argparse
from datetime import date, datetime
import json
import math
from pathlib import Path
import re
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

STORY_STATES = {"confirmed", "reported", "alleged", "proposed", "forecast", "viewpoint", "image_selection"}
DATA_KINDS = {"observed", "reported", "estimate", "forecast", "plan", "lower_bound"}
GAMMA_STATES = {"not_started", "pending", "completed", "failed"}
REVIEW_STATES = {"draft", "needs_changes", "passed"}


def iso_date(value: object) -> date:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("must be YYYY-MM-DD")
    return date.fromisoformat(value)


def instant(value: object) -> datetime:
    if not isinstance(value, str) or "T" not in value:
        raise ValueError("must be an ISO timestamp with timezone")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("must include a timezone offset or Z")
    return parsed


def date_or_instant(value: object) -> date | datetime:
    return instant(value) if isinstance(value, str) and "T" in value else iso_date(value)


def web_url(value: object) -> bool:
    if not isinstance(value, str) or any(c.isspace() for c in value):
        return False
    try:
        parts = urlsplit(value)
        return bool(parts.scheme in {"http", "https"} and parts.hostname and not parts.username and not parts.password)
    except ValueError:
        return False


def validate(record: object, ready: bool = False) -> list[str]:
    """Enforce the essential schema contract and cross-field constraints."""
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["edition must be a JSON object"]

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    def parse(label: str, value: object, parser):
        try:
            return parser(value)
        except (ValueError, TypeError, ZoneInfoNotFoundError) as exc:
            errors.append(f"{label}: {exc}")
            return None

    edition_date = parse("date", record.get("date"), iso_date)
    cutoff = parse("cutoff", record.get("cutoff"), instant)
    zone = parse("timezone", record.get("timezone"), ZoneInfo)
    if edition_date and cutoff and zone:
        check(cutoff.astimezone(zone).date() == edition_date, "date must match cutoff in the editorial timezone")

    for field in ("title", "narrative"):
        value = record.get(field)
        check(isinstance(value, str), f"{field} must be a string")
        if ready:
            check(isinstance(value, str) and bool(value.strip()), f"{field} is required for a ready edition")

    collections: dict[str, list] = {}
    for field in ("sources", "stories", "data_points"):
        value = record.get(field)
        check(isinstance(value, list), f"{field} must be an array")
        collections[field] = value if isinstance(value, list) else []
        seen: set[str] = set()
        for i, item in enumerate(collections[field]):
            label = f"{field}[{i}]"
            if not isinstance(item, dict):
                errors.append(f"{label} must be an object")
                continue
            item_id = item.get("id")
            valid_id = isinstance(item_id, str) and bool(re.fullmatch(r"[a-z0-9][a-z0-9_-]*", item_id))
            check(valid_id, f"{label}.id must be a lowercase identifier")
            if valid_id:
                check(item_id not in seen, f"duplicate {field} id: {item_id}")
                seen.add(item_id)

    sources = {s["id"] for s in collections["sources"] if isinstance(s, dict) and isinstance(s.get("id"), str)}
    for i, source in enumerate(collections["sources"]):
        if not isinstance(source, dict):
            continue
        label = f"sources[{i}]"
        check(web_url(source.get("url")), f"{label}.url must be an HTTP(S) URL without credentials")
        check(isinstance(source.get("publisher"), str) and bool(source["publisher"].strip()), f"{label}.publisher is required")
        published = parse(f"{label}.published_at", source.get("published_at"), date_or_instant)
        parse(f"{label}.accessed_at", source.get("accessed_at"), date_or_instant)
        # Date-only metadata cannot establish the instant of publication across timezones.
        if cutoff and isinstance(published, datetime):
            check(published <= cutoff, f"{label} was published after the reporting cutoff")

    for field in ("stories", "data_points"):
        for i, item in enumerate(collections[field]):
            if not isinstance(item, dict):
                continue
            label = f"{field}[{i}]"
            refs = item.get("source_ids")
            check(isinstance(refs, list) and bool(refs), f"{label}.source_ids must be a nonempty array")
            if isinstance(refs, list):
                for ref in refs:
                    check(isinstance(ref, str) and ref in sources, f"{label} has an unknown source reference: {ref!r}")

    for i, story in enumerate(collections["stories"]):
        if not isinstance(story, dict):
            continue
        label = f"stories[{i}]"
        for field in ("headline", "summary"):
            check(isinstance(story.get(field), str) and bool(story[field].strip()), f"{label}.{field} is required")
        check(isinstance(story.get("status"), str) and story["status"] in STORY_STATES, f"{label}.status is invalid")
        for field in ("event_date", "publication_date"):
            parse(f"{label}.{field}", story.get(field), iso_date)

    for i, point in enumerate(collections["data_points"]):
        if not isinstance(point, dict):
            continue
        label = f"data_points[{i}]"
        value = point.get("value")
        check(type(value) in (int, float) and math.isfinite(value), f"{label}.value must be a finite number")
        for field in ("label", "unit"):
            check(isinstance(point.get(field), str) and bool(point[field].strip()), f"{label}.{field} is required")
        parse(f"{label}.as_of", point.get("as_of"), date_or_instant)
        check(isinstance(point.get("kind"), str) and point["kind"] in DATA_KINDS, f"{label}.kind is invalid")

    gamma = record.get("gamma")
    if not isinstance(gamma, dict):
        errors.append("gamma must be an object")
        gamma = {}
    check(gamma.get("format") == "html", "gamma.format must be html for this workflow")
    check(gamma.get("quality") == "max", "gamma.quality must be max")
    check(isinstance(gamma.get("status"), str) and gamma["status"] in GAMMA_STATES, "gamma.status is invalid")
    check("url" in gamma and (gamma["url"] is None or web_url(gamma["url"])), "gamma.url must be null or an HTTP(S) URL")

    review = record.get("review")
    if not isinstance(review, dict):
        errors.append("review must be an object")
        review = {}
    check(isinstance(review.get("status"), str) and review["status"] in REVIEW_STATES, "review.status is invalid")
    notes = review.get("notes")
    check(isinstance(notes, list) and all(isinstance(n, str) for n in notes), "review.notes must be an array of strings")

    if ready:
        check(bool(collections["stories"]), "ready edition requires stories")
        check(bool(collections["sources"]), "ready edition requires sources")
        check(gamma.get("status") == "completed" and web_url(gamma.get("url")), "ready edition requires completed Gamma output and its URL")
        check(review.get("status") == "passed", "ready edition requires a passed editorial review")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", nargs="+", type=Path)
    parser.add_argument("--ready", action="store_true", help="require a completed and editorially reviewed edition")
    args = parser.parse_args()
    failed = False
    for path in args.records:
        try:
            errors = validate(json.loads(path.read_text(encoding="utf-8")), args.ready)
        except (OSError, ValueError) as exc:
            errors = [str(exc)]
        if errors:
            failed = True
            print(f"FAIL {path}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {path} (record checks only)")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
