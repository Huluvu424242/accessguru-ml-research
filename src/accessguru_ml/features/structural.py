"""Illustrative deterministic features, not validated accessibility indicators."""

from bs4 import BeautifulSoup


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
