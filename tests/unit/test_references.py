from accessguru_ml.features.dom import Fragment, Node, parse_fragment
from accessguru_ml.features.references import Reference, resolve_idrefs


def test_forward_backward_duplicate_multiple_and_missing_idrefs():
    fragment = parse_fragment(
        '<label for="f">Label</label><input id="f" aria-describedby="x y x z">'
                              '<span id="x">A<b>B</b></span><i id="x">C</i><b id="y">D</b>')
    assert resolve_idrefs(fragment, ['aria-describedby', 'for']) == (
        Reference(0, 'for', 'f', (2,), ('',), 'unique'),
        Reference(2, 'aria-describedby', 'x', (3, 7), ('AB', 'C'), 'ambiguous'),
        Reference(2, 'aria-describedby', 'y', (9,), ('D',), 'unique'),
        Reference(2, 'aria-describedby', 'x', (3, 7), ('AB', 'C'), 'ambiguous'),
        Reference(2, 'aria-describedby', 'z', (), (), 'unresolved'),
    )
    assert resolve_idrefs(fragment, []) == ()
    assert resolve_idrefs(fragment, ['for']) == (Reference(0, 'for', 'f', (2,), ('',), 'unique'),)


def test_empty_missing_and_case_sensitive_reference():
    fragment = parse_fragment(
        '<a id="X"></a><b aria-labelledby="x" aria-describedby="" for=" "></b>')
    assert resolve_idrefs(fragment, ['aria-labelledby', 'aria-describedby', 'for']) == (
        Reference(1, 'aria-labelledby', 'x', (), (), 'unresolved'),
    )
    assert resolve_idrefs(parse_fragment(''), ['for']) == ()
    assert resolve_idrefs(parse_fragment(None), ['for']) == ()


def test_tuple_and_none_parser_attributes():
    fragment = Fragment((Node('element', None, 'x', (('id', ('not', 'id')),)),
                         Node('element', None, 'p', (('id', ''), ('ref', None))),
                         Node('element', None, 'p', (('ref', ('not', 'id')),))), False)
    assert resolve_idrefs(fragment, ['ref']) == (
        Reference(2, 'ref', 'not', (), (), 'unresolved'),
        Reference(2, 'ref', 'id', (), (), 'unresolved'),
    )
