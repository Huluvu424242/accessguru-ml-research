# Feature Engineering

Die numerische Repräsentation erfolgt deterministisch und ohne Embeddings. Mögliche Merkmalsgruppen: HTML-Struktur, Attribute, Barrierefreiheitsattribute, Textstatistiken und Beziehungen zwischen Elementen.

Das Beispielmodul `features/structural.py` illustriert elementare Zählmerkmale. Es ist keine fachlich validierte Merkmalsauswahl.

Für jedes spätere Merkmal Definition, Datentyp, Wertebereich, Umgang mit fehlenden Informationen, fachliche Motivation und mögliche Leakage-Risiken dokumentieren. Fehlerlabels, WCAG-Annotationen und daraus abgeleitete Informationen dürfen nicht unbeabsichtigt als Eingabemerkmale dienen.
