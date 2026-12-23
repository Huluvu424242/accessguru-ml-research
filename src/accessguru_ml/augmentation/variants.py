"""Generic interface for explicitly selected algorithmic training transformations."""

import random
from collections.abc import Callable, Iterable, Mapping
from copy import deepcopy

Record = Mapping[str, object]


def training_variants(
    records: Iterable[Record], transform: Callable[[Record, random.Random], Iterable[Record]], *,
    id_field: str, origin_field: str, partition_field: str, parent_field: str, seed: int,
) -> list[dict]:
    """Return only newly generated variants with parent and origin identity preserved.

    Callers implement deterministic local transformations and provide unique variant IDs.
    Any non-training input is rejected before the callback runs.
    """
    fields = {id_field, origin_field, partition_field, parent_field}
    if len(fields) != 4 or '' in fields:
        raise ValueError('Identity, origin, partition and parent fields must be distinct')
    rows = list(records)
    seen = set()
    for row in rows:
        if row.get(partition_field) != 'train':
            raise ValueError('Only explicit training partitions are supported')
        identity = row[id_field]
        if not isinstance(identity, str) or not identity.strip() or identity in seen:
            raise ValueError('Input ID must be unique nonempty text')
        if not isinstance(row[origin_field], str) or not row[origin_field].strip():
            raise ValueError('Origin ID must be nonempty text')
        if parent_field in row:
            raise ValueError('Parent field already present in input')
        seen.add(identity)
    rng = random.Random(seed)
    result = []
    for row in rows:
        for variant in transform(deepcopy(dict(row)), rng):
            identity = variant[id_field]
            if not isinstance(identity, str) or not identity.strip() or identity in seen:
                raise ValueError('Variant ID must be unique nonempty text')
            if variant.get(origin_field) != row[origin_field]:
                raise ValueError('Variant must retain origin ID')
            if variant.get(partition_field) != 'train' or parent_field in variant:
                raise ValueError('Variant must retain training partition and not set parent field')
            copy = deepcopy(dict(variant))
            copy[parent_field] = row[id_field]
            seen.add(identity)
            result.append(copy)
    return result
