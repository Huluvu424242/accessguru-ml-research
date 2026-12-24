"""Synthetic technical API compatibility tests, not a research experiment."""

import json

import numpy as np
import pandas as pd
import pytest
from pandas.testing import assert_frame_equal

from accessguru_ml.augmentation.variants import training_variants
from accessguru_ml.features.attributes import attribute_counts, attribute_values
from accessguru_ml.features.dom import parse_fragment
from accessguru_ml.features.encoding import NamedEncoder
from accessguru_ml.features.extractor import (
    FeatureExtractor,
    FeatureGroup,
    FeatureSpec,
    GroupResult,
)
from accessguru_ml.features.matrices import FeatureMatrix, combine, read_npz, write_npz
from accessguru_ml.features.references import resolve_idrefs
from accessguru_ml.features.relations import text_relations
from accessguru_ml.features.structural import tag_counts, tag_tokens
from accessguru_ml.features.text import element_texts
from accessguru_ml.features.vectorization import TextVectorizer
from accessguru_ml.ingestion.records import read_jsonl, validate_records
from accessguru_ml.preprocessing.persistence import read_table, write_table
from accessguru_ml.preprocessing.transforms import (
    fill_missing,
    filter_records,
    mark_duplicates,
    normalize_text,
)
from accessguru_ml.splitting.groups import grouped_split


@pytest.mark.integration
def test_technical_api_roundtrip_and_fit_isolation(tmp_path):
    # Deliberately tiny synthetic records, not selected scientific samples or labels.
    raw = [{'key': '01', 'source': 'A', 'markup': '<p id="t">Ä</p><b aria-labelledby="t">X</b>'},
           {'key': '02', 'source': 'A', 'markup': '<p id="t">Ä</p><b aria-labelledby="t">X</b>'},
           {'key': '03', 'source': 'B', 'markup': '<i id="t">B</i><b aria-labelledby="t">Y</b>'},
           {'key': '04', 'source': 'B', 'markup': '<i id="t">B</i><b aria-labelledby="t">Y</b>'}]
    path = tmp_path / 'fixture.jsonl'
    path.write_text('\n'.join(json.dumps(record) for record in raw), encoding='utf-8')
    original = path.read_bytes()
    records = validate_records(read_jsonl(path), schema={'id': str, 'origin': str, 'html': str},
                               field_mapping={'id': 'key', 'origin': 'source', 'html': 'markup'},
                               id_field='id', origin_field='origin')
    records = filter_records(records, lambda row: bool(row['html']))
    records = fill_missing(records, {'note': ''}, protected=('id', 'origin'))
    records = normalize_text(records, ['html'], form='NFC', protected=('id', 'origin'))
    records = mark_duplicates(records, ['html'], marker='duplicate')
    assert [row['duplicate'] for row in records] == [False, True, False, True]
    frame = pd.DataFrame(records)
    write_table(frame, root=tmp_path, stage='interim/normalized', name='fixture',
                id_columns=('id', 'origin'), source_version='synthetic', source_checksums={},
                parameters={'technical_test': True}, seed=9)
    restored, _ = read_table(root=tmp_path, stage='interim/normalized', name='fixture')
    assert_frame_equal(restored, frame)
    split_args = dict(id_field='id', group_field='origin', origin_field='origin',
                      duplicate_field='html', test_fraction=0.5, seed=9)
    assignments = grouped_split(records, **split_args)
    assert grouped_split(records, **split_args) == assignments
    partitions = {row['id']: row['partition'] for row in assignments}
    training = [row | {'partition': 'train'} for row in records if partitions[row['id']] == 'train']
    testing = [row for row in records if partitions[row['id']] == 'test']
    assert {row['origin'] for row in training}.isdisjoint(row['origin'] for row in testing)
    variants = training_variants(training, lambda row, rng: [row | {'id': row['id'] + '-variant'}],
                                 id_field='id', origin_field='origin', partition_field='partition',
                                 parent_field='parent', seed=9)
    assert [row['parent'] for row in variants] == [row['id'] for row in training]

    def group(fragment):
        refs = resolve_idrefs(fragment, ['aria-labelledby'])
        texts = element_texts(fragment)
        assert len(refs) == 1 and refs[0].status == 'unique'
        assert attribute_values(fragment, 'id')[0] == 't'
        assert text_relations(texts[refs[0].source], refs[0].texts[0])['equal'] is False
        return GroupResult({'n_tags': sum(tag_counts(fragment).values()),
                            'n_attrs': sum(attribute_counts(fragment).values())},
                           {'tags': tag_tokens(fragment)})

    extractor = FeatureExtractor([FeatureGroup('tech', {'n_tags': FeatureSpec(int, False),
                                'n_attrs': FeatureSpec(int, False)}, group)])
    train_results = [extractor.extract(parse_fragment(row['html'])) for row in training + variants]
    test_results = [extractor.extract(parse_fragment(row['html'])) for row in testing]
    encoder = NamedEncoder('count')
    train_features = [result.features for result in train_results]
    test_features = [result.features for result in test_results]
    with pytest.raises(ValueError, match='Fit requires training partition'):
        encoder.fit(test_features, partition='test')
    encoder.fit(train_features, partition='train')
    vectorizer = TextVectorizer(mode='tfidf', input_kind='tokens', ngram_range=(1, 1), min_df=1,
                                max_df=1.0, max_features=None, vocabulary=None)
    train_tags = [result.intermediate['tech']['tags'] for result in train_results]
    test_tags = [result.intermediate['tech']['tags'] for result in test_results]
    with pytest.raises(ValueError, match='Fit requires training partition'):
        vectorizer.fit(test_tags, partition='test')
    vectorizer.fit(train_tags, partition='train')
    names = vectorizer.feature_names()
    assert any(token not in names for token in test_tags[0])
    for stage, rows, features, tags in [('train', training + variants, train_features, train_tags),
                                         ('test', testing, test_features, test_tags)]:
        ids = tuple(row['id'] for row in rows)
        block = combine([FeatureMatrix(encoder.transform(features), ids, encoder.feature_names()),
                         FeatureMatrix(vectorizer.transform(tags), ids, names)])
        write_npz(block, root=tmp_path, stage=f'processed/{stage}', name='fixture',
                  source_version='synthetic', source_checksums={},
                  parameters={'technical_test': True}, seed=9)
        loaded, metadata = read_npz(root=tmp_path, stage=f'processed/{stage}', name='fixture')
        assert metadata['source_version'] == 'synthetic' and metadata['seed'] == 9
        assert loaded.row_ids == ids
        assert loaded.feature_names == block.feature_names
        np.testing.assert_array_equal(loaded.matrix.toarray(), block.matrix.toarray())
    assert vectorizer.feature_names() == names
    assert path.read_bytes() == original
