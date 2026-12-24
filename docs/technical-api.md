# Technische Python-APIs

Diese Referenz beschreibt ausschließlich generische, KI-unterstützt implementierte Bibliotheksfunktionen. Sie enthält keine Forschungsparameter, Versuchsplanung oder Ergebnisse. Die APIs sind über das installierte `accessguru_ml`-Paket importierbar.

Der [Praxisleitfaden zur Datenaufbereitung und zum Feature Engineering](feature-engineering-guide.md) ergänzt diese Referenz um synthetische Anwendungsbeispiele.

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

## Persistenz für Zwischenstände

`accessguru_ml.preprocessing.persistence.write_table(frame, root=..., stage=..., name=..., id_columns=..., source_version=..., source_checksums=..., parameters=..., seed=...)` speichert ein DataFrame ohne impliziten Index als Parquet samt JSON-Metadaten. Zugelassen sind ausschließlich die in `data/README.md` vorgesehenen Zwischen-, Split-, Synthetic- und Processed-Stufen; Rohdatenpfade sind ausgeschlossen. Bereits vorhandene Artefakte werden nicht überschrieben; bei einem unvollständigen Schreibvorgang werden nur neu angelegte Dateien zurückgerollt. Metadaten enthalten Spalten und Typen, ID-Feldnamen, Zeilenzahl, Quelle, Eingabeprüfsummen, Parameter, Seed und SHA-256 der Parquet-Datei. Der Aufrufer übergibt die tatsächliche Provenienz.

`read_table(root=..., stage=..., name=...)` lädt Frame und Metadaten erst nach Prüfung der Prüfsumme und Schema-Konsistenz. Der Mensch entscheidet über Speicherung und Weitergabe.

## Parametrisierbare Transformationen

`accessguru_ml.preprocessing.transforms` enthält vier separat aufrufbare Funktionen für Records:

- `filter_records(records, predicate)` erhält die Reihenfolge; die übergebene Funktion entscheidet über die Auswahl und erhält eine Kopie.
- `fill_missing(records, replacements, protected=...)` ersetzt ausschließlich fehlende oder `None`-Werte; explizite leere Strings, 0 und False bleiben erhalten.
- `normalize_text(records, fields, form=..., protected=...)` normalisiert ausgewählte Strings in NFC, NFD, NFKC oder NFKD. Nichtstringwerte werden abgelehnt, fehlende Werte bleiben erhalten.
- `mark_duplicates(records, fields, marker=...)` kennzeichnet nur spätere exakte Übereinstimmungen auf ausgewählten hashbaren Feldern. Kein Löschen, keine Änderung von IDs oder Herkunft; fehlende Schlüsselfelder lösen `KeyError` aus.

Alle Funktionen erzeugen neue Record-Kopien. ID-/Herkunftsfelder sind bei Transformationen als `protected` anzugeben; die konkrete Auswahl bleibt beim Menschen. Die Duplikatmarkierung allein ist noch kein gruppierter Split.

## Gruppenbasierte Partitionierung

`accessguru_ml.splitting.groups.grouped_split(records, id_field=..., group_field=..., origin_field=..., duplicate_field=..., test_fraction=..., seed=...)` erzeugt eine deterministische Liste von ID-/Partition-Zuordnungen (`train`/`test`) in Eingabereihenfolge. Die Größenangabe bezieht sich auf Gruppen; Zeilenanzahl und Klassenabdeckung sind nicht garantiert. Gruppen, Herkunft und gegebenenfalls gemeinsame Duplikat-IDs dürfen zwischen Partitionen nicht überlappen. Ungültige IDs, zu wenige Gruppen oder eine unvereinbare Gruppenzuordnung werden abgelehnt. `duplicate_field=None` bedeutet, dass keine zusätzliche Duplikat-ID-Spalte geliefert wird; eine boolesche Duplikatmarkierung ist kein gültiger gemeinsamer Herkunftsschlüssel. Der Aufrufer ist für die korrekte Zusammenführung verwandter Quellen in Gruppen verantwortlich. Keine tatsächliche Partitionierung oder Parameterwahl für die Forschung.

