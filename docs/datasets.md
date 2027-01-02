# Datensätze

Quelle: [AccessGuru](https://doi.org/10.18419/DARUS-5177). Die tatsächliche Version, Dateinamen, Felder, Lizenz und Prüfsummen werden beim Import erhoben.

| Datenstand | Zeilen | Spalten | Status |
| --- | --- | --- | --- |
| Original | offen | offen | nicht importiert |
| Semantische Auswahl | offen | offen | ausstehend |
| Bereinigter Bestand | offen | offen | ausstehend |
| Training / Test | offen | offen | ausstehend |
| Numerische Merkmale | offen | offen | ausstehend |

Originaldaten unverändert belassen. Für jedes Derivat Quelle, Verarbeitungsschritt, Parameter, Datum, Codeversion, Prüfsummen, Beispielzahl und Klassenverteilung dokumentieren. Gemeinsame Herkunft auch bei abgeleiteten Beispielen erhalten. Datenlizenz vor einer Veröffentlichung prüfen.


## Technischer Quellenbefund: `affected_html_elements` (02.01.2027)

**Status:** KI-unterstützte technische Dokumentation der Datenherkunft und des
Exportformats. Keine Entscheidung über die wissenschaftliche Untersuchung,
keine validierte Normalisierung und kein Ergebnisbericht. Die Auswahl der
Verarbeitungsschritte, Klassen und Experimente bleibt menschliche Eigenleistung.

### Quellenstand und Nachweis

| Gegenstand | Verifizierbare Referenz |
| --- | --- |
| Originalpublikation | Fathallah, Nadeen; Hernández, Daniel; Staab, Steffen (2025): *AccessGuru: Leveraging LLMs to Detect and Correct Web Accessibility Violations in HTML Code*, ASSETS '25. [DOI 10.1145/3663547.3746360](https://doi.org/10.1145/3663547.3746360) |
| Datensatz | Dieselben Autoren (2025): *AccessGuru*, DaRUS, [DOI 10.18419/DARUS-5177](https://doi.org/10.18419/DARUS-5177); [Datensatzseite, am 02.01.2027 als Version 2.0 eingesehen](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-5177) |
| Auf DaRUS referenzierter Quellstand | Software-Heritage-Identifikator in den DaRUS-Zitationsmetadaten, Anker `swh:1:rev:9e747881f5528e988998ff9b226ed085b8c0af6a`; [Git-Revision im Originalrepository](https://github.com/NadeenAhmad/AccessGuruLLM/tree/9e747881f5528e988998ff9b226ed085b8c0af6a) |
| Festgeschriebener Projektquellstand | [Archivierter Fork, Commit 48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2](https://github.com/Huluvu424242/AccessGuruLLM/tree/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2); [derselbe Commit im Originalrepository](https://github.com/NadeenAhmad/AccessGuruLLM/tree/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2) |

Die untersuchte Datei
`code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py`
wurde über den GitHub-Connector im Originalrepository bei beiden genannten
Revisionen und im festgeschriebenen Fork gelesen. Alle drei Zugriffe ergaben
denselben Git-Blob-SHA
`bade4d9b7a06a63221929fb82663acb20cdf3102`.
Damit ist der Dateiinhalt an diesen Stellen identisch; dies ist **kein**
Nachweis der Bytegleichheit des gesamten Repositorys oder des lokal vorliegenden
Datensatzes mit einer konkreten DaRUS-Datei.

Weitere Herkunfts- und Lizenzangaben stehen in den Dateien
`THIRD_PARTY_NOTICES.md`, `DATA_LICENSE.md` und `CITATION.cff` im Projektwurzelverzeichnis.
Der AccessGuru-Quellcode steht laut diesen Quellen unter MIT, der Datensatz
unter CC BY 4.0; Rechte an Drittinhalten bleiben gesondert zu prüfen.

### Entstehung der CSV-Zeile

Der syntaktische/layoutbezogene Detektor nutzt Playwright und lädt axe-core
**4.4.1** ([Quellcode, Zeilen 50–88](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L50-L88)).
Die Rückgabe von `axe.run` wird in der Funktion `main` verarbeitet.

| Quellstelle (festgeschriebener Fork) | Aussage |
| --- | --- |
| [Zeilen 116–138](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L116-L138) | Pro URL wird über die Liste `results['violations']` iteriert; pro Verstoßobjekt wird dessen Regel-ID ausgelesen. |
| [Zeile 137](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L137) | Alle `html`-Werte der enthaltenen `nodes` werden als eine Zeichenkette zusammengeführt. |
| [Zeilen 256–270](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L256-L270) | Ein Dictionary pro Verstoßobjekt erhält neben der Regel-ID die zusammengeführte Zeichenkette und wird zur Liste der Zeilen hinzugefügt. |
| [Zeilen 351–379](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L351-L379) | Die Dictionaries werden tabellarisch zusammengeführt, mit Metadaten angereichert und als `ExtendedData.csv` geschrieben. |

Der **entscheidende Originalcode** (MIT, Nadeen Fathallah, Copyright 2025)
in Zeile 137 lautet:

```python
html_code = ", ".join([node['html'] for node in violation['nodes']])
```

Der Befund ist durch die [identische Zeile in der von DaRUS referenzierten
Revision](https://github.com/NadeenAhmad/AccessGuruLLM/blob/9e747881f5528e988998ff9b226ed085b8c0af6a/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L137)
unabhängig vom eingefrorenen Fork belegbar.

Die Zuordnung zum Spaltennamen erfolgt in
[Zeile 264](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L264):

```python
'affected_html_elements': html_code,
```

**Gesicherter Befund:** Bei diesem Exportpfad ist eine Zeile ein
Verstoßobjekt (eine von axe-core für die betrachtete Seite gemeldete Regel),
nicht notwendigerweise ein einzelner betroffener HTML-Knoten.
Eine Zeile kann mehrere HTML-Repräsentationen der zugehörigen Knoten enthalten.
Das verwendete Trennmerkmal ist exakt `", "` (U+002C, Komma; danach U+0020,
ASCII-Leerzeichen). Es gibt in dieser Anweisung keine Maskierung,
Längenangaben oder sonstige Kennzeichnungen der ursprünglichen Elementgrenzen.
Die CSV-Quoting-Regeln schützen nur das äußere Feld innerhalb der Tabelle,
nicht die Grenzen der darin zusammengeführten Knoten.

Dieser Code schreibt `ExtendedData.csv`; er ist ein Beleg der
Zusammenführungslogik, nicht der vollständige Nachweis aller nachfolgenden
Verarbeitungsschritte bis `Original_full_data_new.csv`.

### Abgleich mit der Originaldokumentation

Die [README, Abschnitt Dataset Fields, Zeilen 167–189](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/README.md#L167-L189)
beschreibt die Zeile als Verstoß auf einer bestimmten Webseite und
`affected_html_elements` als HTML-Ausschnitt der betroffenen Elemente.
Sie spezifiziert das Trennmerkmal nicht ausdrücklich.

Das [Beispiel in Zeilen 191–217](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/README.md#L191-L217)
zeigt die Original-ID `700_0`, die Regel `color-contrast-enhanced` auf
`https://www.usa.gov/about-the-us` und drei durch Komma und Leerzeichen
verbundene Link-Snippets in einem Feld (siehe insbesondere Zeile 209).
Das Beispiel bestätigt die Form der zusammengesetzten Zeichenkette.
Es muss kein HTML-Drittinhalt aus dem Originaldatensatz in dieses Projekt
übernommen werden, um den technischen Befund zu belegen.

### Abgrenzung von `violation_count` und Zusatzinformationen

In [Zeile 259](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L259)
wird `violation_count` als `len(violations)` gesetzt, **nicht** als
`len(violation['nodes'])`. Der Wert zählt die Verstoßobjekte der URL,
nicht die HTML-Knoten dieser Zeile. Im README-Beispiel steht der Wert 4
neben drei Link-Snippets; der erläuternde Absatz in Zeile 217 ist
diesbezüglich missverständlich. Maßgeblich für die technische Bedeutung
ist die Implementierung. Die Spalte eignet sich nicht als Sollwert zur
Kontrolle einer eventuellen Fragmenttrennung.

Auch die Zuordnung von `supplementary_information` darf nicht pauschal
auf jeden getrennten Knoten übertragen werden. Beispielsweise übernimmt
der Code für Kontrastverstöße nur Daten aus dem ersten Knoten
([Zeilen 139–146](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L139-L146)).
Andere Zusatzinformationen werden aus mehreren Knoten gesammelt, etwa
Bildpfade ([Zeilen 148–173](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L148-L173))
oder vollständige Listen ([Zeilen 175–185](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L175-L185)).
Die resultierenden Informationen werden wiederum zu einem gemeinsamen
Feld verbunden ([Zeilen 250–266](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/code/AccessGuru/AccessGuruDetect/accessguru_detect_syntax_layout_violation.py#L250-L266)).
Eine knotenbezogene Zuordnung muss daher separat belegt werden.

### Grenzen der Rückumwandlung

Das bekannte Trennmerkmal ist nicht eindeutig: Komma und Leerzeichen
können im HTML selbst vorkommen (z. B. in Attributwerten, Text,
CSS-Werten, eingebettetem Code oder zwischen verschachtelten Elementen).
Synthetische Beispiele zur Erläuterung:

```html
<img alt="Haus, Garten">
<p><em>A</em>, <em>B</em></p>
```

Weder eine reine Trennung am Komma noch am exakten Trennmerkmal
`", "` garantiert korrekte Fragmente. Selbst die Einschränkung auf
`>, <` würde im zweiten Beispiel das zusammengehörige Element
zerschneiden. Eine HTML-Parser-Heuristik kann erkannte Trennstellen
innerhalb von Attributen oder geschlossenen Elternstrukturen ausschließen,
aber fehlende oder abgeschnittene Tags, mehrdeutige Grenzstellen und
nicht erhaltene DOM-Beziehungen lassen eine eindeutige Rekonstruktion
nicht generell zu. Ein Parser kann außerdem beim Reparieren von
Fragmenten die ursprüngliche Zeichenfolge verändern.

Eine technisch aufgeteilte Anzahl von Fragmenten ist daher nicht
automatisch die Anzahl der vom Originaldetektor gemeldeten Knoten,
nicht die Anzahl unabhängiger Verstöße und kein validierter
Datensatzumfang. Vorläufige heuristische Zählungen sind keine
verbindlichen Zielwerte für eine künftige Implementierung; sie
werden hier nicht als Untersuchungsergebnis festgeschrieben.

Auch die Regel-ID eines Verstoßobjekts ist nicht ohne Weiteres ein
fachlich validiertes Label für jedes isolierte Fragment: Regeln können
von Beziehungen zwischen Elementen oder vom Seitenkontext abhängen.
Eine Vergrößerung der Zeilenzahl erzeugt keine neuen unabhängigen
Webseiten oder unabhängigen Beobachtungen. Die vorhandenen Kategorien
und Klassen werden durch die reine Fragmentierung nicht neu definiert.

### Verfügbare Originalartefakte und offene Datenherkunft

Die am 02.01.2027 eingesehene DaRUS-Seite (Version 2.0, Abschnitt
Files) weist vier Dateien aus:

| Datei | Angabe der DaRUS-Seite |
| --- | --- |
| `Original_full_data_new.csv` | 3.585 Beobachtungen, 17 Variablen; MD5 `ec770d77e01369549282d81a1ddb3802` |
| `html_pages_async.zip` | Archiv der Webseiten |
| `semantic_html_pages_async.zip` | separates Archiv semantischer HTML-Beispiele |
| `element_screenshots.zip` | Archiv der Screenshots |

Die Prüfsumme ist eine **veröffentlichte Metadatenangabe**, keine
Prüfung einer lokalen Kopie und keine Sicherheitsgarantie. Erst ein
Abgleich der tatsächlich importierten Datei (einschließlich eigener
SHA-256-Prüfsumme, Dateigröße und Versionsangabe) erlaubt die Zuordnung
dieses Imports zum veröffentlichten Bestand. Die obige Status-Tabelle
wird durch diese Quellenangabe nicht als lokaler Importnachweis ausgefüllt.

Strukturierte vollständige axe-core-Ergebnisdateien mit ursprünglichen
`nodes`-Listen sind in dieser veröffentlichten Dateiliste nicht separat
aufgeführt. Das bedeutet nicht, dass die Autoren solche Ergebnisse
nicht besitzen oder an anderer Stelle bereitstellen. Archivierte
HTML-Dokumente ersetzen solche Ergebnisdateien nicht automatisch:
Ein erneuter Prüflauf müsste unter anderem Detektorversion,
Browserzustand, Ressourcen und dynamischen DOM-Kontext berücksichtigen
und ist keine garantierte Rekonstruktion des ursprünglichen Scans.

Der Quellcodebeleg gilt ausdrücklich für den **syntaktischen und
layoutbezogenen axe-core-Exportpfad**. Daraus folgt nicht, dass separat
erhobene semantische Verstöße dieselbe Listenstruktur oder
Serialisierung verwenden. Die README unterscheidet die Detektoren
([Zeilen 16–30](https://github.com/Huluvu424242/AccessGuruLLM/blob/48f472fb2c8cf9ddf6de238c1017d0b4ddef49f2/README.md#L16-L30)).
Die Aufbereitung unterschiedlicher Herkunftsarten ist getrennt zu
prüfen. Die Projektabgrenzung und der Ausschluss von visueller
Layoutanalyse werden durch diesen Quellenbefund nicht geändert.

### Offene technische Entscheidungen (kein Implementierungsauftrag)

Die folgenden Punkte dienen als Anforderungen und Prüfkriterien,
falls der Projektowner später eine Normalisierung beauftragt.
Sie legen keine konkrete Forschungsfrage, Filterung, Target-Auswahl
oder Auswertungsstrategie fest.

- Zunächst klären, ob verlustfreie strukturierte Originalergebnisse
  beschafft werden können; andernfalls die Grenzen einer
  ausdrücklich als heuristisch gekennzeichneten Trennung festhalten.
- Rohdaten unverändert bewahren; eine etwaige Normalisierung als
  separates versioniertes Derivat führen.
- Herkunft nachvollziehbar halten: ursprüngliche Zeilen-ID, URL bzw.
  Dokument-ID, gegebenenfalls eindeutige Fragment-ID und Reihenfolge,
  ursprüngliches Feld bzw. dessen unveränderte Referenz, Status der
  Trennung und Version der Transformationslogik. Fragmente nicht
  stillschweigend verwerfen, ergänzen oder als korrekt bestätigen.
- Zusammengehörige Fragmente, Duplikate und Varianten derselben
  Quelle bei späterer gruppierter Aufteilung berücksichtigen
  (siehe [Methodik](methodology.md)); Herkunfts- und Targetspalten
  nicht als versteckte Prädiktoren verwenden.
- Bei geänderter Beobachtungseinheit abgeleitete Features auf der
  tatsächlich gewählten Eingabe neu bestimmen; bestehende Merkmale
  nicht ungeprüft vom aggregierten Datensatz auf Fragmente übertragen.
- Zusatzinformationen nur mit belegbarer Zuordnung verwenden.
  Mehrdeutige, nicht als HTML interpretierbare, leere oder
  unvollständige Inhalte ausdrücklich kennzeichnen.
- Falls eine generische Parserfunktion entwickelt wird, technische
  Tests mit synthetischen Beispielen für einfache Trennung,
  eingebettete Trennzeichen, Verschachtelung, unvollständige Fragmente,
  Unicode und mehrdeutige Fälle vorsehen. Keine externen Ressourcen
  abrufen und kein JavaScript ausführen.

**Entscheidung offen:** Ob und in welcher Form der bestehende Bestand
normalisiert wird, entscheidet der menschliche Projektowner.
Die Dokumentation enthält weder eine fertige Notebook-Lösung noch
eine implementierte Trennung oder eine Bewertung von ML-Ergebnissen.
