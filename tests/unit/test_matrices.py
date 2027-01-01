import hashlib
import json

import numpy as np
import pytest
from scipy.sparse import csr_matrix

from accessguru_ml.features.matrices import FeatureMatrix, combine, read_npz, write_csv, write_npz


def block(names=('a', 'b'), ids=('01', '02'), values=((1, 0), (0, 2))):
    return FeatureMatrix(csr_matrix(np.array(values, dtype=np.int64)), ids, names)


def test_combine_keeps_shape_order_and_sparse_values():
    first = block()
    second = block(names=('c',), values=((3,), (4,)))
    result = combine([first, second])
    assert result.row_ids == ('01', '02')
    assert result.feature_names == ('a', 'b', 'c')
    assert result.matrix.format == 'csr'
    np.testing.assert_array_equal(result.matrix.toarray(), [[1, 0, 3], [0, 2, 4]])


@pytest.mark.parametrize('kwargs, message', [
    ({'ids': ('1',)}, 'Matrix shape does not match IDs and feature names'),
    ({'names': ('a', 'a')}, 'IDs and feature names must be unique'),
    ({'ids': ('1', '1')}, 'IDs and feature names must be unique'),
    ({'ids': ('', '2')}, 'IDs and feature names must be nonempty strings'),
    ({'names': ('a', 1)}, 'IDs and feature names must be nonempty strings')])
def test_invalid_matrix_schema(kwargs, message):
    with pytest.raises(ValueError, match=f'^{message}$'):
        block(**kwargs)


def test_invalid_combination():
    with pytest.raises(ValueError, match='^At least one feature block is required$'):
        combine([])
    with pytest.raises(ValueError, match='^Feature blocks have different row IDs or order$'):
        combine([block(), block(ids=('02', '01'))])
    with pytest.raises(ValueError, match='^IDs and feature names must be unique$'):
        combine([block(), block()])


def settings(root, **kwargs):
    return {'root': root, 'stage': 'processed/train', 'name': 'features'} | kwargs


def provenance(**kwargs):
    return {'source_version': 'synthetic-v1', 'source_checksums': {'input': 'abc'},
            'parameters': {'unicode': 'Ä'}, 'seed': 17} | kwargs


def test_npz_roundtrip_metadata_and_no_overwrite(tmp_path):
    data, schema = write_npz(block(), **provenance(), **settings(tmp_path))
    assert data == tmp_path / 'processed/train/features.npz'
    assert schema == tmp_path / 'processed/train/features.npz.json'
    restored, metadata = read_npz(**settings(tmp_path))
    assert {key: metadata[key] for key in provenance()} == provenance()
    assert restored.row_ids == ('01', '02')
    assert restored.feature_names == ('a', 'b')
    np.testing.assert_array_equal(restored.matrix.toarray(), [[1, 0], [0, 2]])
    old = data.read_bytes(), schema.read_bytes()
    with pytest.raises(FileExistsError):
        write_npz(block(), **provenance(), **settings(tmp_path))
    assert (data.read_bytes(), schema.read_bytes()) == old


def test_roundtrip_invalid_integrity_or_dtype(tmp_path):
    data, schema = write_npz(block(), **provenance(), **settings(tmp_path))
    original = data.read_bytes()
    data.write_bytes(b'changed')
    with pytest.raises(ValueError, match='^Feature matrix checksum mismatch$'):
        read_npz(**settings(tmp_path))
    data.write_bytes(original)
    meta = json.loads(schema.read_text())
    meta['dtype'] = 'float64'
    schema.write_text(json.dumps(meta))
    with pytest.raises(ValueError, match='^Feature matrix dtype mismatch$'):
        read_npz(**settings(tmp_path))


def test_csv_export_separate_ids_and_explicit_limit(tmp_path):
    with pytest.raises(ValueError, match='^Dense export exceeds caller-specified size limit$'):
        write_csv(block(), **provenance(), **settings(tmp_path), max_cells=3)
    data, meta = write_csv(block(), **provenance(),
                           **settings(tmp_path, stage='processed/test'), max_cells=4)
    assert data.read_text() == 'a,b\n1,0\n0,2\n'
    metadata = json.loads(meta.read_text())
    assert metadata['row_ids'] == ['01', '02']
    assert {key: metadata[key] for key in provenance()} == provenance()
    assert data.suffix == '.csv'