## Algorithmische Trainingsvarianten

`accessguru_ml.augmentation.variants.training_variants(records, transform, id_field=..., origin_field=..., partition_field=..., parent_field=..., seed=...)` akzeptiert ausschließlich explizit als `train` markierte Records. Alle Eingaben werden vor dem ersten Callback validiert. Der lokale algorithmische Callback erhält eine unabhängige Record-Kopie und einen deterministisch initialisierten `random.Random`-Generator und liefert null oder mehr neue Records mit eindeutigen IDs. Herkunft und Trainingspartition müssen erhalten bleiben; ein Elternfeld wird automatisch ergänzt. Varianten werden separat zurückgegeben; Originale bleiben unverändert. Kein Einsatz generativer KI innerhalb der Pipeline, keine festgelegte Variantenstrategie, keine Labelentscheidungen. Die Anwendung innerhalb von Trainingsfolds bleibt dem menschlichen Autor überlassen.

## Lokale HTML-DOM-Zwischendarstellung

`accessguru_ml.features.dom.parse_fragment(html)` nutzt BeautifulSoup mit dem eingebauten `html.parser` ausschließlich lokal. `None` ist ein fehlender Wert (`Fragment.missing=True`), der leere String ein vorhandener leerer Wert; andere Typen werden abgelehnt. `Fragment.nodes` enthält eine unveränderliche Folge von `Node`-Werten in Parser-Preorder. `parent` verweist auf den Index eines früheren Elternknotens oder `None` bei Fragmentwurzeln. Elemente erhalten Parser-Tagname und geordnete Attribute; mehrwertige Parserattribute werden als Tupel gespeichert. Leere und fehlende Attribute bleiben unterscheidbar. Text und Kommentare sind eigene Knoten; HTML-Entitäten werden gemäß Parser aufgelöst. Die Darstellung bildet die reparierte Parserstruktur ab, nicht unveränderte Quellbytes oder einen Browser-DOM. JavaScript und referenzierte URLs werden nicht ausgeführt bzw. abgerufen. Text ist kein Nachweis sichtbarer Inhalte.

## Strukturmerkmale

`accessguru_ml.features.structural` erweitert die bestehende Zähler-API um `tag_tokens(fragment)` (öffnende und schließende Tokens in Parserbaum-Reihenfolge; Void-Elemente ohne schließenden Token), `tag_counts(fragment)` (Tag-Häufigkeiten), `element_structure(fragment)` (Elementindex, Pfad mit Vorfahren-Indizes, Wurzeltiefe 0, direkte Elementkinderzahl) und `parent_child_counts(fragment)` (Häufigkeiten direkter Tag-Paare). Text und Kommentare sind keine Elemente. Der Pfad ist ein Indexpfad innerhalb des Fragments, kein Browser-Selektor. Keine Entscheidung über Barrierefreiheit oder tatsächliche Featureauswahl.

## Attributmerkmale

`accessguru_ml.features.attributes` stellt `element_attributes(fragment)` (neue Attribut-Mappings je Elementindex), `attribute_presence(fragment, name)` (Bool je Element), `attribute_values(fragment, name)` (nur tatsächlich vorhandene Werte), `attribute_counts(fragment)` und `attribute_value_counts(fragment, name)` (Häufigkeiten) bereit. `aria_attributes(fragment)` selektiert generisch Parserattribute mit Präfix `aria-`. Fehlend, leer, mehrwertig und konkrete Attributwerte bleiben unterscheidbar. Keine Accessible-Name-Berechnung und keine WCAG-Entscheidung.

## Textinhalte und Textstatistiken

