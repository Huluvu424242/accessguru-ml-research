import numpy as np
import pytest
from scipy.sparse import issparse

from accessguru_ml.features.encoding import NamedEncoder


@pytest.mark.parametrize('mode, expected', [('count', [[2, 0], [1, 3]]),
                                            ('binary', [[1, 0], [1, 1]])])
def test_numeric_encoders(mode, expected):
    encoder = NamedEncoder(mode)
    assert encoder.fit([{'x': 2, 'y': 0}, {'y': 3, 'x': True}], partition='train') is encoder
    assert encoder.feature_names() == ('x', 'y')
    matrix = encoder.transform([{'x': 2, 'y': 0}, {'y': 3, 'x': True}])
    assert issparse(matrix) and matrix.format == 'csr'
    np.testing.assert_array_equal(matrix.toarray(), expected)
    np.testing.assert_array_equal(encoder.transform([{'new': 9}]).toarray(), [[0, 0]])
    assert encoder.feature_names() == ('x', 'y')


def test_dict_encoder_mixed_values_and_unknown_category():
    encoder = NamedEncoder('dict').fit([{'tag': 'a', 'count': 2}, {'tag': 'b', 'count': 1}],
                                        partition='train')
    assert encoder.feature_names() == ('count', 'tag=a', 'tag=b')
    np.testing.assert_array_equal(encoder.transform([{'tag': 'x', 'count': 3}]).toarray(),
                                  [[3, 0, 0]])


def test_one_hot_explicit_stable_columns_and_unknowns():
    encoder = NamedEncoder('one_hot').fit([{'x': 'b', 'y': 'm'}, {'y': 'n', 'x': 'a'}],
                                           partition='train')
    assert encoder.feature_names() == ('x_a', 'x_b', 'y_m', 'y_n')
    np.testing.assert_array_equal(encoder.transform([{'y': 'm', 'x': 'new'}]).toarray(),
                                  [[0, 0, 1, 0]])


@pytest.mark.parametrize('mode', ['one_hot', 'dict', 'binary', 'count'])
def test_fit_requires_training_once_and_fitted_state(mode):
    encoder = NamedEncoder(mode)
    with pytest.raises(ValueError, match='^Encoder has not been fitted$'):
        encoder.transform([{'x': 1}])
    with pytest.raises(ValueError, match='^Encoder has not been fitted$'):
        encoder.feature_names()
    with pytest.raises(ValueError, match='^Fit requires training partition$'):
        encoder.fit([{'x': 1}], partition='test')
    data = [{'x': 'a'}] if mode == 'one_hot' else [{'x': 1}]
    encoder.fit(data, partition='train')
    with pytest.raises(ValueError,
                       match='^Encoder is already fitted; create a new encoder for another fold$'):
        encoder.fit(data, partition='train')


@pytest.mark.parametrize('value', ['wrong', -1, None, float('nan'), float('inf'), -float('inf')])
def test_invalid_numeric_data(value):
    with pytest.raises(ValueError, match='^Binary and count modes require nonnegative numbers$'):
        NamedEncoder('count').fit([{'x': value}], partition='train')


@pytest.mark.parametrize('mode', ['one_hot', 'dict', 'binary', 'count'])
@pytest.mark.parametrize('data', [[], [{}]])
def test_empty_training_records(mode, data):
    with pytest.raises(ValueError, match='^Training records must contain at least one feature$'):
        NamedEncoder(mode).fit(data, partition='train')


def test_one_hot_first_row_missing_fields():
    with pytest.raises(ValueError, match='^One-hot training records must have categorical fields$'):
        NamedEncoder('one_hot').fit([{}, {'x': 'a'}], partition='train')


@pytest.mark.parametrize('data', [[{'x': 'a'}, {'y': 'b'}], [{'x': 1}]])
def test_one_hot_schema(data):
    with pytest.raises(ValueError, match='^One-hot records require identical string fields$'):
        NamedEncoder('one_hot').fit(data, partition='train')
    encoder = NamedEncoder('one_hot').fit([{'x': 'a'}], partition='train')
    with pytest.raises(ValueError, match='^One-hot records require identical string fields$'):
        encoder.transform(data)


def test_unknown_encoder_mode():
    with pytest.raises(ValueError, match='^Unknown encoder mode$'):
        NamedEncoder('unknown')


@pytest.mark.parametrize('mode', ['one_hot', 'dict', 'binary', 'count'])
def test_empty_transform_preserves_fitted_schema(mode):
    data = [{'x': 'a', 'y': 'b'}] if mode == 'one_hot' else [{'x': 1, 'y': 2}]
    encoder = NamedEncoder(mode).fit(data, partition='train')
    empty = encoder.transform([])
    assert empty.format == 'csr'
    assert empty.shape == (0, 2)
    assert empty.nnz == 0


@pytest.mark.parametrize('name', ['', 7, 'a=b'])
def test_invalid_feature_names_cannot_collide_with_categorical_columns(name):
    with pytest.raises(ValueError,
                       match='^Feature names must be nonempty strings without equals signs$'):
        NamedEncoder('dict').fit([{name: 1}], partition='train')
    fitted = NamedEncoder('dict').fit([{'a': 'b'}], partition='train')
    with pytest.raises(ValueError,
                       match='^Feature names must be nonempty strings without equals signs$'):
        fitted.transform([{name: 1}])


def test_one_hot_duplicate_encoded_column_names_rejected():
    with pytest.raises(ValueError, match='^Encoded feature names must be unique$'):
        NamedEncoder('one_hot').fit([{'a': 'b_c', 'a_b': 'c'}], partition='train')
