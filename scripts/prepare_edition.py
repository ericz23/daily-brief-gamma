#!/usr/bin/env python3
"""Prepare a dated agent run. Does not research news or submit a Gamma job."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from validate_edition import validate

ROOT = Path(__file__).resolve().parents[1]


def prepare(edition_date: str, cutoff: str, timezone: str, output_root: Path, title: str = "") -> Path:
    record = {
        "date": edition_date,
        "cutoff": cutoff,
        "timezone": timezone,
        "title": title,
        "narrative": "",
        "stories": [],
        "sources": [],
        "data_points": [],
        "gamma": {
            "format": "html", "quality": "max", "status": "not_started",
            "generation_id": None, "edit_id": None, "url": None
        },
        "review": {"status": "draft", "notes": []}
    }
    errors = validate(record)
    if errors:
        raise ValueError("; ".join(errors))
    folder = output_root / edition_date
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "edition.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    run = f"""# Run the {edition_date} edition

Read AGENTS.md, config/editorial.json and prompts/research.md through prompts/review.md.
Use edition date {edition_date}, editorial timezone {timezone}, and fixed cutoff {cutoff}.
Research the news, develop the narrative, generate the interactive Gamma at Max, review and deliver.
Update edition.json and preserve the research brief, narrative plan, audit and returned HTML here.

Before any paid operation, check edition.json and these run notes for an existing job.
Record a returned generation or edit ID promptly; resume that job after an interruption.
Keep qualifications visible and give each interaction an explanatory purpose.

This folder was prepared locally. No research, generation or recurring schedule has been started.

## Run notes

Add concise operational results here as the run progresses. Never record credentials.
"""
    (folder / "run.md").write_text(run, encoding="utf-8")
    return folder


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", required=True)
    parser.add_argument("--cutoff", required=True)
    parser.add_argument("--timezone", required=True)
    parser.add_argument("--title", default="")
    parser.add_argument("--output-root", type=Path, default=ROOT / "editions")
    args = parser.parse_args()
    try:
        folder = prepare(args.date, args.cutoff, args.timezone, args.output_root, args.title)
    except FileExistsError:
        parser.error("edition folder already exists; inspect and resume it instead of overwriting")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"Prepared {folder}. No generation started. Give run.md to the connected agent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