`accessguru_ml.features.text.element_texts(fragment)` sammelt DOM-Text je Element einschließlich Nachfahren in Parserreihenfolge, ohne Kommentare. Script-/Style- und unsichtbare Inhalte sind nicht automatisch ausgeschlossen; es handelt sich nicht um gerenderten sichtbaren Text. `attribute_texts(fragment, names)` liefert explizit gewählte vorhandene Attributtexte getrennt; Parser-Tupel werden mit Leerzeichen verbunden, `None` ausgelassen, leere Strings erhalten. `normalize(text, form=..., casefold=...)` normalisiert Unicode explizit und optional die Groß-/Kleinschreibung. `tokenize(text)` liefert Unicode-Wortläufe (`\w+`); `text_statistics(text)` zählt Codepunkte, Token und exakte Häufigkeiten ohne implizite Normalisierung. Keine konkrete Auswahl für die Untersuchung.

## Numerische Textbeziehungen

`accessguru_ml.features.relations.text_relations(left, right)` vergleicht zwei übergebene Strings anhand exakter Gleichheit, gerichteter Teilstringbeziehungen, Jaccard und gerichteter Überdeckung verschiedener Unicode-Worttokens. Jaccard = gemeinsame Token / Vereinigungsmenge; Überdeckung = gemeinsame Token / jeweilige Tokenmenge. Leere Nenner ergeben 0, leere Teilstrings gelten nicht als enthalten, fehlende Nichtstringwerte werden abgelehnt. Keine implizite Normalisierung, keine fachliche Verletzungsentscheidung.

## Lokale ID-Referenzen

`accessguru_ml.features.references.resolve_idrefs(fragment, attributes)` löst explizit gewählte Attribute (etwa ARIA-IDREFs oder `for`) als geordnete Leerzeichen-getrennte IDs lokal auf. Jeder `Reference`-Wert enthält Quellindex, Attribut, Token, geordnete Zielindizes, deren DOM-Texte und Status `unique`, `ambiguous` oder `unresolved`. Doppelte IDs bleiben als mehrere Ziele erhalten; fehlende Ziele bedeuten lediglich unbekannten Fragmentkontext, keine festgestellte Verletzung. Keine Netzabfragen, kein Accessible-Name-Verfahren.

## Modularer FeatureExtractor

`accessguru_ml.features.extractor.FeatureExtractor(groups)` kombiniert ausschließlich explizit übergebene `FeatureGroup`-Objekte. Eine Gruppe deklariert ihren Namen, ihr `schema` (`FeatureSpec` mit exaktem Typ `str`, `int`, `float` oder `bool` und `nullable`) und einen auf `Fragment` operierenden Callback, der `GroupResult(features, intermediate)` liefert. Benannte skalare Features werden als `gruppenname.merkmal` qualifiziert; doppelte Gruppennamen, mehrdeutige Feldnamen, fehlende/zusätzliche Merkmale und unpassende Typen werden abgelehnt. `FeatureResult` enthält stabile Feature-Namen und Schema sowie getrennte strukturierte Zwischenwerte je Gruppe. Nur HTML-DOM-Eingaben, keine Label-/Herkunftsmetadaten. Die Auswahl der Gruppen und der konkreten Merkmale ist menschliche Eigenleistung.

## Numerische Encoder

`accessguru_ml.features.encoding.NamedEncoder(mode)` unterstützt `binary` (nichtnegative numerische Werte werden zu 0/1), `count` (nichtnegative Werte bleiben erhalten), `dict` (DictVectorizer für gemischte numerische/kategorische Merkmale) und `one_hot` (OneHotEncoder für einheitliche explizit benannte String-Felder). `fit(records, partition="train")` ist ausschließlich auf explizit ausgewiesenen Trainingsdaten und einmal je Instanz erlaubt; für einen weiteren Trainingsfold ist eine neue Instanz nötig. `transform(records)` liefert CSR-Sparse-Matrizen; unbekannte Kategorien bzw. Dict-Schlüssel werden ignoriert. `feature_names()` liefert die stabilen Spaltennamen des Fits. Die Auswahl der Eingabefelder und Trainingspartition bleibt beim menschlichen Autor; keine IDs oder Zielwerte als Merkmale übergeben.

