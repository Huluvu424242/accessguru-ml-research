"""Helpers for checking group isolation."""

from collections.abc import Iterable


def assert_disjoint_groups(train: Iterable[str], test: Iterable[str]) -> None:
    """Raise if any source group occurs in both partitions."""
    overlap = set(train) & set(test)
    if overlap:
        raise ValueError(f"Source groups overlap: {sorted(overlap)}")
