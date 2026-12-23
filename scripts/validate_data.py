"""Validate basic JSONL syntax; dataset-specific schema is caller-defined."""

import argparse
from pathlib import Path

from accessguru_ml.ingestion.records import read_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    args = parser.parse_args()
    try:
        count = len(read_jsonl(args.path))
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    print(f'Valid JSON objects: {count}')


if __name__ == '__main__':
    main()
