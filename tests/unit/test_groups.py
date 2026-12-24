import pytest

from accessguru_ml.splitting.groups import assert_disjoint_groups, grouped_split


def test_disjoint_groups():
    assert_disjoint_groups(["site-a"], ["site-b"])


def test_overlapping_groups_rejected():
    with pytest.raises(ValueError, match="overlap"):
        assert_disjoint_groups(["site-a"], ["site-a"])


def _rows():
    return [{'id': '1', 'g': 'a', 'origin': 'a', 'dup': 'a'},
            {'id': '2', 'g': 'a', 'origin': 'a', 'dup': 'a'},
            {'id': '3', 'g': 'b', 'origin': 'b', 'dup': 'b'},
            {'id': '4', 'g': 'c', 'origin': 'c', 'dup': 'c'}]


def _split(rows, **kwargs):
    return grouped_split(rows, **({'id_field': 'id', 'group_field': 'g',
        'origin_field': 'origin', 'duplicate_field': 'dup', 'test_fraction': 0.3,
        'seed': 17} | kwargs))


def test_grouped_split_preserves_order_and_groups():
    rows = _rows()
    result = _split(rows)
    assert result == [{'id': '1', 'partition': 'test'}, {'id': '2', 'partition': 'test'},
                      {'id': '3', 'partition': 'train'}, {'id': '4', 'partition': 'train'}]
    assert _split(iter(rows)) == result
    assert list(reversed(_split(list(reversed(rows))))) == result
    assert _split(rows, seed=1) != result
    assert [row['id'] for row in rows] == ['1', '2', '3', '4']


@pytest.mark.parametrize('fraction', [0, 1, -0.5, 1.5])
def test_invalid_fraction(fraction):
    with pytest.raises(ValueError, match='^Test fraction must be between zero and one$'):
        _split(_rows(), test_fraction=fraction)


@pytest.mark.parametrize('fraction, num_test_groups', [(0.01, 1), (0.34, 2), (0.99, 2)])
def test_fraction_is_group_based(fraction, num_test_groups):
    rows = _rows()
    result = _split(rows, test_fraction=fraction)
    assert len({row['g'] for row, split in zip(rows, result, strict=True)
                if split['partition'] == 'test'}) == num_test_groups


@pytest.mark.parametrize('key, value', [('id', ''), ('g', ' '), ('origin', 1), ('dup', False)])
def test_bad_group_input(key, value):
    rows = _rows()
    rows[0][key] = value
    with pytest.raises(ValueError, match=f'^Field {key} must be a nonempty string$'):
        _split(rows)


def test_duplicate_id_rejected():
    rows = _rows()
    rows[1]['id'] = '1'
    with pytest.raises(ValueError, match='^Record IDs must be unique$'):
        _split(rows)


@pytest.mark.parametrize('rows', [[], _rows()[:2]])
def test_insufficient_groups(rows):
    with pytest.raises(ValueError, match='^At least two independent groups are required$'):
        _split(rows)


@pytest.mark.parametrize('field', ['origin', 'dup'])
def test_cross_group_origin_or_duplicate_is_rejected(field):
    rows = _rows()
    rows[2][field] = 'a'
    with pytest.raises(ValueError, match='Source groups overlap'):
        _split(rows)


def test_optional_duplicate_key():
    rows = _rows()
    for row in rows:
        row.pop('dup')
    assert len(_split(rows, duplicate_field=None)) == 4


def test_exactly_two_groups_always_yield_two_partitions():
    rows = _rows()[:3]
    result = _split(rows, test_fraction=0.99)
    assert {row['partition'] for row in result} == {'train', 'test'}
    assert result[0]['partition'] == result[1]['partition']
    assert result[0]['partition'] != result[2]['partition']
