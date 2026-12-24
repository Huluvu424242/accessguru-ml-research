import pytest

from accessguru_ml.features.dom import Fragment, Node, parse_fragment
from accessguru_ml.features.text import (
    attribute_texts,
    element_texts,
    normalize,
    text_statistics,
    tokenize,
)


def test_dom_text_nested_comments_and_separate_attributes():
    fragment = parse_fragment('root<p title="x" class="a b">A<span aria-label="Y">Ä</span>'
                              '<!--ignored--> B<script>x()</script></p><img alt="">tail')
    assert element_texts(fragment) == {1: 'AÄ Bx()', 3: 'Ä', 7: 'x()', 9: ''}
    assert attribute_texts(fragment, ['title', 'class', 'aria-label', 'alt']) == {
        1: {'title': 'x', 'class': 'a b'}, 3: {'aria-label': 'Y'}, 7: {}, 9: {'alt': ''},
    }
    assert attribute_texts(fragment, []) == {1: {}, 3: {}, 7: {}, 9: {}}
    assert element_texts(parse_fragment('')) == {}
    assert attribute_texts(parse_fragment(None), ['id']) == {}


def test_none_attribute_value_distinguished_from_empty_text():
    fragment = Fragment((Node('element', None, 'p', (('x', None), ('y', ''))),), False)
    assert attribute_texts(fragment, ['x', 'y']) == {0: {'y': ''}}


@pytest.mark.parametrize('form, text, fold, expected', [
    ('NFC', 'A\u0308', False, 'Ä'), ('NFD', 'Ä', False, 'A\u0308'),
    ('NFKC', '①', False, '1'), ('NFKD', '①', False, '1'),
    ('NFC', 'Straße', True, 'strasse'), ('NFD', 'Ä', True, 'a\u0308'),
])
def test_explicit_normalization(form, text, fold, expected):
    assert normalize(text, form=form, casefold=fold) == expected


def test_invalid_form():
    with pytest.raises(ValueError):
        normalize('x', form='unknown', casefold=False)


def test_tokens_unicode_and_frequency_without_normalization():
    assert tokenize('Ä, Ä! 42_x Straße') == ('Ä', 'Ä', '42_x', 'Straße')
    assert text_statistics('Ä Ä a') == {'length': 5, 'token_count': 3,
                                        'frequencies': {'Ä': 2, 'a': 1}}
    assert tokenize('') == tokenize('?!') == ()
    assert text_statistics('') == {'length': 0, 'token_count': 0, 'frequencies': {}}