@pytest.mark.parametrize('kwargs', [
    {'stage': '0_raw/accessguru'}, {'name': ''}, {'name': '../escape'}])
def test_invalid_destinations(tmp_path, kwargs):
    with pytest.raises(ValueError, match='^Invalid feature stage or name$'):
        write_npz(block(), **provenance(), **settings(tmp_path, **kwargs))


def test_symlink_stage(tmp_path):
    target = tmp_path / 'other'
    target.mkdir()
    (tmp_path / 'processed').mkdir()
    (tmp_path / 'processed/train').symlink_to(target, target_is_directory=True)
    with pytest.raises(ValueError, match='^Feature stage must not be a symlink$'):
        write_npz(block(), **provenance(), **settings(tmp_path))


def test_partial_write_rollback(tmp_path):
    directory = tmp_path / 'processed/train'
    directory.mkdir(parents=True)
    meta = directory / 'features.npz.json'
    meta.write_text('existing')
    with pytest.raises(FileExistsError):
        write_npz(block(), **provenance(), **settings(tmp_path))
    assert not (directory / 'features.npz').exists()
    assert meta.read_text() == 'existing'


def test_unicode_metadata_and_float_dtype(tmp_path):
    source = FeatureMatrix(csr_matrix(np.array([[0.5]], dtype=np.float32)), ('Ä01',), ('ü',))
    data, schema = write_npz(source, **provenance(),
                             **settings(tmp_path, stage='processed/test', name='unicode'))
    meta = json.loads(schema.read_text(encoding='utf-8'))
    assert meta == {
        'row_ids': ['Ä01'], 'feature_names': ['ü'], 'dtype': 'float32',
        'sha256': hashlib.sha256(data.read_bytes()).hexdigest(), **provenance(),
    }
    restored, metadata = read_npz(**settings(tmp_path, stage='processed/test', name='unicode'))
    assert metadata == meta
    assert restored.matrix.dtype == np.float32
    assert restored.row_ids == ('Ä01',) and restored.feature_names == ('ü',)
    np.testing.assert_array_equal(restored.matrix.toarray(), [[0.5]])


@pytest.mark.parametrize('name', ['.', '..'])
def test_reject_dot_names(tmp_path, name):
    with pytest.raises(ValueError, match='^Invalid feature stage or name$'):
        write_npz(block(), **provenance(), **settings(tmp_path, name=name))


def test_invalid_provenance_no_write(tmp_path):
    with pytest.raises(ValueError, match='^Source version is required$'):
        write_npz(block(), **provenance(source_version=' '), **settings(tmp_path))
    with pytest.raises(ValueError, match='Out of range float values'):
        write_npz(block(), **provenance(parameters={'invalid': float('nan')}),
                  **settings(tmp_path))
    assert not (tmp_path / 'processed').exists()


def test_single_and_mixed_sparse_formats():
    first = block()
    single = combine([first])
    np.testing.assert_array_equal(single.matrix.toarray(), first.matrix.toarray())
    second = FeatureMatrix(first.matrix.tocsc(), first.row_ids, ('c', 'd'))
    result = combine([first, second])
    assert result.matrix.format == 'csr'
    assert result.feature_names == ('a', 'b', 'c', 'd')


def test_second_artifact_and_canonical_metadata(tmp_path):
    _, schema = write_npz(block(), **provenance(), **settings(tmp_path))
    other, _ = write_npz(block(), **provenance(), **settings(tmp_path, name='other'))
    assert other.is_file()
    raw = schema.read_bytes()
    assert 'Ä'.encode() in raw
    assert raw == json.dumps(json.loads(raw), ensure_ascii=False, sort_keys=True,
                             allow_nan=False).encode()


def test_csv_non_square_size_bound(tmp_path):
    values = block(names=('a',), values=((1,), (2,)))
    with pytest.raises(ValueError, match='^Dense export exceeds caller-specified size limit$'):
        write_csv(values, **provenance(), **settings(tmp_path), max_cells=1)
    data, _ = write_csv(values, **provenance(), **settings(tmp_path), max_cells=2)
    assert data.read_text() == 'a\n1\n2\n'
