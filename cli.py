#!/usr/bin/env python3
"""Inspect bundled or live SpecStream CSV sample rows."""
from __future__ import annotations

import argparse
import csv
import io
import json
import urllib.parse
import urllib.request
from pathlib import Path

SAMPLE_URL = "https://specstream.ai/v1/data/lists/sample?page=" + urllib.parse.quote("/data/tech-stack-company-lists/companies-using-openai", safe="") + "&format=csv"
BUNDLED = Path(__file__).with_name("sample.csv")


def load_rows(live: bool) -> list[dict[str, str]]:
    if live:
        req = urllib.request.Request(SAMPLE_URL, headers={"User-Agent": "specstream-cli/1.0"})
        text = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")
    else:
        text = BUNDLED.read_text(encoding="utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect SpecStream CSV sample rows.")
    parser.add_argument("--live", action="store_true", help="Fetch fresh sample CSV from specstream.ai")
    parser.add_argument("--limit", type=int, default=5, help="Rows to print")
    args = parser.parse_args()
    rows = load_rows(args.live)
    print(json.dumps({"total_rows": len(rows), "preview": rows[: args.limit]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
