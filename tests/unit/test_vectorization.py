import numpy as np
import pytest
from scipy.sparse import issparse

from accessguru_ml.features.vectorization import TextVectorizer


def make(**kwargs):
    return TextVectorizer(**({'mode': 'count', 'input_kind': 'tokens', 'ngram_range': (1, 2),
        'min_df': 1, 'max_df': 1.0, 'max_features': None, 'vocabulary': None} | kwargs))


def test_tag_token_ngram_case_and_unknown_unchanged():
    encoder = make()
    assert encoder.fit([['<p>', '<b>'], ['<p>']], partition='train') is encoder
    assert encoder.feature_names() == ('<b>', '<p>', '<p> <b>')
    matrix = encoder.transform([('<p>', '<b>', 'UNKNOWN')])
    assert issparse(matrix) and matrix.format == 'csr'
    np.testing.assert_array_equal(matrix.toarray(), [[1, 1, 1]])
    np.testing.assert_array_equal(encoder.transform([[]]).toarray(), [[0, 0, 0]])
    assert encoder.feature_names() == ('<b>', '<p>', '<p> <b>')


def test_tfidf_text_uses_training_only_idf_and_preserves_case():
    encoder = make(mode='tfidf', input_kind='text', ngram_range=(1, 1))
    encoder.fit(['Ä Ä B', 'Ä'], partition='train')
    assert encoder.feature_names() == ('B', 'Ä')
    result = encoder.transform(['Ä B NEW']).toarray()[0]
    expected = np.array([np.log(3/2)+1, 1])
    np.testing.assert_allclose(result, expected / np.linalg.norm(expected))
    np.testing.assert_array_equal(encoder.transform(['ä']).toarray(), [[0, 0]])


@pytest.mark.filterwarnings("error")
def test_explicit_vocabulary_and_frequency_settings():
    fixed = make(vocabulary={'X': 1, 'Y': 0}, ngram_range=(1, 1))
    fixed.fit([['X', 'NEW']], partition='train')
    assert fixed.feature_names() == ('Y', 'X')
    limited = make(ngram_range=(1, 1), max_features=1, min_df=2, max_df=1.0)
    assert limited.fit([['x', 'y'], ['x']], partition='train').feature_names() == ('x',)


def test_guards():
    encoder = make()
    with pytest.raises(ValueError, match='^Vectorizer has not been fitted$'):
        encoder.transform([['x']])
    with pytest.raises(ValueError, match='^Vectorizer has not been fitted$'):
        encoder.feature_names()
    with pytest.raises(ValueError, match='^Fit requires training partition$'):
        encoder.fit([['x']], partition='test')
    encoder.fit([['x']], partition='train')
    message = '^Vectorizer already fitted; create a new instance for another fold$'
    with pytest.raises(ValueError, match=message):
        encoder.fit([['y']], partition='train')


@pytest.mark.parametrize('records', [['x'], [[1]]])
def test_invalid_token_input(records):
    with pytest.raises(ValueError, match='^Token vectorizer requires sequences of strings$'):
        make().fit(records, partition='train')


def test_invalid_text_input():
    with pytest.raises(ValueError, match='^Text vectorizer requires string records$'):
        make(input_kind='text').fit([['x']], partition='train')


def test_invalid_configuration():
    with pytest.raises(ValueError, match='^Input kind must be tokens or text$'):
        make(input_kind='wrong')
    with pytest.raises(ValueError, match='^Mode must be count or tfidf$'):
        make(mode='wrong')


def test_each_frequency_parameter_independently():
    records = [['common', 'common', 'a', 'b'], ['common', 'a'], ['common', 'c']]
    assert make(ngram_range=(1, 1), min_df=2).fit(
        records, partition='train').feature_names() == ('a', 'common')
    assert make(ngram_range=(1, 1), max_df=0.8).fit(
        records, partition='train').feature_names() == ('a', 'b', 'c')
    assert make(ngram_range=(1, 1), max_features=1).fit(
        records, partition='train').feature_names() == ('common',)


@pytest.mark.filterwarnings('error')
def test_custom_tokenizer_without_unused_token_pattern_warning():
    make().fit([['A', 'b']], partition='train')


@pytest.mark.parametrize('mode', ['count', 'tfidf'])
def test_empty_batch_preserves_schema_and_dtype(mode):
    encoder = make(mode=mode)
    with pytest.raises(ValueError, match='^Training records must not be empty$'):
        encoder.fit([], partition='train')
    encoder.fit([['x', 'y']], partition='train')
    empty = encoder.transform([])
    assert empty.format == 'csr'
    assert empty.shape == (0, 3)
    assert empty.dtype == encoder.transform([['x']]).dtype


@pytest.mark.parametrize('token', ['', 'a b', 'a\tb', 'a\u00a0b'])
def test_ambiguous_ngram_tokens_rejected(token):
    with pytest.raises(ValueError, match='^Tokens must be nonempty and contain no whitespace$'):
        make().fit([[token]], partition='train')
