"""Local input and caller-defined schema validation; no source-specific mapping."""

import csv
import json
from collections.abc import Iterable, Mapping
from pathlib import Path


def read_jsonl(path: Path) -> list[dict]:
    """Read nonblank UTF-8 JSON object lines, preserving order and existing IDs."""
    records = []
    with path.open(encoding='utf-8') as source:
        for number, line in enumerate(source, 1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f'Line {number}: invalid JSON') from exc
            if not isinstance(value, dict):
                raise ValueError(f'Line {number}: expected a JSON object')
            records.append(value)
    return records


def read_csv(path: Path, *, delimiter: str) -> list[dict]:
    """Read a local UTF-8 table, preserving text IDs including leading zeros."""
    with path.open(encoding='utf-8', newline='') as source:
        reader = csv.DictReader(source, delimiter=delimiter)
        names = reader.fieldnames
        if not names or len(set(names)) != len(names) or '' in names:
            raise ValueError('Missing or duplicate CSV headers')
        records = list(reader)
    if any(None in record or None in record.values() for record in records):
        raise ValueError('CSV row length does not match header')
    return records


def validate_records(
    records: Iterable[Mapping], *, schema: Mapping[str, type], field_mapping: Mapping[str, str],
    id_field: str, origin_field: str,
) -> list[dict]:
    """Return freshly mapped records with exact types and unique nonempty text IDs.

    Mapping keys are canonical schema fields; values are source field names.
    Caller chooses all field names. Neither source values nor input rows are changed.
    """
    if set(schema) != set(field_mapping) or len(set(field_mapping.values())) != len(schema):
        raise ValueError('Mapping must cover the schema one-to-one')
    if (id_field == origin_field or schema.get(id_field) is not str
            or schema.get(origin_field) is not str):
        raise ValueError('Distinct string ID and origin fields are required')
    result = []
    seen = set()
    for number, row in enumerate(records, 1):
        mapped = {}
        for field, expected_type in schema.items():
            source = field_mapping[field]
            if source not in row or type(row[source]) is not expected_type:
                raise ValueError(f'Row {number}: missing or invalid field {field}')
            mapped[field] = row[source]
        key = mapped[id_field]
        if not key.strip() or not mapped[origin_field].strip() or key in seen:
            raise ValueError(f'Row {number}: empty ID/origin or duplicate ID')
        seen.add(key)
        result.append(mapped)
    return result
