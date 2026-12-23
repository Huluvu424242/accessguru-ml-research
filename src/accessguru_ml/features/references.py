"""Resolve explicit local DOM ID references without network or WCAG classification."""

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass

from accessguru_ml.features.attributes import element_attributes
from accessguru_ml.features.dom import Fragment
from accessguru_ml.features.text import element_texts


@dataclass(frozen=True)
class Reference:
    source: int
    attribute: str
    token: str
    targets: tuple[int, ...]
    texts: tuple[str, ...]
    status: str


def resolve_idrefs(fragment: Fragment, attributes: Iterable[str]) -> tuple[Reference, ...]:
    """Resolve whitespace-separated IDs locally, preserving ambiguities and missing context."""
    selected = set(attributes)
    elements = element_attributes(fragment)
    id_index = defaultdict(list)
    for index, attrs in elements.items():
        identity = attrs.get('id')
        if isinstance(identity, str) and identity:
            id_index[identity].append(index)
    texts = element_texts(fragment)
    result = []
    for index, attrs in elements.items():
        for attribute, value in attrs.items():
            if attribute not in selected or value is None:
                continue
            tokens = value.split() if isinstance(value, str) else value
            for token in tokens:
                targets = tuple(id_index[token])
                status = ('unresolved' if not targets else
                          'unique' if len(targets) == 1 else 'ambiguous')
                result.append(Reference(index, attribute, token, targets,
                                        tuple(texts[target] for target in targets), status))
    return tuple(result)
