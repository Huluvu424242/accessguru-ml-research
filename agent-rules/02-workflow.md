# Workflow und Zusammenarbeit

- Kommunikation, Stories, Bugs und PR-Beschreibungen auf Deutsch; technische Bezeichner und Code dürfen Englisch bleiben.
- Repository, Zielbranch, aktuelle SHA, vorhandene Issues/PRs, Arbeitsbaum und relevante Regeln prüfen. Fremde Änderungen erhalten.
- Neue größere Funktionen als Story mit Nutzen, Umfang, Abhängigkeiten und prüfbaren Akzeptanzkriterien erfassen; Defects als Bug mit Fehlerbild, Ursache und Lösungsansatz. Vorhandene Issues wiederverwenden. Bei ausdrücklich beauftragten kleinen Infrastrukturänderungen ist ein direkt zugehöriger PR zulässig.
- Pro Story/Bug einen kurzlebigen Arbeitsbranch und PR; Standardziel master, release/* nur bei entsprechendem Auftrag. Kein dauerhafter develop-Branch. master und release/* sind als geschützte Zielbranches zu behandeln, unabhängig von der aktuell aktiven GitHub-Konfiguration. Direkte Commits, Löschungen und Force Pushes darauf sind verboten.
- PR enthält Ziel, Änderungen, KI-Anteil, Schutz der Eigenleistung, Prüfungen, Risiken und ggf. Closing-Keyword. Technische Dokumentation aktualisieren. Kein automatischer Merge oder Auto-Merge. Gesonderte ausdrückliche Freigabe für konkrete PRs erforderlich; offene Reviews und Pflichtprüfungen nicht umgehen.
- Arbeitsbranches nur nach Prüfung aktualisieren; bei gemeinsam genutzten Branches Rebase abstimmen, niemals ungesicherten Force Push verwenden. Konflikte mit Notebook-Dateien dem Menschen überlassen.
- Abhängige Stories können gestapelte PRs erhalten; Basis und Reihenfolge dokumentieren. Validierte PRs nicht unnötig verändern.
- Vor schreibenden GitHub-Aktionen mögliche Workflow-Trigger prüfen. Sicherheitsregel 05 beachten.
- Abschluss auf Deutsch mit Links, geänderten Dateien, geprüfter SHA, echten Prüfergebnissen, Blockaden und manuellen Schritten. Nicht geprüfte Änderungen nie als mergebereit darstellen.

Vorlagen und Prinzipien: ki-campus-companion-app (Clean Code und Tests), online-tools (modulare Regeln, Review-Haltepunkt und Security), taugts (Story-Loop und Wiederaufnahme). Plattformbezogene Flutter-, Android-, Browser- und JavaScript-Regeln sind nicht übernommen.