Numerische Binary-/Count-Werte müssen endlich sein. Leere Trainingseingaben und uneindeutige kodierte Spaltennamen sind Fehler; leere Transformations-Eingaben ergeben eine CSR-Matrix mit null Zeilen und den trainierten Spalten. Feature-Namen sind nicht leere Strings ohne `=` (reservierter DictVectorizer-Trenner).

## N-Gramm- und TF-IDF-Vectorizer

`accessguru_ml.features.vectorization.TextVectorizer(mode=..., input_kind=..., ngram_range=..., min_df=..., max_df=..., max_features=..., vocabulary=...)` verarbeitet entweder Tag-/sonstige Token-Sequenzen oder getrennte Textfelder (Unicode-Tokenisierung). Der Aufrufer wählt Count/TF-IDF, N-Gramm-Bereich und Vokabularparameter ausdrücklich; keine implizite Kleinschreibung. `fit(records, partition="train")` ist einmal je Instanz zulässig, `transform(records)` verarbeitet weitere Daten ohne neue Vokabeln oder IDF-Fit und liefert CSR. `feature_names()` liefert die FIT-Spalten; neue Fold-Instanz für jede Trainingsvalidierung. Keine konkrete Parameterwahl für die Forschung.

Token-Sequenzen dürfen keine leeren Tokens oder Tokens mit eingebettetem Whitespace enthalten (eindeutige N-Gramm-Grenzen). Leere Trainingsbatches sind Fehler; leere Transformationsbatches liefern null Zeilen bei unverändertem Spaltenschema und Datentyp.

## Numerische Featurematrizen und Persistenz

`accessguru_ml.features.matrices.FeatureMatrix(matrix, row_ids, feature_names)` verbindet numerische Sparse-Werte mit expliziten eindeutigen Zeilen-IDs und Spaltennamen. `combine(blocks)` kombiniert horizontal zu CSR, nur bei exakt gleicher Zeilen-ID-Reihenfolge und eindeutigen Spaltennamen. Keine Zielwerte, IDs oder Herkunft als Merkmalswerte einfügen; der Aufrufer muss diese Auswahl explizit sicherstellen.

`write_npz(block, root=..., stage=..., name=..., source_version=..., source_checksums=..., parameters=..., seed=...)` schreibt ausschließlich in `processed/train` oder `processed/test`, ohne vorhandene Dateien zu überschreiben. JSON-Sidecar enthält stabile IDs, Feature-Namen, Datentyp, SHA-256 der Matrix und dieselben expliziten Provenienzfelder wie die Parquet-API. `read_npz(...)` liefert Matrix und Metadaten; Prüfsumme, Datentyp, Dimension und eindeutige Namen werden validiert. `write_csv(..., max_cells=...)` bietet optional einen bewusst größenbeschränkten dichten Tabellenexport ohne IDs oder Zielwerte in der Matrix; für verlustfreien Roundtrip NPZ verwenden. Keine automatische Speicherung oder Verarbeitung von Forschungsdaten.

## Technische Integrationstests

`tests/integration/test_pipeline_integration.py` prüft ausschließlich kleine synthetische Fixtures: Import und explizites Schema, Transformation und Herkunft, Parquet-Roundtrip, reproduzierbaren gruppierten Split, Trainingsvarianten, DOM-/Featuregruppen, train-only Fit für Encoder und Vectorizer, stabiles gemeinsames Sparse-Schema und NPZ-Roundtrip samt Provenienz für beide Partitionen. Die ursprüngliche Fixture bleibt bytegleich. Die Testparameter und Testmerkmale dienen allein der Schnittstellenprüfung; sie sind keine Forschungsentscheidung. Keine Originaldaten, Notebooks, Modelltrainings oder wissenschaftliche Auswertung.
