from pathlib import Path

from accessguru_ml.features.dom import parse_fragment
from accessguru_ml.features.structural import (
    ElementStructure,
    element_structure,
    extract_structural_features,
    parent_child_counts,
    tag_counts,
    tag_tokens,
)


def test_structural_features():
    html = (Path(__file__).parents[1] / "fixtures" / "button.html").read_text(encoding="utf-8")
    assert extract_structural_features(html) == {
        "element_count": 1,
        "attribute_count": 1,
        "text_length": 8,
        "button_count": 1,
    }


def test_empty_snippet():
    assert all(value == 0 for value in extract_structural_features("").values())


def test_structural_dom_paths_and_edges():
    fragment = parse_fragment('root<div>A<br><b>B</b><b>C</b><!--x--></div><img>')
    assert tag_tokens(fragment) == (
        '<div>', '<br>', '<b>', '</b>', '<b>', '</b>', '</div>', '<img>')
    assert element_structure(fragment) == (
        ElementStructure(1, 'div', (1,), 0, 3), ElementStructure(3, 'br', (1, 3), 1, 0),
        ElementStructure(4, 'b', (1, 4), 1, 0), ElementStructure(6, 'b', (1, 6), 1, 0),
        ElementStructure(9, 'img', (9,), 0, 0),
    )
    assert tag_counts(fragment) == {'div': 1, 'br': 1, 'b': 2, 'img': 1}
    assert parent_child_counts(fragment) == {('div', 'br'): 1, ('div', 'b'): 2}


def test_nested_and_non_void_empty_elements():
    fragment = parse_fragment('<p><span/><div><i></i></div></p>')
    assert tag_tokens(fragment) == (
        '<p>', '<span>', '</span>', '<div>', '<i>', '</i>', '</div>', '</p>')
    assert element_structure(fragment) == (
        ElementStructure(0, 'p', (0,), 0, 2), ElementStructure(1, 'span', (0, 1), 1, 0),
        ElementStructure(2, 'div', (0, 2), 1, 1), ElementStructure(3, 'i', (0, 2, 3), 2, 0),
    )
    assert parent_child_counts(fragment) == {('p', 'span'): 1, ('p', 'div'): 1, ('div', 'i'): 1}


def test_all_void_elements_and_empty_document():
    tags = ('area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param',
            'source', 'track', 'wbr')
    fragment = parse_fragment(''.join(f'<{tag}>' for tag in tags))
    assert tag_tokens(fragment) == tuple(f'<{tag}>' for tag in tags)
    for html in (None, '', 'text<!--comment-->'):
        fragment = parse_fragment(html)
        assert tag_tokens(fragment) == element_structure(fragment) == ()
        assert tag_counts(fragment) == parent_child_counts(fragment) == {}
