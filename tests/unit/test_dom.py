import pytest

from accessguru_ml.features.dom import Fragment, Node, parse_fragment


def test_missing_empty_and_invalid_input():
    assert parse_fragment(None) == Fragment((), True)
    assert parse_fragment('') == Fragment((), False)
    with pytest.raises(TypeError, match='^HTML fragment must be text or None$'):
        parse_fragment(42)


def test_fragment_order_text_attributes_and_parent_identity():
    html = 'prefix<DIV class="a b" title="" data-x="Ä">A<b>B</b> C</DIV>tail'
    assert parse_fragment(html) == Fragment((
        Node('text', None, text='prefix'),
        Node('element', None, tag='div', attributes=(('class', ('a', 'b')), ('title', ''),
                                                     ('data-x', 'Ä'))),
        Node('text', 1, text='A'), Node('element', 1, tag='b'), Node('text', 3, text='B'),
        Node('text', 1, text=' C'), Node('text', None, text='tail'),
    ), False)


def test_inert_elements_comments_and_entities():
    fragment = parse_fragment('<img src="https://example.invalid/x"><script>x()</script><!--c-->&amp;')
    assert fragment.nodes == (
        Node('element', None, tag='img', attributes=(('src', 'https://example.invalid/x'),)),
        Node('element', None, tag='script'), Node('text', 1, text='x()'),
        Node('comment', None, text='c'), Node('text', None, text='&'),
    )


def test_parser_correction_duplicate_tags_and_void_elements():
    fragment = parse_fragment('<div><br><span>one<span>two')
    assert fragment.nodes == (
        Node('element', None, tag='div'), Node('element', 0, tag='br'),
        Node('element', 0, tag='span'), Node('text', 2, text='one'),
        Node('element', 2, tag='span'), Node('text', 4, text='two'),
    )


@pytest.mark.filterwarnings('error::bs4.GuessedAtParserWarning')
def test_explicit_parser_selection_preserves_nested_comment_parent():
    assert parse_fragment('<p>a<!--inside-->b</p>').nodes == (
        Node('element', None, tag='p'), Node('text', 0, text='a'),
        Node('comment', 0, text='inside'), Node('text', 0, text='b'),
    )
