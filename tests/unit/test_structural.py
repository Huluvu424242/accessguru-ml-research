from pathlib import Path

from accessguru_ml.features.structural import extract_structural_features


def test_structural_features():
    html = (Path(__file__).parents[1] / "fixtures" / "button.html").read_text(encoding="utf-8")
    assert extract_structural_features(html) == {
        "element_count": 1,
        "attribute_count": 1,
        "text_length": 8,
        "button_count": 1,
    }


def test_empty_snippet():
    assert all(value == 0 for value in extract_structural_features("").values())
