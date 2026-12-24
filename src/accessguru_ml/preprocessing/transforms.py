"""Caller-parameterized, non-destructive record transformations."""

import unicodedata
from collections.abc import Callable, Iterable, Mapping
from copy import deepcopy

Record = Mapping[str, object]


def filter_records(records: Iterable[Record], predicate: Callable[[Record], bool]) -> list[dict]:
    """Keep matching copies in original order; no default selection rule."""
    return [deepcopy(dict(row)) for row in records if predicate(deepcopy(dict(row)))]


def fill_missing(
    records: Iterable[Record], replacements: Mapping[str, object], *, protected: Iterable[str],
) -> list[dict]:
    """Replace missing keys and explicit None only; protect identity/origin fields."""
    if set(replacements) & set(protected):
        raise ValueError('Protected fields cannot be transformed')
    result = []
    for row in records:
        copy = deepcopy(dict(row))
        for field, value in replacements.items():
            if copy.get(field) is None:
                copy[field] = deepcopy(value)
        result.append(copy)
    return result


def normalize_text(
    records: Iterable[Record], fields: Iterable[str], *, form: str, protected: Iterable[str],
) -> list[dict]:
    """Normalize only explicitly selected nonmissing strings to the given Unicode form."""
    selected = tuple(fields)
    if set(selected) & set(protected):
        raise ValueError('Protected fields cannot be transformed')
    if form not in {'NFC', 'NFD', 'NFKC', 'NFKD'}:
        raise ValueError('Invalid Unicode normalization form')
    result = []
    for row in records:
        copy = deepcopy(dict(row))
        for field in selected:
            if copy.get(field) is not None:
                if not isinstance(copy[field], str):
                    raise ValueError(f'Field {field} must be a string')
                copy[field] = unicodedata.normalize(form, copy[field])
        result.append(copy)
    return result


def mark_duplicates(
    records: Iterable[Record], fields: Iterable[str], *, marker: str,
) -> list[dict]:
    """Mark subsequent exact matches on selected hashable fields, never delete rows."""
    selected = tuple(fields)
    if not selected or not marker:
        raise ValueError('Duplicate fields and marker must be specified')
    result = []
    seen = set()
    for row in records:
        if marker in row:
            raise ValueError('Duplicate marker already exists')
        key = tuple(row[field] for field in selected)
        copy = deepcopy(dict(row))
        copy[marker] = key in seen
        seen.add(key)
        result.append(copy)
    return result
