"""Verify fixture contracts without touching any original dataset."""

import json
from pathlib import Path

from accessguru_ml.features.structural import extract_structural_features

FIXTURES = Path(__file__).parents[1] / 'fixtures'


def test_fragment_fixture():
    html = (FIXTURES / 'fragment.html').read_text(encoding='utf-8')
    assert 'Größe' in html
    assert extract_structural_features(html)['element_count'] == 5


def test_record_fixture_contract():
    records = [json.loads(line) for line in (FIXTURES / 'synthetic_records.jsonl').read_text(
        encoding='utf-8').splitlines()]
    assert len({record['record_id'] for record in records}) == 3
    assert records[0]['source_id'] == records[1]['source_id']
    assert records[0]['html'] == records[1]['html']
    assert records[2]['html'] == ''
