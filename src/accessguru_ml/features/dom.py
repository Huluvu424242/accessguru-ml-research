"""Local, inert HTML-fragment DOM representation."""

from dataclasses import dataclass

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

AttributeValue = str | tuple[str, ...] | None


@dataclass(frozen=True)
class Node:
    """One node in parser preorder; parent is an earlier node index or None."""

    kind: str
    parent: int | None
    tag: str | None = None
    attributes: tuple[tuple[str, AttributeValue], ...] = ()
    text: str | None = None


@dataclass(frozen=True)
class Fragment:
    """Parsed nodes, distinguishing missing input from an empty string."""

    nodes: tuple[Node, ...]
    missing: bool


def parse_fragment(html: str | None) -> Fragment:
    """Parse locally using html.parser; no network, evaluation or rendering."""
    if html is None:
        return Fragment((), True)
    if not isinstance(html, str):
        raise TypeError('HTML fragment must be text or None')
    soup = BeautifulSoup(html, 'html.parser')
    nodes = []
    positions = {}
    for child in soup.descendants:
        parent = positions.get(id(child.parent))
        if isinstance(child, Tag):
            attributes = tuple((key, tuple(value) if isinstance(value, list) else value)
                               for key, value in child.attrs.items())
            positions[id(child)] = len(nodes)
            nodes.append(Node('element', parent, tag=child.name, attributes=attributes))
        elif isinstance(child, Comment):
            nodes.append(Node('comment', parent, text=str(child)))
        elif isinstance(child, NavigableString):
            nodes.append(Node('text', parent, text=str(child)))
    return Fragment(tuple(nodes), False)
