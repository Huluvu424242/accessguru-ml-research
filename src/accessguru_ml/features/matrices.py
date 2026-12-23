"""Sparse feature matrix alignment and persistent technical schema."""

import hashlib
import io
import json
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from scipy.sparse import csr_matrix, hstack, load_npz, save_npz


@dataclass(frozen=True)
class FeatureMatrix:
    matrix: csr_matrix
    row_ids: tuple[str, ...]
    feature_names: tuple[str, ...]

    def __post_init__(self):
        if self.matrix.shape != (len(self.row_ids), len(self.feature_names)):
            raise ValueError('Matrix shape does not match IDs and feature names')
        for names in (self.row_ids, self.feature_names):
            if any(not isinstance(name, str) or not name for name in names):
                raise ValueError('IDs and feature names must be nonempty strings')
            if len(set(names)) != len(names):
                raise ValueError('IDs and feature names must be unique')


def combine(blocks: list[FeatureMatrix]) -> FeatureMatrix:
    """Horizontally stack blocks with identical row IDs and distinct feature names."""
    if not blocks:
        raise ValueError('At least one feature block is required')
    ids = blocks[0].row_ids
    if any(block.row_ids != ids for block in blocks):
        raise ValueError('Feature blocks have different row IDs or order')
    names = tuple(name for block in blocks for name in block.feature_names)
    return FeatureMatrix(hstack([block.matrix for block in blocks], format='csr'), ids, names)


def _paths(root: Path, stage: str, name: str, suffix: str) -> tuple[Path, Path]:
    if (stage not in {'processed/train', 'processed/test'} or not name
            or name == '..' or Path(name).name != name):
        raise ValueError('Invalid feature stage or name')
    directory = (root / stage).resolve()
    if directory != root.resolve() / stage:
        raise ValueError('Feature stage must not be a symlink')
    return directory / f'{name}.{suffix}', directory / f'{name}.{suffix}.json'


def _write(block: FeatureMatrix, payload: bytes, paths: tuple[Path, Path], *,
           source_version: str, source_checksums: dict[str, str], parameters: dict,
           seed: int | None) -> tuple[Path, Path]:
    data, schema = paths
    if not source_version.strip():
        raise ValueError('Source version is required')
    meta = {'row_ids': list(block.row_ids), 'feature_names': list(block.feature_names),
            'dtype': str(block.matrix.dtype), 'sha256': hashlib.sha256(payload).hexdigest(),
            'source_version': source_version, 'source_checksums': source_checksums,
            'parameters': parameters, 'seed': seed}
    encoded = json.dumps(meta, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()
    data.parent.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for path, content in ((data, payload), (schema, encoded)):
            with path.open('xb') as file:
                created.append(path)
                file.write(content)
    except BaseException:
        for path in created:
            path.unlink()
        raise
    return paths


def write_npz(block: FeatureMatrix, *, root: Path, stage: str, name: str,
              source_version: str, source_checksums: dict[str, str], parameters: dict,
              seed: int | None) -> tuple[Path, Path]:
    """Save sparse values and separate JSON identity/schema metadata without overwriting."""
    stream = io.BytesIO()
    save_npz(stream, block.matrix)
    return _write(block, stream.getvalue(), _paths(root, stage, name, 'npz'),
                  source_version=source_version, source_checksums=source_checksums,
                  parameters=parameters, seed=seed)


def read_npz(*, root: Path, stage: str, name: str) -> tuple[FeatureMatrix, dict]:
    data, schema = _paths(root, stage, name, 'npz')
    payload = data.read_bytes()
    meta = json.loads(schema.read_bytes())
    if hashlib.sha256(payload).hexdigest() != meta['sha256']:
        raise ValueError('Feature matrix checksum mismatch')
    matrix = load_npz(io.BytesIO(payload)).tocsr()
    if str(matrix.dtype) != meta['dtype']:
        raise ValueError('Feature matrix dtype mismatch')
    return FeatureMatrix(matrix, tuple(meta['row_ids']), tuple(meta['feature_names'])), meta


def write_csv(block: FeatureMatrix, *, root: Path, stage: str, name: str,
              max_cells: int, source_version: str, source_checksums: dict[str, str],
              parameters: dict, seed: int | None) -> tuple[Path, Path]:
    """Explicit size-bounded dense CSV export; IDs remain only in the JSON sidecar."""
    if block.matrix.shape[0] * block.matrix.shape[1] > max_cells:
        raise ValueError('Dense export exceeds caller-specified size limit')
    frame = pd.DataFrame(block.matrix.toarray(), columns=block.feature_names)
    payload = frame.to_csv(index=False).encode()
    return _write(block, payload, _paths(root, stage, name, 'csv'),
                  source_version=source_version, source_checksums=source_checksums,
                  parameters=parameters, seed=seed)
