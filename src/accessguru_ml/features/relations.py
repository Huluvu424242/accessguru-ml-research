"""Generic directed text relations, independent of concrete accessibility labels."""

from accessguru_ml.features.text import tokenize


def text_relations(left: str, right: str) -> dict[str, bool | float]:
    """Compare exact supplied strings and distinct Unicode word-token sets.

    Empty substring operands never count as containment. Empty denominators
    yield 0.0; callers choose any desired normalization before calling.
    """
    if not isinstance(left, str) or not isinstance(right, str):
        raise TypeError('Text relations require strings')
    left_words = set(tokenize(left))
    right_words = set(tokenize(right))
    common = len(left_words & right_words)
    union = len(left_words | right_words)
    return {
        'equal': left == right,
        'left_in_right': bool(left) and left in right,
        'right_in_left': bool(right) and right in left,
        'jaccard': common / union if union else 0.0,
        'left_word_coverage': common / len(left_words) if left_words else 0.0,
        'right_word_coverage': common / len(right_words) if right_words else 0.0,
    }
