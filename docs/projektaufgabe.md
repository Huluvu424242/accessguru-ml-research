# Projektaufgabe zum maschinellen Lernen

**Bearbeiter:** Thomas Schubert (weitere Bearbeiter ggf. ergänzen)

**Status:** Arbeitsentwurf nach `Vorlage_ProjektaufgabeMLMB.odp`.

## Datensatz

| Feld der Vorlage | Arbeitsstand |
| --- | --- |
| Fachliches Thema | Semantische Barrierefreiheitsverletzungen in HTML-Snippets |
| Spaltenzahl x Zeilenzahl | Offen – nach Import und Filterung ermitteln; Rohdaten und Merkmaltabelle getrennt ausweisen |
| Quelle | [AccessGuru-Datensatz](https://doi.org/10.18419/DARUS-5177), [Projekt](https://github.com/NadeenAhmad/AccessGuruLLM) |

## Aufgabenstellung

Ziele benennen:

- Eignung klassischer ML-Verfahren für ausgewählte semantische Barrierefreiheitsverletzungen untersuchen.
- Decision Tree und Random Forest anhand derselben Eingabedaten vergleichen.
- Klassifikation bekannter Fehler von Erkennung in unbekannten Snippets unterscheiden; Lokalisierung nur bei vorhandener geeigneter Annotation untersuchen.
- Grenzen der Aussagekraft bei fehlendem Kontext dokumentieren.

## Lösungskonzept

Vorgehen, wichtige Teilschritte benennen:

1. Originaldaten importieren und explorativ analysieren.
2. Semantische und anhand von HTML untersuchbare Fehler auswählen.
3. Daten bereinigen, Herkunft und Klassen dokumentieren; geeignete fehlerfreie Beispiele mit nachvollziehbarer Prüfung ergänzen.
4. Nach Websites bzw. gemeinsamer Herkunft in Training und Test aufteilen; Zielverhältnis 2:1, sofern machbar.
5. Ausschließlich Trainingsdaten algorithmisch erweitern; explizite Merkmale definieren und extrahieren.
6. Modelle trainieren, auf unveränderten Testdaten vergleichen und Ergebnisse diskutieren.

## Risiken / Probleme

- Unzureichende oder unausgewogene Klassenhäufigkeiten; fehlende Kontextinformationen.
- Data Leakage durch gemeinsame Websites, Duplikate oder abgeleitete Beispiele.
- Fehlerfreie Beispiele sind nicht allein durch Abwesenheit einer Annotation belegt.
- Datenlizenzen und tatsächliche Datenmenge noch nicht geprüft.
- Begrenzte CPU-/RAM-Ressourcen; keine LLMs, Embeddings, externen KI-Dienste oder GPU-Verarbeitung.
