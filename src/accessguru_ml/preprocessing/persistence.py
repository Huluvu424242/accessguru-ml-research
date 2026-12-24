"""Persist caller-selected intermediate tables locally with provenance."""

import hashlib
import io
import json
from pathlib import Path

import pandas as pd

STAGES = frozenset({'interim/filtered', 'interim/cleaned', 'interim/normalized', 'splits',
                    'synthetic', 'processed/train', 'processed/test'})


def _paths(root: Path, stage: str, name: str) -> tuple[Path, Path]:
    if stage not in STAGES or not name or Path(name).name != name or name in {'.', '..'}:
        raise ValueError('Invalid data stage or artifact name')
    directory = (root / stage).resolve()
    if not directory.is_relative_to(root.resolve()) or directory != root.resolve() / stage:
        raise ValueError('Artifact directory must not escape its declared stage')
    return directory / f'{name}.parquet', directory / f'{name}.json'


def write_table(
    frame: pd.DataFrame, *, root: Path, stage: str, name: str, id_columns: tuple[str, ...],
    source_version: str, source_checksums: dict[str, str], parameters: dict, seed: int | None,
) -> tuple[Path, Path]:
    """Write new Parquet and JSON files, never overwrite a previous artifact."""
    table, metadata = _paths(root, stage, name)
    if not source_version.strip() or not id_columns or not set(id_columns) <= set(frame.columns):
        raise ValueError('Source version and existing ID columns are required')
    buffer = io.BytesIO()
    frame.to_parquet(buffer, index=False)
    payload = buffer.getvalue()
    description = {
        'source_version': source_version, 'source_checksums': source_checksums,
        'parameters': parameters, 'seed': seed, 'id_columns': list(id_columns),
        'columns': list(frame.columns), 'dtypes': [str(dtype) for dtype in frame.dtypes],
        'rows': len(frame), 'sha256': hashlib.sha256(payload).hexdigest(),
    }
    encoded = json.dumps(description, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()
    table.parent.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for path, content in ((table, payload), (metadata, encoded)):
            with path.open('xb') as destination:
                created.append(path)
                destination.write(content)
    except BaseException:
        for path in created:
            path.unlink()
        raise
    return table, metadata


def read_table(*, root: Path, stage: str, name: str) -> tuple[pd.DataFrame, dict]:
    """Read and validate the checksum, shape, schema and declared ID columns."""
    table, metadata = _paths(root, stage, name)
    description = json.loads(metadata.read_text(encoding='utf-8'))
    payload = table.read_bytes()
    if hashlib.sha256(payload).hexdigest() != description['sha256']:
        raise ValueError('Artifact checksum mismatch')
    frame = pd.read_parquet(io.BytesIO(payload))
    if (list(frame.columns) != description['columns']
            or [str(dtype) for dtype in frame.dtypes] != description['dtypes']
            or len(frame) != description['rows']
            or not set(description['id_columns']) <= set(frame.columns)):
        raise ValueError('Artifact schema mismatch')
    return frame, description
