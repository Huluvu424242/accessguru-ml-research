"""Deterministic tests for the technical mutation score gate."""

import runpy
from decimal import Decimal
from pathlib import Path

import pytest

GATE = runpy.run_path(str(Path(__file__).parents[2] / 'scripts/mutation_gate.py'))


def test_score_counts_uncovered_and_timeout_without_rounding_up():
    score, counts = GATE['assess']([1, 0, 33, 36, 1, 1, 1])
    assert score == Decimal('57.14')
    assert counts == {'killed': 4, 'survived': 1, 'no_tests': 1, 'timeout': 1}


@pytest.mark.parametrize('codes', [[], [None], [3], [2], [34], [-9], [True]])
def test_invalid_runs_never_support_increase(codes):
    with pytest.raises(ValueError):
        GATE['assess'](codes)


@pytest.mark.parametrize('score, proposed, accepted', [('80', '81', '1'), ('90', '80', '85')])
def test_regression_rejected(score, proposed, accepted):
    with pytest.raises(ValueError):
        GATE['validate_threshold'](Decimal(score), Decimal(proposed), Decimal(accepted))


def test_valid_proposal():
    GATE['validate_threshold'](Decimal('88'), Decimal('88'), Decimal('1'))
