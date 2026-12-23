import pytest

from accessguru_ml.features.attributes import attribute_counts
from accessguru_ml.features.dom import parse_fragment
from accessguru_ml.features.extractor import (
    FeatureExtractor,
    FeatureGroup,
    FeatureResult,
    FeatureSpec,
    GroupResult,
)
from accessguru_ml.features.structural import tag_counts, tag_tokens


def test_explicit_groups_schema_order_and_intermediate_values():
    def structural(fragment):
        return GroupResult({'count': sum(tag_counts(fragment).values())},
                           {'tokens': tag_tokens(fragment)})

    def attributes(fragment):
        return GroupResult({'count': sum(attribute_counts(fragment).values()),
                            'optional': None}, {})

    inner = FeatureSpec(int, False)
    optional = FeatureSpec(str, True)
    extractor = FeatureExtractor(iter([
        FeatureGroup('structure', {'count': inner}, structural),
        FeatureGroup('attributes', {'count': inner, 'optional': optional}, attributes),
    ]))
    result = extractor.extract(parse_fragment('<p id="x"><br></p>'))
    assert result == FeatureResult({'structure.count': 2, 'attributes.count': 1,
                                    'attributes.optional': None},
                                   {'structure': {'tokens': ('<p>', '<br>', '</p>')},
                                    'attributes': {}},
                                   {'structure.count': inner, 'attributes.count': inner,
                                    'attributes.optional': optional})
    assert list(result.features) == ['structure.count', 'attributes.count', 'attributes.optional']
    assert FeatureExtractor([]).extract(parse_fragment('')) == FeatureResult({}, {}, {})


def group(name='g', schema=None, result=None):
    return FeatureGroup(name, {'x': FeatureSpec(int, False)} if schema is None else schema,
                        lambda fragment: GroupResult({'x': 1} if result is None else result, {}))


@pytest.mark.parametrize('groups', [[group('')], [group('x.y')], [group(), group()]])
def test_group_name_errors(groups):
    with pytest.raises(ValueError, match='^Group name must be distinct, nonempty and unqualified$'):
        FeatureExtractor(groups)


@pytest.mark.parametrize('schema', [{'': FeatureSpec(int, False)}, {'x.y': FeatureSpec(int, False)},
                                    {'x': FeatureSpec(list, False)}])
def test_schema_errors(schema):
    with pytest.raises(ValueError, match='^Feature name or scalar type is invalid$'):
        FeatureExtractor([group(schema=schema)])


@pytest.mark.parametrize('result', [{}, {'extra': 1}, {'x': 1, 'extra': 2}])
def test_unexpected_schema(result):
    with pytest.raises(ValueError, match='^Group g has an unexpected feature schema$'):
        FeatureExtractor([group(result=result)]).extract(parse_fragment(''))


@pytest.mark.parametrize('value', [None, True, 1.0, '1'])
def test_exact_scalar_types_and_missing(value):
    with pytest.raises(ValueError, match='^Invalid type for feature g.x$'):
        FeatureExtractor([group(result={'x': value})]).extract(parse_fragment(''))


def test_nullable_values_must_still_match_type_when_present():
    spec = {'x': FeatureSpec(str, True)}
    assert FeatureExtractor([group(schema=spec, result={'x': ''})]).extract(
        parse_fragment('')).features == {'g.x': ''}
    with pytest.raises(ValueError, match='^Invalid type for feature g.x$'):
        FeatureExtractor([group(schema=spec, result={'x': 1})]).extract(parse_fragment(''))


def test_schema_snapshot_is_independent_of_caller_mutation():
    schema = {'x': FeatureSpec(int, False)}
    extractor = FeatureExtractor([group(schema=schema)])
    schema['new'] = FeatureSpec(str, True)
    assert extractor.extract(parse_fragment('')).schema == {'g.x': FeatureSpec(int, False)}
