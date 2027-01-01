import hashlib
import json

import pandas as pd
import pytest
from pandas.testing import assert_frame_equal

from accessguru_ml.preprocessing.persistence import read_table, write_table


def settings(root, **kwargs):
    return {'root': root, 'stage': 'interim/cleaned', 'name': 'case'} | kwargs


def write(root, **kwargs):
    options = settings(root) | {'id_columns': ('id',), 'source_version': 'synthetic-v1',
        'source_checksums': {'input': 'abcdef'}, 'parameters': {'test': 'Ä'}, 'seed': 17} | kwargs
    return write_table(pd.DataFrame({'id': ['01', '02'], 'value': [1, 2]}), **options)


def test_roundtrip(tmp_path):
    table, meta = write(tmp_path)
    assert table == tmp_path / 'interim/cleaned/case.parquet'
    assert meta == tmp_path / 'interim/cleaned/case.json'
    frame, description = read_table(**settings(tmp_path))
    assert_frame_equal(frame, pd.DataFrame({'id': ['01', '02'], 'value': [1, 2]}))
    assert description == {'source_version': 'synthetic-v1',
        'source_checksums': {'input': 'abcdef'}, 'parameters': {'test': 'Ä'}, 'seed': 17,
        'id_columns': ['id'], 'columns': ['id', 'value'], 'rows': 2,
        'dtypes': [str(dtype) for dtype in frame.dtypes],
        'sha256': hashlib.sha256(table.read_bytes()).hexdigest()}


@pytest.mark.parametrize('kwargs', [{'stage': '0_raw/accessguru'}, {'name': ''},
    {'name': '../escape'}, {'name': '.'}, {'name': '..'}])
def test_invalid_destination(tmp_path, kwargs):
    with pytest.raises(ValueError, match='^Invalid data stage or artifact name$'):
        write(tmp_path, **kwargs)


def test_symlink_stage_rejected(tmp_path):
    target = tmp_path / 'outside'
    target.mkdir()
    (tmp_path / 'interim').mkdir()
    (tmp_path / 'interim/cleaned').symlink_to(target, target_is_directory=True)
    with pytest.raises(ValueError, match='^Artifact directory must not escape its declared stage$'):
        write(tmp_path)


@pytest.mark.parametrize('kwargs', [{'source_version': ' '}, {'id_columns': ()},
                                     {'id_columns': ('absent',)}])
def test_missing_provenance(tmp_path, kwargs):
    with pytest.raises(ValueError, match='^Source version and existing ID columns are required$'):
        write(tmp_path, **kwargs)


def test_no_overwrite(tmp_path):
    table, meta = write(tmp_path)
    old = (table.read_bytes(), meta.read_bytes())
    with pytest.raises(FileExistsError):
        write(tmp_path, seed=18)
    assert (table.read_bytes(), meta.read_bytes()) == old


def test_partial_write_rolled_back(tmp_path):
    stage = tmp_path / 'interim/cleaned'
    stage.mkdir(parents=True)
    meta = stage / 'case.json'
    meta.write_text('existing')
    with pytest.raises(FileExistsError):
        write(tmp_path)
    assert not (stage / 'case.parquet').exists()
    assert meta.read_text() == 'existing'


def test_checksum_mismatch(tmp_path):
    table, _ = write(tmp_path)
    table.write_bytes(b'changed')
    with pytest.raises(ValueError, match='^Artifact checksum mismatch$'):
        read_table(**settings(tmp_path))


@pytest.mark.parametrize('key, value', [('columns', ['value', 'id']), ('rows', 3),
    ('dtypes', ['int64', 'int64']), ('id_columns', ['absent'])])
def test_schema_mismatch(tmp_path, key, value):
    _, meta = write(tmp_path)
    description = json.loads(meta.read_text())
    description[key] = value
    meta.write_text(json.dumps(description))
    with pytest.raises(ValueError, match='^Artifact schema mismatch$'):
        read_table(**settings(tmp_path))


def test_all_columns_may_be_ids_and_index_is_not_persisted(tmp_path):
    frame = pd.DataFrame({'id': ['001']}, index=pd.Index(['not-a-feature'], name='custom'))
    write_table(frame, **settings(tmp_path), id_columns=('id',), source_version='v1',
                source_checksums={}, parameters={}, seed=None)
    restored, description = read_table(**settings(tmp_path))
    assert_frame_equal(restored, frame.reset_index(drop=True))
    assert description['id_columns'] == ['id']
    assert description['seed'] is None


def test_serialized_metadata_is_canonical_utf8(tmp_path):
    _, meta = write(tmp_path)
    original = meta.read_bytes()
    assert 'Ä'.encode('utf-8') in original
    assert original == json.dumps(json.loads(original), ensure_ascii=False,
                                 sort_keys=True, allow_nan=False).encode('utf-8')
    _, other = write(tmp_path, name='second')
    assert other.read_bytes() == original


def test_non_json_float_rejected_before_writing(tmp_path):
    with pytest.raises(ValueError):
        write(tmp_path, parameters={'nonfinite': float('nan')})
    assert list(tmp_path.iterdir()) == []
