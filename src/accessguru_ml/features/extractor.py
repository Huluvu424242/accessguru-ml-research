"""Composition of explicitly selected, schema-declared DOM feature groups."""

from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass

from accessguru_ml.features.dom import Fragment

Scalar = str | int | float | bool | None


@dataclass(frozen=True)
class FeatureSpec:
    value_type: type
    nullable: bool


@dataclass(frozen=True)
class GroupResult:
    features: Mapping[str, Scalar]
    intermediate: Mapping[str, object]


@dataclass(frozen=True)
class FeatureGroup:
    name: str
    schema: Mapping[str, FeatureSpec]
    compute: Callable[[Fragment], GroupResult]


@dataclass(frozen=True)
class FeatureResult:
    features: dict[str, Scalar]
    intermediate: dict[str, Mapping[str, object]]
    schema: dict[str, FeatureSpec]


class FeatureExtractor:
    """Compose groups on a DOM fragment only; no dataset metadata or labels accepted."""

    def __init__(self, groups: Iterable[FeatureGroup]):
        self._groups = tuple(FeatureGroup(group.name, dict(group.schema), group.compute)
                             for group in groups)
        names = set()
        for group in self._groups:
            if not group.name or '.' in group.name or group.name in names:
                raise ValueError('Group name must be distinct, nonempty and unqualified')
            names.add(group.name)
            for name, spec in group.schema.items():
                if not name or '.' in name or spec.value_type not in {str, int, float, bool}:
                    raise ValueError('Feature name or scalar type is invalid')

    def extract(self, fragment: Fragment) -> FeatureResult:
        features = {}
        intermediate = {}
        schema = {}
        for group in self._groups:
            result = group.compute(fragment)
            if set(result.features) != set(group.schema):
                raise ValueError(f'Group {group.name} has an unexpected feature schema')
            for name, spec in group.schema.items():
                value = result.features[name]
                if not (value is None and spec.nullable) and type(value) is not spec.value_type:
                    raise ValueError(f'Invalid type for feature {group.name}.{name}')
                qualified = f'{group.name}.{name}'
                features[qualified] = value
                schema[qualified] = spec
            intermediate[group.name] = dict(result.intermediate)
        return FeatureResult(features, intermediate, schema)
