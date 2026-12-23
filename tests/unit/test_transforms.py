import pytest

from accessguru_ml.preprocessing.transforms import (
    fill_missing,
    filter_records,
    mark_duplicates,
    normalize_text,
)


def test_filter_order_independence_and_no_original_mutation():
    rows = [{'id': 'a', 'items': [1]}, {'id': 'b', 'items': [2]}, {'id': 'c', 'items': [1]}]

    def predicate(row):
        row['items'].append(3)
        return row['items'][0] == 1

    result = filter_records(rows, predicate)
    assert result == [rows[0], rows[2]]
    result[0]['items'].append(4)
    assert rows[0]['items'] == [1]
    assert filter_records([], predicate) == []


def test_fill_missing_only_and_independent_replacements():
    rows = [{'id': 'a', 'text': None}, {'id': 'b', 'text': ''}, {'id': 'c', 'value': 0}]
    result = fill_missing(rows, {'text': '?', 'value': []}, protected=['id'])
    assert result == [{'id': 'a', 'text': '?', 'value': []},
                      {'id': 'b', 'text': '', 'value': []}, {'id': 'c', 'text': '?', 'value': 0}]
    result[0]['value'].append(1)
    assert result[1]['value'] == []
    assert rows[0] == {'id': 'a', 'text': None}


def test_protected_fields_rejected():
    with pytest.raises(ValueError, match='^Protected fields cannot be transformed$'):
        fill_missing([], {'origin': '?'}, protected=['origin'])
    with pytest.raises(ValueError, match='^Protected fields cannot be transformed$'):
        normalize_text([], ['id'], form='NFC', protected=['id'])


@pytest.mark.parametrize('form, text, expected', [('NFC', 'A\u0308', 'Ä'), ('NFD', 'Ä', 'A\u0308'),
    ('NFKC', '①', '1'), ('NFKD', '①', '1')])
def test_normalize_form_and_missing(form, text, expected):
    rows = [{'id': 'a', 'text': text, 'other': text}, {'id': 'b', 'text': None}, {'id': 'c'}]
    result = normalize_text(rows, iter(['text']), form=form, protected=['id'])
    assert result == [{'id': 'a', 'text': expected, 'other': text}, rows[1], rows[2]]
    assert rows[0]['text'] == text


def test_normalization_errors():
    with pytest.raises(ValueError, match='^Invalid Unicode normalization form$'):
        normalize_text([], ['text'], form='invalid', protected=[])
    with pytest.raises(ValueError, match='^Field text must be a string$'):
        normalize_text([{'text': 4}], ['text'], form='NFC', protected=[])


def test_mark_duplicates_keeps_ids_and_source():
    rows = [{'id': '1', 'origin': 'a', 'text': 'X', 'kind': 'a'},
            {'id': '2', 'origin': 'b', 'text': 'X', 'kind': 'b'},
            {'id': '3', 'origin': 'c', 'text': 'X', 'kind': 'a'}]
    result = mark_duplicates(rows, iter(['text', 'kind']), marker='duplicate')
    assert result == [rows[0] | {'duplicate': False}, rows[1] | {'duplicate': False},
                      rows[2] | {'duplicate': True}]
    assert 'duplicate' not in rows[0]


@pytest.mark.parametrize('fields, marker', [([], 'flag'), (['text'], '')])
def test_duplicate_argument_errors(fields, marker):
    with pytest.raises(ValueError, match='^Duplicate fields and marker must be specified$'):
        mark_duplicates([], fields, marker=marker)


def test_duplicate_marker_collision_and_missing_key():
    with pytest.raises(ValueError, match='^Duplicate marker already exists$'):
        mark_duplicates([{'text': 'x', 'flag': False}], ['text'], marker='flag')
    with pytest.raises(KeyError):
        mark_duplicates([{}], ['text'], marker='flag')
