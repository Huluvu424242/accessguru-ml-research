"""Validate basic JSONL syntax; dataset-specific schema is not yet defined."""

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    count = 0
    with args.path.open(encoding="utf-8") as source:
        for number, line in enumerate(source, 1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"Line {number}: {exc}") from exc
            if not isinstance(value, dict):
                raise SystemExit(f"Line {number}: expected a JSON object")
            count += 1
    print(f"Valid JSON objects: {count}")


if __name__ == "__main__":
    main()
