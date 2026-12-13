# Arbeitsregeln für KI-Assistenten – AccessGuru ML Research

Diese Datei ist der verbindliche Einstiegspunkt für alle KI-gestützten Arbeiten an diesem Repository. Das Projekt ist eine wissenschaftliche Arbeit zum klassischen maschinellen Lernen für HTML-Barrierefreiheit.

## Pflichtlektüre vor jeder Repository-Arbeit

Diese Datei und alle folgenden Dateien vollständig lesen, auch bei kleinen Änderungen und nach Wiederaufnahme eines Arbeitslaufs:

1. [Wissenschaftliche Eigenleistung](agent-rules/01-authorship.md)
2. [Workflow und Zusammenarbeit](agent-rules/02-workflow.md)
3. [Python-Architektur und Datenverarbeitung](agent-rules/03-architecture-data.md)
4. [Qualität, Reproduzierbarkeit und Dokumentation](agent-rules/04-quality-research.md)
5. [Sicherheit und Werkzeugketten](agent-rules/05-security-tooling.md)
6. [Skill: story-loop](agent-skills/story-loop/SKILL.md)

Bei fachlicher Arbeit zusätzlich README.md, docs/scope.md, docs/methodology.md, data/README.md und die betroffenen Konfigurationen und Fachtexte lesen.

## Unveränderliche Leitplanken

- Sämtliche Notebooks sind ausschließlich menschliche Eigenleistung. KI darf sie weder erstellen noch ändern noch ausführen oder deren Inhalte für den Menschen vorformulieren. Dies gilt unabhängig von Pfad, Dateiformat und Werkzeug. Die detaillierte Abgrenzung steht in Regel 01.
- KI-generierte Infrastruktur, generische Python-Bibliotheken, Tests und Harness sind erlaubt und transparent zu kennzeichnen. Sie dürfen die individuelle wissenschaftliche Untersuchung nicht vorwegnehmen.
- Ausschließlich klassische ML-Verfahren, insbesondere Decision Tree und Random Forest auf CPU. Keine LLMs, Embeddings, neuronalen Netze, Vektordatenbanken, KI-APIs oder GPU-Verarbeitung in der Forschungs-Pipeline. KI als Entwicklungsassistenz außerhalb der Pipeline ist davon getrennt.
- Rohdaten bleiben unverändert; Zwischenergebnisse sind nachvollziehbar und persistent; keine Datenleckage zwischen Trainings- und Testdaten.
- Qualität der Python-Unit-Tests verbindlich mit Mutmut absichern. Der Mutation Score Threshold steigt ausschließlich auf tatsächlich gemessene, vom Projektowner per PR akzeptierte Werte; Details in Regel 04.
- GitHub-Connector bevorzugen; keine direkten Änderungen an master oder release/*; kein Merge ohne gesonderten ausdrücklichen Auftrag.

Die Grenze der Eigenleistung darf nicht durch eine Story, einen Skill, eine allgemeine Implementierungsfreigabe oder eine technische Umgehung aufgeweicht werden. Bei Konflikten haben Sicherheit und Schutz der Eigenleistung Vorrang. Unklare Aufgaben an der betroffenen Stelle stoppen und dem Maintainer melden. Pflichtlektüre eines Skills ist keine Installation oder Ausführungsfreigabe.
