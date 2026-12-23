# Technische Python-APIs

Diese Referenz beschreibt ausschließlich generische, KI-unterstützt implementierte Bibliotheksfunktionen. Sie enthält keine Forschungsparameter, Versuchsplanung oder Ergebnisse. Die APIs sind über das installierte `accessguru_ml`-Paket importierbar.

## Vorhandene Schnittstellen

| Import | Eingabe | Ausgabe / Fehler |
| --- | --- | --- |
| `accessguru_ml.features.structural.extract_structural_features` | HTML-Fragment als `str` | Mapping mit `element_count`, `attribute_count`, `text_length`, `button_count`; leeres Fragment liefert Nullen |
| `accessguru_ml.splitting.groups.assert_disjoint_groups` | Zwei Iterables von Gruppen-IDs (`str`) | `None`; `ValueError` bei Überschneidung |

Die strukturellen Zähler basieren auf dem lokalen HTML-Parser. DOM-Text ist nicht zwingend sichtbarer Text; die Funktion trifft keine Barrierefreiheitsentscheidung.

## Synthetische Fixtures

Die Dateien in `tests/fixtures/` sind selbst erstellte technische Beispiele unter MIT. `button.html` ist eine einfache Struktur, `fragment.html` enthält lokale ID-Referenzen, Unicode und leere Attribute; `synthetic_records.jsonl` verwendet frei erfundene IDs und Gruppen. Das Schema ist nur eine technische Fixture, keine Zuordnung zum AccessGuru-Original. Fehler- und Grenzfälle können in Tests aus diesen Daten abgeleitet werden. Keine Originaldaten, Notebooks oder fachlichen Labelentscheidungen.

Neu entstehende APIs werden jeweils in dieser technischen Referenz ergänzt. Die Entscheidung über konkrete Verwendung und Parameter bleibt dem menschlichen Autor vorbehalten.

## Datenimport und Schema

`accessguru_ml.ingestion.records.read_jsonl(path)` liest lokale UTF-8-JSONL-Objekte, überspringt Leerzeilen und meldet ungültige Zeilen per `ValueError`. `read_csv(path, delimiter=...)` liest eine UTF-8-Tabelle als Text, ohne IDs numerisch umzudeuten; fehlende oder doppelte Spalten und unpassende Zeilenlängen werden abgelehnt.

`validate_records(records, schema=..., field_mapping=..., id_field=..., origin_field=...)` erwartet eine explizite Zuordnung kanonischer Felder auf Quellfelder und exakte Python-Typen. Die ID- und Herkunftsfelder sind verschiedene, nicht leere Strings; IDs müssen eindeutig sein. Das Ergebnis sind neue Mappings in Eingabereihenfolge. Unbekannte Quellfelder werden nicht übernommen; die Originale werden nicht verändert. Fehler enthalten die Zeilennummer. Die konkrete Zuordnung und Datenauswahl legt der Mensch fest.
