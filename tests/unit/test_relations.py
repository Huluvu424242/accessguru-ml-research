import pytest

from accessguru_ml.features.relations import text_relations


def test_directed_relations_asymmetric_unicode_and_repeated_words():
    assert text_relations('Ä Ä', 'Ä Ä B') == {
        'equal': False, 'left_in_right': True, 'right_in_left': False,
        'jaccard': 0.5, 'left_word_coverage': 1.0, 'right_word_coverage': 0.5,
    }
    assert text_relations('Ä Ä B', 'Ä Ä') == {
        'equal': False, 'left_in_right': False, 'right_in_left': True,
        'jaccard': 0.5, 'left_word_coverage': 0.5, 'right_word_coverage': 1.0,
    }


def test_partial_overlap_and_exact_equality():
    assert text_relations('x y', 'y z') == {
        'equal': False, 'left_in_right': False, 'right_in_left': False,
        'jaccard': 1/3, 'left_word_coverage': 0.5, 'right_word_coverage': 0.5,
    }
    assert text_relations('x', 'x') == {
        'equal': True, 'left_in_right': True, 'right_in_left': True,
        'jaccard': 1.0, 'left_word_coverage': 1.0, 'right_word_coverage': 1.0,
    }
    assert text_relations('Ä', 'ä')['equal'] is False


@pytest.mark.parametrize('left, right', [('', 'abc'), ('abc', ''), ('', ''), ('!', '?')])
def test_empty_or_non_word_cases(left, right):
    assert text_relations(left, right) == {
        'equal': left == right, 'left_in_right': False, 'right_in_left': False,
        'jaccard': 0.0, 'left_word_coverage': 0.0, 'right_word_coverage': 0.0,
    }


@pytest.mark.parametrize('left, right', [(None, 'a'), ('a', None)])
def test_missing_not_silently_converted(left, right):
    with pytest.raises(TypeError, match='^Text relations require strings$'):
        text_relations(left, right)
