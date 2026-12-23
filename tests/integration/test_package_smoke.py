"""Technical smoke test of independently importable package APIs."""

import pytest

from accessguru_ml.features.structural import extract_structural_features
from accessguru_ml.splitting.groups import assert_disjoint_groups


@pytest.mark.integration
def test_package_apis_with_synthetic_input():
    assert_disjoint_groups(["synthetic-a"], ["synthetic-b"])
    assert extract_structural_features("<button>OK</button>") == {
        "element_count": 1,
        "attribute_count": 0,
        "text_length": 2,
        "button_count": 1,
    }
