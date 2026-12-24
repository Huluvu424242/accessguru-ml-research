# Projektabgrenzung

## Vereinbarte Projektziele

Das Projekt untersucht die Eignung klassischer ML-Verfahren für ausgewählte syntaktische bzw. strukturelle und semantische Barrierefreiheitsverletzungen in HTML. Der Einstieg erfolgt mit lokal erkennbaren syntaktischen Verstößen; kontextabhängige und semantische Verstöße erweitern den Untersuchungsrahmen. Layoutbezogene Verletzungen, Screenshots und visuelles Rendering bleiben ausgeklammert.

Neben dem Vergleich klassischer Modelle (insbesondere Decision Tree und Random Forest auf CPU) gehören drei Aspekte zum vereinbarten Projektziel:

- **Informationsgrundlage:** Beitrag isolierter HTML-Snippets, ihres DOM-Kontexts und vollständiger archivierter HTML-Dokumente.
- **Merkmalsrepräsentation:** Beitrag generischer Struktur- und Attributmerkmale, DOM-Beziehungen sowie statistischer Textmerkmale; Grenzen bei fehlendem semantischem oder externem Kontext.
- **Mehrwert von ML:** Vergleich mit einer regelbasierten Referenz für dieselbe Prüfaufgabe. Eindeutig durch Regeln erkennbare Verstöße dienen als Ausgangspunkt; ein zusätzlicher Nutzen von ML ist ergebnisoffen zu untersuchen, nicht vorauszusetzen.

Die Klassifikation bereits annotierter Verstöße und die Erkennung von Verstößen gegenüber fachlich geprüften fehlerfreien Gegenbeispielen bleiben getrennte Aufgaben. Die Übereinstimmung mit regelbasiert erzeugten Labels allein belegt keinen Mehrwert gegenüber dem ursprünglichen Prüfwerkzeug. Fehlende Annotationen gelten nicht automatisch als Fehlerfreiheit.

Die Infrastruktur soll die verschiedenen Informationsgrundlagen und generische, getrennte Featuregruppen bereitstellen, ohne die konkrete wissenschaftliche Auswahl, die Versuche oder deren Ergebnisse vorwegzunehmen. Regelbasierte Referenzentscheidungen und Ziel-Labels sind keine ML-Eingabemerkmale. Die Auswahl der Klassen, Merkmale, Modelle, Versuchsparameter, Evaluation und Schlussfolgerungen bleibt menschliche Eigenleistung in den Notebooks.

## Rahmenbedingungen

Nicht Bestandteil sind LLMs, Embeddings (vortrainiert oder selbst trainiert), neuronale Netze, Deep Learning, Vektordatenbanken, KI-APIs und GPU-Training. Dies gilt auch für Vorverarbeitung und Datenerweiterung. Gründe: begrenzte Hardware und Tokenkontingente, kein vorausgesetztes nachweislich geeignetes problemspezifisches Embedding, unverhältnismäßiger Trainingsaufwand und Orientierung am Lehrstoff.

Ein numerischer Merkmalsvektor ist hier eine explizit definierte Repräsentation und kein gelerntes Embedding.
