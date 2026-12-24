"""Illustrative deterministic features, not validated accessibility indicators."""

from collections import Counter, defaultdict
from dataclasses import dataclass

from bs4 import BeautifulSoup

from accessguru_ml.features.dom import Fragment


def extract_structural_features(html: str) -> dict[str, int]:
    """Count simple structural properties without inferring an error label."""
    soup = BeautifulSoup(html, "html.parser")
    tags = soup.find_all(True)
    return {
        "element_count": len(tags),
        "attribute_count": sum(len(tag.attrs) for tag in tags),
        "text_length": len(soup.get_text(strip=True)),
        "button_count": len(soup.find_all("button")),
    }


VOID_TAGS = frozenset({'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
                       'link', 'meta', 'param', 'source', 'track', 'wbr'})


@dataclass(frozen=True)
class ElementStructure:
    """Element index, tag path and depth with direct element child count."""

    index: int
    tag: str
    path: tuple[int, ...]
    depth: int
    child_count: int


def tag_tokens(fragment: Fragment) -> tuple[str, ...]:
    """Emit parser-tree opening and closing tokens; void elements have no close token."""
    children = defaultdict(list)
    for index, node in enumerate(fragment.nodes):
        if node.kind == 'element':
            children[node.parent].append(index)
    tokens = []
    stack = [(index, False) for index in reversed(children[None])]
    while stack:
        index, closing = stack.pop()
        tag = fragment.nodes[index].tag
        if closing:
            tokens.append(f'</{tag}>')
        else:
            tokens.append(f'<{tag}>')
            if tag not in VOID_TAGS:
                stack.append((index, True))
            stack.extend((child, False) for child in reversed(children[index]))
    return tuple(tokens)


def element_structure(fragment: Fragment) -> tuple[ElementStructure, ...]:
    """Return direct element child count, ancestor index path and zero-based depth."""
    counts = Counter(node.parent for node in fragment.nodes if node.kind == 'element')
    structure = {}
    for index, node in enumerate(fragment.nodes):
        if node.kind == 'element':
            parent_path = structure[node.parent].path if node.parent is not None else ()
            path = (*parent_path, index)
            structure[index] = ElementStructure(index, node.tag, path, len(path) - 1, counts[index])
    return tuple(structure.values())


def tag_counts(fragment: Fragment) -> dict[str, int]:
    """Count element tags, excluding text and comments."""
    return dict(Counter(node.tag for node in fragment.nodes if node.kind == 'element'))


def parent_child_counts(fragment: Fragment) -> dict[tuple[str, str], int]:
    """Count direct element-to-element relationships by parent and child tag."""
    return dict(Counter((fragment.nodes[node.parent].tag, node.tag) for node in fragment.nodes
                        if node.kind == 'element' and node.parent is not None))
