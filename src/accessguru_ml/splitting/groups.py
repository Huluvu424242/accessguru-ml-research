"""Helpers for checking group isolation."""

import math
import random
from collections.abc import Iterable


def assert_disjoint_groups(train: Iterable[str], test: Iterable[str]) -> None:
    """Raise if any source group occurs in both partitions."""
    overlap = set(train) & set(test)
    if overlap:
        raise ValueError(f"Source groups overlap: {sorted(overlap)}")


def grouped_split(
    records: Iterable[dict], *, id_field: str, group_field: str, origin_field: str,
    duplicate_field: str | None, test_fraction: float, seed: int,
) -> list[dict[str, str]]:
    """Assign whole caller-defined groups, rejecting origin or duplicate overlap.

    Fraction refers to groups, not rows. Duplicate keys, if supplied, must represent
    shared duplicate identity, not a boolean marker. Returns ID/partition records.
    """
    if not 0 < test_fraction < 1:
        raise ValueError('Test fraction must be between zero and one')
    rows = list(records)
    ids = [row[id_field] for row in rows]
    if len(set(ids)) != len(ids):
        raise ValueError('Record IDs must be unique')
    keys = [id_field, group_field, origin_field]
    if duplicate_field is not None:
        keys.append(duplicate_field)
    for row in rows:
        for key in keys:
            if not isinstance(row[key], str) or not row[key].strip():
                raise ValueError(f'Field {key} must be a nonempty string')
    groups = sorted({row[group_field] for row in rows})
    if len(groups) < 2:
        raise ValueError('At least two independent groups are required')
    random.Random(seed).shuffle(groups)
    count = min(len(groups) - 1, max(1, math.ceil(len(groups) * test_fraction)))
    test_groups = set(groups[:count])
    train = [row for row in rows if row[group_field] not in test_groups]
    test = [row for row in rows if row[group_field] in test_groups]
    for key in keys[1:]:
        assert_disjoint_groups((row[key] for row in train), (row[key] for row in test))
    return [{'id': row[id_field],
             'partition': 'test' if row[group_field] in test_groups else 'train'} for row in rows]
