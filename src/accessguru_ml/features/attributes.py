"""Generic parser attribute properties, without accessibility decisions."""

from collections import Counter

from accessguru_ml.features.dom import AttributeValue, Fragment


def element_attributes(fragment: Fragment) -> dict[int, dict[str, AttributeValue]]:
    """Return a fresh attribute mapping per element (including empty mappings)."""
    return {i: dict(node.attributes) for i, node in enumerate(fragment.nodes)
            if node.kind == 'element'}


def attribute_presence(fragment: Fragment, name: str) -> dict[int, bool]:
    """Distinguish absent attributes from explicitly empty values."""
    return {i: name in attrs for i, attrs in element_attributes(fragment).items()}


def attribute_values(fragment: Fragment, name: str) -> dict[int, AttributeValue]:
    """Return only present values, including empty strings or tuples."""
    return {i: attrs[name] for i, attrs in element_attributes(fragment).items() if name in attrs}


def attribute_counts(fragment: Fragment) -> dict[str, int]:
    """Count attribute names by occurrence across elements."""
    return dict(Counter(name for attrs in element_attributes(fragment).values() for name in attrs))


def attribute_value_counts(fragment: Fragment, name: str) -> dict[AttributeValue, int]:
    """Count exact parser values for an explicit attribute name."""
    return dict(Counter(attribute_values(fragment, name).values()))


def aria_attributes(fragment: Fragment) -> dict[int, dict[str, AttributeValue]]:
    """Return attributes whose parser name starts with aria-, not a computed accessible name."""
    return {i: {name: value for name, value in attrs.items() if name.startswith('aria-')}
            for i, attrs in element_attributes(fragment).items()}
