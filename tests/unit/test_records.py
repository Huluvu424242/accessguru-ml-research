import pytest

from accessguru_ml.ingestion.records import read_csv, read_jsonl, validate_records


@pytest.mark.parametrize('content, expected', [
    ('\n{"a":1}\n \n{"b":"Ä"}\n', [{'a': 1}, {'b': 'Ä'}]), ('', []),
])
def test_read_jsonl(tmp_path, content, expected):
    path = tmp_path / 'input.jsonl'
    path.write_text(content, encoding='utf-8')
    assert read_jsonl(path) == expected
    assert path.read_text(encoding='utf-8') == content


@pytest.mark.parametrize('content, message', [('bad', 'Line 2: invalid JSON'),
                                             ('[]', 'Line 2: expected a JSON object')])
def test_invalid_jsonl(tmp_path, content, message):
    path = tmp_path / 'input.jsonl'
    path.write_text('{}\n' + content, encoding='utf-8')
    with pytest.raises(ValueError, match=message):
        read_jsonl(path)


def test_csv_preserves_ids_unicode_and_empty(tmp_path):
    path = tmp_path / 'input.csv'
    path.write_text('id;origin;value\n001;Ä;\n002;Ö;X\n', encoding='utf-8')
    assert read_csv(path, delimiter=';') == [
        {'id': '001', 'origin': 'Ä', 'value': ''}, {'id': '002', 'origin': 'Ö', 'value': 'X'}]


@pytest.mark.parametrize('content, message', [
    ('', 'Missing or duplicate CSV headers'),
    ('a,a\nx,y', 'Missing or duplicate CSV headers'),
    ('a,\nx,y', 'Missing or duplicate CSV headers'),
    ('a,b\nx', 'CSV row length does not match header'),
    ('a,b\nx,y,z', 'CSV row length does not match header')])
def test_bad_csv(tmp_path, content, message):
    path = tmp_path / 'input.csv'
    path.write_text(content, encoding='utf-8')
    with pytest.raises(ValueError, match=f"^{message}$"):
        read_csv(path, delimiter=',')


def validate(rows, **kwargs):
    settings = {'schema': {'id': str, 'origin': str, 'value': int},
                'field_mapping': {'id': 'i', 'origin': 'o', 'value': 'v'},
                'id_field': 'id', 'origin_field': 'origin'}
    return validate_records(rows, **(settings | kwargs))


def test_valid_rows_preserve_order_and_origin():
    rows = [{'i': '001', 'o': 'a', 'v': 1, 'other': 3}, {'i': '002', 'o': 'a', 'v': 0}]
    assert validate(rows) == [{'id': '001', 'origin': 'a', 'value': 1},
                              {'id': '002', 'origin': 'a', 'value': 0}]
    assert rows[0] == {'i': '001', 'o': 'a', 'v': 1, 'other': 3}
    assert validate([]) == []


@pytest.mark.parametrize('settings', [
    {'field_mapping': {'id': 'i'}}, {'field_mapping': {'id': 'i', 'origin': 'i', 'value': 'v'}},
    {'origin_field': 'id'}, {'id_field': 'value'}, {'origin_field': 'value'},
])
def test_invalid_schema_or_mapping(settings):
    message = ("Mapping must cover the schema one-to-one" if "field_mapping" in settings
               else "Distinct string ID and origin fields are required")
    with pytest.raises(ValueError, match=f"^{message}$"):
        validate([], **settings)


@pytest.mark.parametrize('rows, message', [
    ([{'i': 'a', 'o': 'b'}], 'Row 1: missing or invalid field value'),
    ([{'i': 'a', 'o': 'b', 'v': True}], 'Row 1: missing or invalid field value'),
    ([{'i': ' ', 'o': 'b', 'v': 1}], 'Row 1: empty ID/origin or duplicate ID'),
    ([{'i': 'a', 'o': ' ', 'v': 1}], 'Row 1: empty ID/origin or duplicate ID'),
    ([{'i': 'a', 'o': 'b', 'v': 1}]*2, 'Row 2: empty ID/origin or duplicate ID'),
])
def test_invalid_rows(rows, message):
    with pytest.raises(ValueError, match=message):
        validate(rows)


def test_csv_preserves_embedded_crlf(tmp_path):
    path = tmp_path / 'input.csv'
    path.write_bytes(b'id,text\r\n001,"first\r\nsecond"\r\n')
    assert read_csv(path, delimiter=',') == [{'id': '001', 'text': 'first\r\nsecond'}]
