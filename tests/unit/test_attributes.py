from accessguru_ml.features.attributes import (
    aria_attributes,
    attribute_counts,
    attribute_presence,
    attribute_value_counts,
    attribute_values,
    element_attributes,
)
from accessguru_ml.features.dom import parse_fragment


def test_attribute_groups_missing_empty_and_multi_values():
    fragment = parse_fragment('a<div class="a b" aria-label="" title="Ä">'
                              '<input aria-label="Hi" title="Ä" disabled><span></span></div>')
    assert element_attributes(fragment) == {
        1: {'class': ('a', 'b'), 'aria-label': '', 'title': 'Ä'},
        2: {'aria-label': 'Hi', 'title': 'Ä', 'disabled': ''}, 3: {},
    }
    assert attribute_presence(fragment, 'aria-label') == {1: True, 2: True, 3: False}
    assert attribute_values(fragment, 'aria-label') == {1: '', 2: 'Hi'}
    assert attribute_presence(fragment, 'unknown') == {1: False, 2: False, 3: False}
    assert attribute_values(fragment, 'unknown') == {}
    assert attribute_counts(fragment) == {'class': 1, 'aria-label': 2, 'title': 2, 'disabled': 1}
    assert attribute_value_counts(fragment, 'title') == {'Ä': 2}
    assert attribute_value_counts(fragment, 'class') == {('a', 'b'): 1}
    assert attribute_value_counts(fragment, 'aria-label') == {'': 1, 'Hi': 1}
    assert aria_attributes(fragment) == {1: {'aria-label': ''}, 2: {'aria-label': 'Hi'}, 3: {}}
    assert attribute_value_counts(fragment, 'unknown') == {}
    result = element_attributes(fragment)
    result[1]['title'] = 'changed'
    assert attribute_values(fragment, 'title') == {1: 'Ä', 2: 'Ä'}


def test_aria_prefix_and_empty_fragments():
    fragment = parse_fragment('<p ARIA-HIDDEN="false" data-aria-label="x" role="button" aria="z">x')
    assert aria_attributes(fragment) == {0: {'aria-hidden': 'false'}}
    for html in (None, '', 'text<!--comment-->'):
        fragment = parse_fragment(html)
        assert element_attributes(fragment) == attribute_counts(fragment) == {}
        assert aria_attributes(fragment) == {}
        assert attribute_presence(fragment, 'id') == attribute_values(fragment, 'id') == {}
        assert attribute_value_counts(fragment, 'id') == {}
