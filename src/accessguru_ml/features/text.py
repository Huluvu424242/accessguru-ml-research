"""Generic DOM text access and explicit Unicode-aware statistics."""

import re
import unicodedata
from collections import Counter
from collections.abc import Iterable

from accessguru_ml.features.attributes import element_attributes
from accessguru_ml.features.dom import Fragment


def element_texts(fragment: Fragment) -> dict[int, str]:
    """Concatenate descendant text nodes in parser order; exclude comments, not CSS-hidden text."""
    chunks = {i: [] for i, node in enumerate(fragment.nodes) if node.kind == 'element'}
    for node in fragment.nodes:
        if node.kind == 'text':
            parent = node.parent
            while parent is not None:
                chunks[parent].append(node.text)
                parent = fragment.nodes[parent].parent
    return {i: ''.join(values) for i, values in chunks.items()}


def attribute_texts(fragment: Fragment, names: Iterable[str]) -> dict[int, dict[str, str]]:
    """Return explicitly selected present attribute texts separately from element text."""
    selected = set(names)
    return {i: {name: ' '.join(value) if isinstance(value, tuple) else value
                for name, value in attrs.items() if name in selected and value is not None}
            for i, attrs in element_attributes(fragment).items()}


def normalize(text: str, *, form: str, casefold: bool) -> str:
    """Normalize Unicode using caller-selected standard form and optional casefolding."""
    result = unicodedata.normalize(form, text)
    return unicodedata.normalize(form, result.casefold()) if casefold else result


def tokenize(text: str) -> tuple[str, ...]:
    """Unicode word runs (letters, digits and underscore); no locale-specific analysis."""
    return tuple(re.findall(r'\w+', text))


def text_statistics(text: str) -> dict:
    """Count code points, words and exact token frequencies without implicit normalization."""
    tokens = tokenize(text)
    return {'length': len(text), 'token_count': len(tokens), 'frequencies': dict(Counter(tokens))}
