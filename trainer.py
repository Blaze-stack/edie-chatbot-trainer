"""Offline trainer for Edie-style speech pattern JSON files."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path


EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w.-]+\.\w+\b")
PHONE_RE = re.compile(r"\b(?:\+?1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}\b")
INVITE_RE = re.compile(r"(?:https?://)?discord(?:\.gg|\.com/invite)/[A-Za-z0-9-]+", re.IGNORECASE)


def clean_line(text: str) -> str:
    text = EMAIL_RE.sub("[redacted-email]", text)
    text = PHONE_RE.sub("[redacted-phone]", text)
    text = INVITE_RE.sub("[redacted-invite]", text)
    return " ".join(text.strip().split())


def read_patterns(path: Path) -> list[str]:
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data = data.get("speechPatterns", [])
        return [str(item) for item in data]
    if suffix == ".csv":
        with path.open(newline="", encoding="utf-8") as handle:
            rows = csv.DictReader(handle)
            if rows.fieldnames and "message" in rows.fieldnames:
                return [row["message"] for row in rows if row.get("message")]
        with path.open(newline="", encoding="utf-8") as handle:
            return [row[0] for row in csv.reader(handle) if row]
    return path.read_text(encoding="utf-8").splitlines()


def build_dataset(paths: list[Path]) -> dict[str, list[str]]:
    seen: set[str] = set()
    patterns: list[str] = []
    for path in paths:
        for raw_line in read_patterns(path):
            line = clean_line(raw_line)
            if len(line) < 2 or line in seen:
                continue
            seen.add(line)
            patterns.append(line)
    return {"speechPatterns": patterns}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build an Edie speech-pattern JSON file from local data.")
    parser.add_argument("inputs", nargs="+", type=Path, help="Input .txt, .csv, or .json files.")
    parser.add_argument("-o", "--output", type=Path, default=Path("patterns.json"))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    dataset = build_dataset(args.inputs)
    args.output.write_text(json.dumps(dataset, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(dataset['speechPatterns'])} patterns to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
