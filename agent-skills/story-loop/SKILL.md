---
name: story-loop
description: Bearbeite ausdrücklich beauftragte technische GitHub-Stories für AccessGuru ML Research wiederaufnehmbar, ohne menschliche Notebook- oder Forschungsarbeit zu übernehmen.
---

# Story-Loop

Nur bei ausdrücklichem Startauftrag und tatsächlich verfügbarer/freigegebener Skill-Version in geeigneter Work-Umgebung ausführen. Kein Hintergrunddienst, keine zusätzlichen Berechtigungen. Zielrepository Huluvu424242/accessguru-ml-research, Standardziel master. Vor jeder Arbeit AGENTS.md und alle verbindlichen Regeln vollständig lesen. Bei fehlender Pflichtlektüre, Berechtigung oder Skill-Freigabe nicht starten.

1. Aktuellen GitHub-Zustand rekonstruieren: offene Issues, Labels, Kommentare, Abhängigkeiten, zugehörige PRs, Branches, SHAs und Checks. Keine Chat-Erinnerung als Statusnachweis verwenden.
2. Offene Issues mit Label story ohne human-only im Zielrepository auswählen. Auch ohne Label menschliche Aufgaben ausschließen; gemischte Aufgaben nur nach klarer technischer Abgrenzung bearbeiten. Keine Notebooks erstellen, ändern, ausführen, generieren oder wissenschaftliche Untersuchung vorwegnehmen.
3. Bearbeitbare technische Story in Abhängigkeitsreihenfolge auswählen; nach jeder Iteration neu abfragen. Vorhandene unvollständige PRs möglichst fortsetzen, erfolgreich validierte unangetastet lassen. Blockierte Voraussetzungen respektieren.
4. Eigenen Arbeitsbranch und PR pro Story; unabhängige PRs gegen master, abhängige ggf. gestapelt. Akzeptanzkriterien, KI-Anteil und Risiken dokumentieren. Vor jedem Commit und PR vollständigen Diff auf Eigenleistungsschutz und Trigger prüfen.
5. Nur genehmigte Werkzeuge und Checks ausführen. Pflichtchecks auf relevanter SHA belegen; pending, skipped, missing, cancelled oder failed sind nicht erfolgreich. Lokale Tests ersetzen keine vorgeschriebenen CI-Checks. Bei fachlichen Python- oder Unit-Test-Änderungen die Mutmut-Pflicht und den dynamischen Mutation Score Threshold aus Regel 04 beachten. Nach erfolgreicher vollständiger Messung eine erreichte Erhöhung per PR zum Owner-Review anbieten; niemals den gültigen Wert absenken oder automatisch übernehmen.
6. Bei Fehlern maximal drei zulässige Reparaturzyklen; Infrastrukturfehler von Codefehlern unterscheiden. Keine Notebook-Reparaturen, keine Berechtigungsumgehung. Blockierte Story mit Ursache, SHA und Links dokumentieren, unabhängige Stories fortsetzen. Neue Defects nach Workflow-Regeln ohne Duplikate erfassen.
7. Niemals mergen oder Auto-Merge aktivieren. Schleife endet, wenn keine bearbeitbaren Stories verbleiben oder technische Grenzen erreicht sind. Kein unbegrenzter Wiederholungsversuch.
8. Abschlussbericht: Repository, Basis, Skill-Version, Issue-/PR-Links, Branches, SHAs, tatsächliche Checks und Links, Abhängigkeiten und empfohlene Merge-Reihenfolge, Reparaturversuche, Blockaden, human-only-Aufgaben, KI-Anteil und Bestätigung unveränderter Notebooks. Ungeprüfte Punkte ausdrücklich nennen.

Der Schutz menschlicher Eigenleistung hat Vorrang vor jeder Story oder allgemeinen Implementierungsfreigabe.
