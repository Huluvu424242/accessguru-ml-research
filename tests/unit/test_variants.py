import pytest

from accessguru_ml.augmentation.variants import training_variants


def _rows():
    return [{'id': 'a', 'origin': 'o', 'part': 'train', 'values': [1]},
            {'id': 'b', 'origin': 'p', 'part': 'train', 'values': [2]}]


def _augment(rows, transform, **kwargs):
    return training_variants(rows, transform, **({'id_field': 'id', 'origin_field': 'origin',
        'partition_field': 'part', 'parent_field': 'parent', 'seed': 17} | kwargs))


def test_training_variants_independent_reproducible_with_parent_identity():
    def transform(row, rng):
        row['values'].append(rng.randrange(100))
        return [row | {'id': row['id'] + '-a'}, row | {'id': row['id'] + '-b'}]

    rows = _rows()
    result = _augment(rows, transform)
    assert result == [
        {'id': 'a-a', 'origin': 'o', 'part': 'train', 'values': [1, 66], 'parent': 'a'},
        {'id': 'a-b', 'origin': 'o', 'part': 'train', 'values': [1, 66], 'parent': 'a'},
        {'id': 'b-a', 'origin': 'p', 'part': 'train', 'values': [2, 53], 'parent': 'b'},
        {'id': 'b-b', 'origin': 'p', 'part': 'train', 'values': [2, 53], 'parent': 'b'},
    ]
    assert _augment(iter(rows), transform) == result
    assert _augment(rows, transform, seed=3) != result
    result[0]['values'].append(5)
    assert result[1]['values'] == [1, 66]
    assert rows == _rows()
    assert _augment([], transform) == []
    assert _augment(rows, lambda row, rng: []) == []


@pytest.mark.parametrize('kwargs', [{'id_field': 'origin'}, {'parent_field': ''}])
def test_field_roles(kwargs):
    with pytest.raises(ValueError,
                       match='^Identity, origin, partition and parent fields must be distinct$'):
        _augment([], lambda row, rng: [], **kwargs)


def test_non_training_rejected_before_callbacks():
    calls = []
    rows = _rows()
    rows[1]['part'] = 'test'
    with pytest.raises(ValueError, match='^Only explicit training partitions are supported$'):
        _augment(rows, lambda row, rng: calls.append(row))
    assert calls == []
    rows[1].pop('part')
    with pytest.raises(ValueError, match='^Only explicit training partitions are supported$'):
        _augment(rows, lambda row, rng: calls.append(row))


@pytest.mark.parametrize('field, value, message', [
    ('id', 'a', 'Input ID must be unique nonempty text'),
    ('id', ' ', 'Input ID must be unique nonempty text'),
    ('id', 1, 'Input ID must be unique nonempty text'),
    ('origin', ' ', 'Origin ID must be nonempty text'),
    ('origin', 1, 'Origin ID must be nonempty text'),
    ('parent', 'x', 'Parent field already present in input'),
])
def test_invalid_input(field, value, message):
    rows = _rows()
    rows[1][field] = value
    with pytest.raises(ValueError, match=f'^{message}$'):
        _augment(rows, lambda row, rng: [])


@pytest.mark.parametrize('replacement, message', [
    ({'id': 'a'}, 'Variant ID must be unique nonempty text'),
    ({'id': ' '}, 'Variant ID must be unique nonempty text'),
    ({'id': 1}, 'Variant ID must be unique nonempty text'),
    ({'origin': 'x'}, 'Variant must retain origin ID'),
    ({'part': 'test'}, 'Variant must retain training partition and not set parent field'),
    ({'parent': 'x'}, 'Variant must retain training partition and not set parent field'),
])
def test_invalid_variants(replacement, message):
    with pytest.raises(ValueError, match=f'^{message}$'):
        _augment(_rows(), lambda row, rng: [row | {'id': 'variant'} | replacement])


def test_variant_id_cannot_be_reused():
    with pytest.raises(ValueError, match='^Variant ID must be unique nonempty text$'):
        _augment(_rows(), lambda row, rng: [row | {'id': 'variant'}])
