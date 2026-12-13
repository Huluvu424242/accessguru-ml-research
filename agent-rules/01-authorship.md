# Wissenschaftliche Eigenleistung und KI-Abgrenzung

## Ausschließlich menschlicher Bereich

Der menschliche Autor erstellt alle Jupyter-Notebooks selbst. Für KI-Agenten gilt ein striktes Schreib- und Ausführungsverbot für sämtliche *.ipynb-Dateien und Notebook-Inhalte in anderen Formaten (z. B. Jupytext), unabhängig vom Verzeichnis. Dazu zählen leere Gerüste, Markdown- und Code-Zellen, Metadaten, Ausgaben, Umbenennungen, Löschungen, Formatierungen, Konfliktauflösungen, Konvertierungen und automatische Generierung. Auch bestehende Platzhalter bleiben unangetastet. KI darf Notebooks bei Bedarf lesend auf technische Schnittstellen prüfen, jedoch nicht ausführen, ergänzen oder korrigieren. Keine fertigen Zellen, kopierfertigen Notebook-Lösungen oder Ersatzskripte zur Umgehung dieser Grenze liefern, auch nicht im Chat.

Der Mensch entscheidet und dokumentiert insbesondere Forschungsfragen, Auswahl und Reihenfolge der Untersuchungsschritte, konkrete Filter-, Split- und Featureparameter, Experimente, Modellvergleich, Interpretation, Schlussfolgerungen und wissenschaftliche Darstellung. KI darf keine Ergebnisse erfinden oder wissenschaftliche Texte, Poster, Ergebnisberichte oder konkrete Versuchsauswertungen als menschliche Eigenleistung verfassen. Allgemeine fachliche Erklärungen, API-Dokumentation und Hinweise auf mögliche Fehler ohne fertige Notebook-Lösung sind zulässig.

## Erlaubte KI-Unterstützung

- Generische, importierbare Python-Funktionen und Klassen für Parsing, Datenbereinigung, Feature Engineering, Vektorisierung, Splitting, Augmentation, Training und Evaluation nach fachlicher Vorgabe; keine fest verdrahtete individuelle Untersuchung.
- Infrastruktur, uv-/Paketkonfiguration, technische Skripte, Tests mit synthetischen Beispielen, technische Dokumentation, Harness und Skills.
- Generische Schnittstellen für Persistenz, Validierung und Visualisierung; der Mensch wählt, parametrisiert und startet seine Untersuchung im Notebook.
- Technische Fehlersuche außerhalb der Notebooks; allgemeine Erklärung von Fehlermeldungen und dokumentierte Bibliotheks-APIs.

## Nachvollziehbarkeit und Prüfung

KI-Beiträge in PR-Beschreibung und Commit-Nachrichten ausdrücklich kennzeichnen (z. B. KI-unterstützt); keine menschliche Urheberschaft vortäuschen. Technische Beiträge und menschliche Forschungsarbeit getrennt halten. Die Herkunft bestehender Dateien nicht nachträglich ohne Belege behaupten. Vor jedem KI-Commit und vor PR-Erstellung den vollständigen Diff einschließlich Umbenennungen prüfen: keine Notebook-Pfade, keine notebookgenerierenden Änderungen, keine wissenschaftlichen Ergebnisartefakte. Bei vorhandenen menschlichen Notebook-Änderungen diese unangetastet lassen und nicht in KI-Commits aufnehmen. Gemischte Stories in klar getrennte technische und menschliche Aufgaben aufteilen; menschliche Aufgaben als human-only kennzeichnen, sofern das Label existiert, sonst deutlich im Issue dokumentieren und aus KI-Arbeitsläufen ausschließen. Keine automatische Label-Erstellung.

Diese Arbeitsregel ist eine organisatorische Schutzmaßnahme, kein technischer Nachweis alleiniger Urheberschaft. Git-Historie, separate Beiträge und transparente KI-Dokumentation unterstützen die Nachvollziehbarkeit; die Bewertungsvorgaben der Hochschule sind vom Menschen zu prüfen.
