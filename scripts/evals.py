"""Validate harness evaluation cases. No dependencies, no model calls."""

import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {"id", "mode", "prompt", "expect", "forbid", "evidence"}
OPTIONAL = {"fixture"}
MODES = ("low", "mid", "high")
ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value, label):
    require(isinstance(value, str) and value.strip(), f"{label} must be a nonempty string")


def validate(cases_path, fixtures_path):
    try:
        data = json.loads(cases_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"{cases_path}: {error}") from error
    require(isinstance(data, list) and data, f"{cases_path}: expected a nonempty list")
    seen = set()
    for index, case in enumerate(data):
        label = f"case[{index}]"
        require(isinstance(case, dict), f"{label}: must be an object")
        keys = set(case)
        missing = REQUIRED - keys
        extra = keys - REQUIRED - OPTIONAL
        require(not missing, f"{label}: missing fields {sorted(missing)}")
        require(not extra, f"{label}: unknown fields {sorted(extra)}")
        nonempty(case["id"], f"{label}.id")
        require(ID.fullmatch(case["id"]), f"{label}.id: invalid identifier")
        require(case["id"] not in seen, f"{label}.id: duplicate '{case['id']}'")
        seen.add(case["id"])
        require(case["mode"] in MODES, f"{label}.mode: expected one of {MODES}")
        for field in ("prompt", "expect", "evidence"):
            nonempty(case[field], f"{label}.{field}")
        forbid = case["forbid"]
        require(isinstance(forbid, list) and forbid, f"{label}.forbid: expected a nonempty list")
        for item in forbid:
            nonempty(item, f"{label}.forbid[]")
        if "fixture" in case:
            fixture = case["fixture"]
            nonempty(fixture, f"{label}.fixture")
            require("/" not in fixture and "\\" not in fixture and fixture not in (".", ".."),
                    f"{label}.fixture: expected a directory name")
            target = (fixtures_path / fixture).resolve()
            require(target.is_relative_to(fixtures_path.resolve()),
                    f"{label}.fixture: escapes fixtures directory")
            require((target / "SKILL.md").is_file(), f"{label}.fixture: missing {fixture}/SKILL.md")
    return len(data)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=ROOT / "evals/cases.json")
    parser.add_argument("--fixtures", type=Path, default=ROOT / "evals/fixtures")
    options = parser.parse_args(argv)
    try:
        count = validate(options.cases, options.fixtures)
    except ValueError as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 1
    print(f"{options.cases}: {count} cases OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
