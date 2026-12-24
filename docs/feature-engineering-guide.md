# Praxisleitfaden: Datenaufbereitung und Feature Engineering

**KI-unterstützte technische Anwenderdokumentation.** Diese Seite erläutert die vorhandenen Bibliotheks-APIs anhand voneinander unabhängiger, frei erfundener Beispiele. Sie ist weder eine Notebook-Vorlage noch eine festgelegte Untersuchung. Auswahl, Reihenfolge, Filter, Merkmale, Parameter, Zielvariable, Experimente und Interpretation bleiben menschliche Eigenleistung. Die Rückgabewerte sind technische Sollbeispiele, keine Messungen an AccessGuru-Daten.

Siehe auch [Technische Python-APIs](technical-api.md), [Datenbeschreibung](datasets.md), [Feature Engineering](features.md) und [Methodik](methodology.md).

## 1. Quelldateien und Schnittstelle

Der dokumentierte [AccessGuru-Fork](https://github.com/Huluvu424242/AccessGuruLLM/tree/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/data) ist auf Commit `48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2` fixiert. Der Originaldatensatz stammt von Nadeen Fathallah, Daniel Hernández und Steffen Staab (2025), [AccessGuru, DaRUS](https://doi.org/10.18419/DARUS-5177), mit deklarierter Datenlizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Konkrete Dateien und Rechte Dritter sind gesondert zu prüfen; Details: [DATA_LICENSE.md](https://github.com/Huluvu424242/accessguru-ml-research/blob/master/DATA_LICENSE.md) und [THIRD_PARTY_NOTICES.md](https://github.com/Huluvu424242/accessguru-ml-research/blob/master/THIRD_PARTY_NOTICES.md).

| Datei unter `data/accessguru_dataset/` | Beschreibung laut Quelle |
| --- | --- |
| [Original_full_data_new.csv](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/data/accessguru_dataset/Original_full_data_new.csv) | Vollbestand annotierter Verletzungsfälle |
| [accessguru_sampled_semantic_violations.csv](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/data/accessguru_dataset/accessguru_sampled_semantic_violations.csv) | Semantische Stichprobe (55 Fälle laut README der Quelle) |
| [accessguru_sampled_syntax_layout_dataset.csv](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/data/accessguru_dataset/accessguru_sampled_syntax_layout_dataset.csv) | Stichprobe für die Evaluation des Ursprungsprojekts |

Aus den CSV-Kopfzeilen des fixierten Stands (geprüft am 24.12.2026) lassen sich folgende Feldrollen unterscheiden. Das ist noch keine verbindliche Zuordnung für die Forschung.

| Rolle | Vollbestand | Semantische Stichprobe | Syntax-/Layout-Stichprobe |
| --- | --- | --- | --- |
| Datensatzkennung | `id` | `#` | `id` |
| URL / Herkunft | `web_URL` | `webURL` | `webURL` |
| HTML | `affected_html_elements` | `Affected HTML` | `affectedHTMLElement(s)` |
| Typ / Annotation | `violation_name` | `Violation Type` | `violationnumberID` (Kennung; Bedeutung prüfen) |
| Kategorie | `violation_category` | nicht gesondert | `category` |
| Schweregrad | `violation_impact` | `Impact` | `impact` |
| Beschreibung | `violation_description` | `Description` | `description` |
| WCAG-Referenz | `wcag_reference` | nicht gesondert | nicht gesondert |
| Kontext | `supplementary_information` | nicht gesondert | `additional_info`, `Additional Context Needed` |

Die Stichproben sind nicht automatisch unabhängige Bestände; Überschneidungen und Herkunft müssen vor einer Aufteilung überprüft werden. Die URL-Kennung ist nicht zwangsläufig eine Website-Gruppenkennung. Der Vollbestand dokumentiert Verletzungen, nicht einen geprüften Bestand fehlerfreier Beispiele. Aus Annotationen darf kein Eingabefeature entstehen.

`data/baseline_two_dataset.csv` gehört zur separaten ACCESS-Baseline. Deren CSV-Kopf beginnt mit einem unbenannten Indexfeld, das unser strikter CSV-Reader ablehnt; zudem sind Lizenz und Schema gesondert zu prüfen. `prompts_support/` enthält Hilfsdateien des Ursprungsprojekts und ist keine zusätzliche Sammlung unabhängiger HTML-Beispiele.

Die Bibliothek lädt keine URLs automatisch. Originaldateien nach Rechteprüfung unverändert unter `data/raw/accessguru/` ablegen. Es gibt noch keinen quellenspezifischen automatischen Import; die Feldzuordnung bleibt explizit.

## 2. Import und Validierung

Modul: `accessguru_ml.ingestion.records`.

Ein fiktiver CSV-Inhalt (keine Originaldaten):

~~~csv
key,source,markup
001,demo-A,<p>Hallo</p>
002,demo-B,<p>Welt</p>
~~~

`read_csv(Path("demo.csv"), delimiter=",")` würde eine Liste von Dictionaries mit String-Werten liefern, darunter `{"key": "001", "source": "demo-A", "markup": "<p>Hallo</p>"}`. `read_jsonl(Path("demo.jsonl"))` liest stattdessen zeilenweise JSON-Objekte und erhält die JSON-Typen. Beide APIs erwarten lokale Dateien; `Path` stammt aus `pathlib`.

Ein unabhängiges API-Beispiel für die Validierung fiktiver Records:

~~~python
from accessguru_ml.ingestion.records import validate_records

validate_records(
    [{"key": "001", "source": "demo-A", "markup": "<p>Hallo</p>"}],
    schema={"id": str, "origin": str, "html": str},
    field_mapping={"id": "key", "origin": "source", "html": "markup"},
    id_field="id",
    origin_field="origin",
)
~~~

Erwartet: `[{"id": "001", "origin": "demo-A", "html": "<p>Hallo</p>"}]`. Die Zuordnung läuft von Ziel- zu Quellfeld, nicht umgekehrt. Leere/duplizierte IDs, leere Herkunft, fehlende Felder oder falsche Typen werden abgelehnt; Typkonvertierung erfolgt nicht automatisch.

## 3. Generische Aufbereitung und Gruppen

Modul: `accessguru_ml.preprocessing.transforms`. Die folgenden isolierten Aufrufe illustrieren die Verträge der Funktionen, keine Aufbereitungsstrategie für die Forschung.

| Beispielaufruf | Erwartete Wirkung |
| --- | --- |
| `filter_records([{"n": 1}, {"n": 2}], lambda r: r["n"] > 1)` | Nur `{"n": 2}` bleibt in der Ergebnisliste. |
| `fill_missing([{"a": None}, {"a": ""}], {"a": "x"}, protected=())` | `None` wird durch `"x"` ersetzt, der leere String bleibt erhalten. |
| `normalize_text([{"a": "e\\u0301"}], ["a"], form="NFC", protected=())` | Kombinierte Unicode-Zeichen werden zu `é` normalisiert. |
| `mark_duplicates([{"a": "x"}, {"a": "x"}], ["a"], marker="dup")` | Erste Zeile: `dup=False`; zweite: `dup=True`. Keine Löschung. |

Die Beispiele enthalten keine Identitätsfelder. Bei realen Records müssen ID und Herkunft entsprechend als `protected` übergeben werden. Alle vier Funktionen liefern neue Records.

Modul `accessguru_ml.splitting.groups`: `assert_disjoint_groups(["A"], ["B"])` liefert `None`; mit `["A"], ["A"]` entsteht ein `ValueError`. `grouped_split(records, id_field=…, group_field=…, origin_field=…, duplicate_field=…, test_fraction=…, seed=…)` liefert eine Liste aus `{"id": "...", "partition": "train"}` bzw. `"test"`. Die Parameter sind vom Aufrufer zu wählen. Ganze Gruppen werden zugeteilt; das Größenverhältnis bezieht sich auf Gruppen, nicht Zeilen, und Klassenabdeckung wird nicht garantiert. Ein boolescher Duplikatmarker ist keine gemeinsame Duplikat-ID; die zusammengehörenden Quellen müssen vorher als Gruppen modelliert werden.

Modul `accessguru_ml.augmentation.variants`: `training_variants(records, transform, id_field=…, origin_field=…, partition_field=…, parent_field=…, seed=…)` nimmt nur Trainingsrecords an. Ein technischer Callback `lambda row, rng: []` demonstriert den zulässigen Fall ohne neue Varianten: Ergebnis ist eine leere Liste. Liefert ein Callback eine Variante, verlangt die API eine neue ID, unveränderte Herkunft und Trainingspartition; die Eltern-ID wird bei Rückgabe ergänzt. Eine konkrete Veränderung oder Labelgültigkeit wird hier nicht vorgegeben. Varianten gehören niemals in Testdaten; innerhalb der Kreuzvalidierung nur in den Trainingsfold.

## 4. Struktur und Tag-Tokens

~~~python
from accessguru_ml.features.structural import extract_structural_features

extract_structural_features(
    '<div><button aria-label="OK">OK</button><button>Go</button></div>'
)
~~~

Erwartet:

~~~python
{"element_count": 3, "attribute_count": 1,
 "text_length": 4, "button_count": 2}
~~~

Die Textlänge zählt hier den mit `get_text(strip=True)` gewonnenen Text, nicht den sichtbaren Browsertext oder Accessible Name.

Für feinere Analysen verwendet `accessguru_ml.features.dom.parse_fragment(html)` eine lokale DOM-Zwischendarstellung. `parse_fragment(None).missing` ist `True`, `parse_fragment("").missing` ist `False`; beide haben keine Knoten. JavaScript und URLs werden niemals ausgeführt oder geladen.

Für das obige Fragment zeigen die APIs des Moduls `accessguru_ml.features.structural` unterschiedliche Sichtweisen:

| Aufruf (fragment = geparstes Beispiel) | Ergebnis |
| --- | --- |
| `tag_counts(fragment)` | `{"div": 1, "button": 2}` |
| `tag_tokens(fragment)` | `("<div>", "<button>", "</button>", "<button>", "</button>", "</div>")` |
| `parent_child_counts(fragment)` | `{("div", "button"): 2}` |
| `element_structure(fragment)` | Wurzel: Tiefe 0, zwei direkte Elementkinder; Buttons: Tiefe 1, keine Elementkinder. |

Pfad und Elternindex beziehen sich auf die Knotenfolge des lokalen Parsers; Text-/Kommentarknoten können Indizes zwischen Elementen belegen. Tupelschlüssel aus `parent_child_counts` müssen vor einem NamedEncoder in eindeutige String-Namen überführt werden.

## 5. Attribute und fehlende Werte

Modul: `accessguru_ml.features.attributes`. Fiktives Fragment:

~~~html
<img src="logo.png" alt=""><input id="name" aria-label="Name"><input id="ort">
~~~

| API auf dem geparsten Fragment | Erwartete Ausgabe |
| --- | --- |
| `attribute_counts(fragment)` | `{"src": 1, "alt": 1, "id": 2, "aria-label": 1}` |
| `attribute_presence(fragment, "alt")` | `{0: True, 1: False, 2: False}` |
| `attribute_values(fragment, "alt")` | `{0: ""}` |
| `attribute_value_counts(fragment, "id")` | `{"name": 1, "ort": 1}` |
| `element_attributes(fragment)` | Ein Attribut-Dictionary je Elementindex. |
| `aria_attributes(fragment)` | `{0: {}, 1: {"aria-label": "Name"}, 2: {}}` |

Leere und fehlende Attribute sind unterschiedlich. Ein Attributname allein erlaubt keine Barrierefreiheitsentscheidung. Rohwerte wie konkrete IDs oder URLs können zudem Herkunft verraten.

## 6. Text und lokale Referenzen

Modul: `accessguru_ml.features.text`.

- `tokenize("Datei speichern Datei")` → `("Datei", "speichern", "Datei")`.
- `text_statistics("a a b")` → `{"length": 5, "token_count": 3, "frequencies": {"a": 2, "b": 1}}`.
- `normalize("ÖL", form="NFC", casefold=True)` → `"öl"`.
- `element_texts(fragment)` gibt DOM-Text je Element zurück; `attribute_texts(fragment, names=["aria-label"])` gibt davon getrennte Attributtexte zurück.

Modul: `accessguru_ml.features.relations`.

~~~python
from accessguru_ml.features.relations import text_relations

text_relations("Datei speichern", "Datei öffnen")
~~~

Erwartet: `equal=False`, `left_in_right=False`, `right_in_left=False`, `jaccard=1/3` (ca. 0,333), `left_word_coverage=0.5` und `right_word_coverage=0.5`. Jaccard verwendet unterschiedliche gemeinsame Tokens geteilt durch die Vereinigungsmenge. Gerichtete Überdeckung verwendet die jeweilige Tokenmenge als Nenner. Leere Nenner ergeben 0. Die Funktion analysiert keine Synonyme und führt keine implizite Normalisierung durch.

Modul `accessguru_ml.features.references`, unabhängiges Fragment:

~~~html
<form><label for="x">Name</label><input id="x"></form>
~~~

`resolve_idrefs(fragment, attributes=["for"])` liefert genau eine Referenz mit `source=1`, `attribute="for"`, `token="x"`, `targets=(3,)`, `texts=("",)`, `status="unique"`. Der Labeltext liegt am Quellknoten, nicht am Ziel. Bei mehreren passenden IDs ist der Status `ambiguous`, ohne lokal vorhandene ID `unresolved`. Ein fehlender Zielknoten kann außerhalb des Snippets liegen. DOM-Text (auch unsichtbarer oder Script-/Style-Text) ist kein gerenderter sichtbarer Text; die Bibliothek berechnet keinen Accessible Name.

## 7. Benannte skalare Featuregruppen

Modul: `accessguru_ml.features.extractor`.

Eine `FeatureGroup` besteht aus Name, Schema (`FeatureSpec` mit exaktem Typ und Nullbarkeit) und einem Callback, der `GroupResult(features, intermediate)` zurückgibt. Beispiel einer synthetischen Ergebnisschnittstelle: `GroupResult({"n": 2}, {"tokens": ("a", "b")})` zu einem Gruppenschema `{"n": FeatureSpec(int, False)}`. Wird sie unter Gruppennamen `demo` registriert, liefert `FeatureExtractor([group]).extract(fragment)` das skalare Feature `{"demo.n": 2}` sowie die Tokens getrennt als Zwischenwerte. Fehlende, zusätzliche oder falsch typisierte Felder werden abgelehnt. Die tatsächliche Gruppe und der Callback sind nicht Teil dieses Beispiels.

## 8. Count, Binary, One-Hot und Dictionary-Encoding

Modul: `accessguru_ml.features.encoding.NamedEncoder`. Ein isoliertes Beispiel für das Encoding zweier frei erfundener Zähl-Dictionaries:

~~~python
from accessguru_ml.features.encoding import NamedEncoder

encoder = NamedEncoder("count")
encoder.fit([{"a": 2, "b": 1}, {"b": 3}], partition="train")
~~~

`encoder.feature_names()` liefert `("a", "b")`; `encoder.transform([{"a": 2, "b": 1}, {"b": 3}])` bildet eine CSR-Matrix der Form `(2, 2)`. Die folgende dichte Tabelle dient nur der Veranschaulichung:

| Datensatz | Count a | Count b | Binary a | Binary b |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2 | 1 | 1 | 1 |
| 2 | 0 | 3 | 0 | 1 |

Beim alternativen Modus `binary` werden Nichtnullwerte auf 1 abgebildet. Für `one_hot` müssen alle Records dieselben String-Felder besitzen. Beispiel `{"tone": "warm"}` und `{"tone": "cold"}`: Spalten `tone_cold`, `tone_warm`; Zeilen `(0, 1)` und `(1, 0)`. `dict` kann zusätzlich Zahlen mit solchen kategorialen Werten kombinieren; beispielsweise `{"n": 2, "tone": "warm"}` wird durch numerische und kategoriale Spalten repräsentiert.

Jeder Modus erhält eine eigene Instanz. `fit(..., partition="train")` ist genau einmal pro Instanz erlaubt; `transform` verwendet danach dasselbe Schema. Unbekannte Schlüssel/Kategorien werden ignoriert. Für Count/Binary sind ausschließlich endliche nichtnegative numerische Werte erlaubt. Nullable Werte benötigen eine explizite Behandlung; Namen dürfen kein `=` enthalten.

## 9. N-Gramme und TF-IDF

Modul: `accessguru_ml.features.vectorization.TextVectorizer`. Die API erhält entweder `input_kind="tokens"` (Liste oder Tupel von Tokens je Dokument) oder `input_kind="text"` (Strings mit Unicode-Worttokenisierung). Der folgende schematische Aufruf beschreibt die Schnittstelle, nicht die Auswahl der Forschungsparameter:

`TextVectorizer(mode=…, input_kind=…, ngram_range=…, min_df=…, max_df=…, max_features=…, vocabulary=…)`.

Ein davon unabhängiger technischer API-Check mit ausschließlich künstlichen Tokens und einem fest vorgegebenen Mini-Vokabular:

~~~python
from accessguru_ml.features.vectorization import TextVectorizer

vectorizer = TextVectorizer(
    mode="count", input_kind="tokens", ngram_range=(1, 1),
    min_df=1, max_df=1.0, max_features=None, vocabulary={"a": 0, "b": 1},
)
vectorizer.fit([["a", "a", "b"]], partition="train")
~~~

`vectorizer.feature_names()` ergibt `("a", "b")`; `vectorizer.transform([["a", "a", "b"]])` ergibt eine CSR-Matrix mit einer Zeile `(2, 1)`. Diese Parameter sind allein zur Erläuterung der Schnittstelle gewählt.

Die Tokenfolge `("<div>", "<button>", "</button>", "</div>")` enthält vier Unigramme und drei Bigramme:

| Bigramm | Count in diesem Fragment |
| --- | ---: |
| `<div> <button>` | 1 |
| `<button> </button>` | 1 |
| `</button> </div>` | 1 |

Der Count-Modus erfasst Häufigkeiten, TF-IDF zusätzlich die Gewichte anhand des Trainingskorpus. Als reines Zweidokument-Rechenbeispiel: Wenn ein Token einmal in jedem Dokument vorkommt, ist seine geglättete inverse Dokumenthäufigkeit 1; steht ein Token nur in einem der beiden Dokumente, ergibt sich `1 + ln(3/2)` vor der standardmäßigen L2-Normalisierung. Die endgültigen TF-IDF-Werte hängen vom gesamten Vokabular und der Norm des Dokuments ab. Kein LLM oder Embedding nötig.

`fit(records, partition="train")` erzeugt ausschließlich aus dem Trainingsbestand das Schema; `transform(records)` gibt die CSR-Matrix zurück und `feature_names()` die Spalten. Testdaten dürfen das Vokabular oder IDF nicht verändern. Neue Instanz je Trainingsfold. Die API bietet Wort-/Token-N-Gramme, keine automatisch erzeugten Zeichen-N-Gramme; für solche müssten passende Tokens explizit vorbereitet werden.

## 10. Gemeinsame numerische Featurematrix

Modul: `accessguru_ml.features.matrices`. `FeatureMatrix(matrix, row_ids, feature_names)` verbindet eine Sparse-Matrix mit eindeutigen Zeilen-IDs und Spaltennamen. `combine([block_a, block_b])` hängt Spalten horizontal an, sofern IDs und Reihenfolge identisch sind.

| ID (Metadatum) | Block A: a | Block A: b | Block B: c |
| --- | ---: | ---: | ---: |
| demo-1 | 2 | 1 | 0 |
| demo-2 | 0 | 3 | 1 |

Zwei fiktive Matrizen mit Dimensionen 2×2 und 2×1 ergeben hier 2×3. Abweichende ID-Reihenfolge, doppelte Spaltennamen oder Dimensionen verursachen einen Fehler; es gibt kein automatisches Umordnen. Spaltennamen können bei Bedarf vor dem Kombinieren eindeutig qualifiziert werden.

Die numerische Matrix (`block.matrix`) ist X; die Zeilen-IDs (`block.row_ids`) sind Metadaten. Eine separat zugeordnete Zielvariable y muss exakt dieselben Beispiel-IDs in derselben Reihenfolge abbilden. Für scikit-learn Decision Tree und Random Forest sind CSR-Features und String-Klassen grundsätzlich geeignet. Dieses Beispiel definiert absichtlich keine Klassen.

## 11. Persistenz und Reproduzierbarkeit

Die Bibliothek bietet folgende Schreib-/Lese-Paare:

| Modul / API | Format | Zweck |
| --- | --- | --- |
| `preprocessing.persistence.write_table / read_table` | Parquet + JSON | Tabellarische Zwischenstände |
| `features.matrices.write_npz / read_npz` | Sparse-NPZ + JSON | Numerische Featurematrizen |
| `features.matrices.write_csv` | CSV + JSON | Optionaler größenbeschränkter dichter Export |

Beispiel für die Form eines generischen, fiktiven NPZ-Schreibaufrufs (`block`, `root` und `source_checksums` sind dabei vorab bereitgestellte technische Eingaben, keine Forschungsdaten):

~~~python
write_npz(
    block, root=root, stage="processed/train", name="demo",
    source_version="synthetic-demo",
    source_checksums=source_checksums,
    parameters={"technical_example": True}, seed=None,
)
~~~

Ergebnis: Pfade zu `processed/train/demo.npz` und `processed/train/demo.npz.json` unter `root`. `read_npz(root=root, stage="processed/train", name="demo")` liefert Block und Metadaten nach Prüfsummen- und Schemaprüfung. `write_table` erwartet zusätzlich `id_columns` für vorhandene DataFrame-Spalten; `write_csv` zusätzlich `max_cells` als Schutz vor zu großem dichtem Export. Originale werden nicht überschrieben; existierende Ausgaben werden abgelehnt. Für echte Daten tatsächlichen Quellenstand, Eingabeprüfsummen, Parameter, Seed und ID-Zuordnung dokumentieren; keine unkontrollierte Veröffentlichung.

## 12. Technische Kontrollpunkte

- Rohdaten unverändert halten; fehlend, leer und 0 voneinander unterscheiden.
- Labels, Beschreibungen, WCAG-Annotationen, Quell-IDs und Herkunft nicht als Prädiktoren verwenden.
- Gemeinsame Herkunft und Duplikate über Trainings-/Testgrenzen ausschließen. Stichproben nicht blind zusammenführen.
- Datenabhängige Encoder und Vectorizer nur auf dem Training fitten; bei Kreuzvalidierung innerhalb jedes Trainingsfolds. Augmentation ebenfalls nur dort.
- Featurematrix, Spaltennamen und Zielvariablen über stabile IDs ausrichten.
- Fehlenden DOM- und Darstellungskontext nicht als semantischen Fehler interpretieren.
- Alle hier genannten Werte sind technische Beispiele; keine Featureauswahl, Modellbewertung oder Forschungsresultate.

Ein vorhandener [technischer Integrationstest](https://github.com/Huluvu424242/accessguru-ml-research/blob/master/tests/integration/test_pipeline_integration.py) zeigt das Zusammenspiel der APIs ausschließlich mit synthetischen Fixtures. Die [API-Referenz](technical-api.md) dokumentiert Verträge und Fehlerfälle. Die wissenschaftliche Untersuchung wird davon getrennt durch den menschlichen Autor erstellt.
