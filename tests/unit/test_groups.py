import pytest

from accessguru_ml.splitting.groups import assert_disjoint_groups


def test_disjoint_groups():
    assert_disjoint_groups(["site-a"], ["site-b"])


def test_overlapping_groups_rejected():
    with pytest.raises(ValueError, match="overlap"):
        assert_disjoint_groups(["site-a"], ["site-a"])
