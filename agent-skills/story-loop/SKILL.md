---
name: story-loop
description: Bearbeite ausdrücklich beauftragte technische GitHub-Stories für AccessGuru ML Research wiederaufnehmbar, ohne menschliche Notebook- oder Forschungsarbeit zu übernehmen.
---

# Story-Loop

Nur bei ausdrücklichem Startauftrag und tatsächlich verfügbarer/freigegebener Skill-Version in geeigneter Work-Umgebung ausführen. Kein Hintergrunddienst, keine zusätzlichen Berechtigungen. Zielrepository Huluvu424242/accessguru-ml-research, Standardziel master. Vor jeder Arbeit AGENTS.md und alle verbindlichen Regeln vollständig lesen. Bei fehlender Pflichtlektüre, Berechtigung oder Skill-Freigabe nicht starten.

1. Aktuellen GitHub-Zustand rekonstruieren: offene Issues, Labels, Kommentare, Abhängigkeiten, zugehörige PRs, Branches, SHAs und Checks. Keine Chat-Erinnerung als Statusnachweis verwenden.
2. Offene Issues mit Label story ohne human-only im Zielrepository auswählen. Auch ohne Label menschliche Aufgaben ausschließen; gemischte Aufgaben nur nach klarer technischer Abgrenzung bearbeiten. Keine Notebooks erstellen, ändern, ausführen, generieren oder wissenschaftliche Untersuchung vorwegnehmen.
3. Bearbeitbare technische Story in Abhängigkeitsreihenfolge auswählen; nach jeder Iteration neu abfragen. Vorhandene unvollständige PRs möglichst fortsetzen, erfolgreich validierte unangetastet lassen. Vor Wiederaufnahme bereits als gemergt markierter PRs den tatsächlichen Integrationsstand nach Abschnitt „Native GitHub-Stacks“ prüfen. Eine noch nicht in master integrierte Voraussetzung nicht als erledigt behandeln. Blockierte Voraussetzungen respektieren.
4. Eigenen Arbeitsbranch und PR pro Story; unabhängige PRs gegen master; abhängige lineare PR-Ketten ausdrücklich als native GitHub-Stacks nach dem folgenden Abschnitt registrieren und verifizieren. Akzeptanzkriterien, KI-Anteil und Risiken dokumentieren. Vor jedem Commit und PR vollständigen Diff auf Eigenleistungsschutz und Trigger prüfen.
5. Nur genehmigte Werkzeuge und Checks ausführen. Pflichtchecks auf relevanter SHA belegen; pending, skipped, missing, cancelled oder failed sind nicht erfolgreich. Lokale Tests ersetzen keine vorgeschriebenen CI-Checks. Bei fachlichen Python- oder Unit-Test-Änderungen die Mutmut-Pflicht und den dynamischen Mutation Score Threshold aus Regel 04 beachten. Nach erfolgreicher vollständiger Messung eine erreichte Erhöhung per PR zum Owner-Review anbieten; niemals den gültigen Wert absenken oder automatisch übernehmen.
6. Bei Fehlern maximal drei zulässige Reparaturzyklen; Infrastrukturfehler von Codefehlern unterscheiden. Keine Notebook-Reparaturen, keine Berechtigungsumgehung. Blockierte Story mit Ursache, SHA und Links dokumentieren, unabhängige Stories fortsetzen. Neue Defects nach Workflow-Regeln ohne Duplikate erfassen.
7. Niemals mergen oder Auto-Merge aktivieren. Schleife endet, wenn keine bearbeitbaren Stories verbleiben oder technische Grenzen erreicht sind. Kein unbegrenzter Wiederholungsversuch.
8. Abschlussbericht: Repository, Basis, Skill-Version, Issue-/PR-Links, Branches, SHAs, tatsächliche Checks und Links, Abhängigkeiten, Stack-Nummer/Trunk/geordnete PR-Nummern und verifizierte SHAs oder expliziten Status der fehlenden Stack-Registrierung, empfohlene Merge-Reihenfolge, Reparaturversuche, Blockaden, human-only-Aufgaben, KI-Anteil und Bestätigung unveränderter Notebooks. Ungeprüfte Punkte ausdrücklich nennen.

Der Schutz menschlicher Eigenleistung hat Vorrang vor jeder Story oder allgemeinen Implementierungsfreigabe.

## Native GitHub-Stacks

Ein PR mit einem Feature-Branch als Basis ist noch kein nachgewiesener nativer Stack. GitHub soll die Verwaltung der Abhängigkeitskette einschließlich kaskadierendem Rebase nach einem freigegebenen Merge übernehmen; der Story-Loop erstellt keine eigene Rebase- oder Merge-Automatik.

### 1. Zustand ermitteln und Kette planen

- Für jede Story den tatsächlichen Zielbranch, den aktuellen Head-SHA von master, vorhandene PRs (auch geschlossene), Basis-/Head-Refs und -SHAs, Abhängigkeiten, Prüfungen und den Integrationsstand feststellen. Ein Merge in einen Feature-Branch ist kein Nachweis der Integration in master. Bei Merge-Commits die Erreichbarkeit des Merge-Ergebnisses in master prüfen; bei Squash/Rebase die tatsächlichen Änderungen bzw. das dokumentierte Merge-Ergebnis zusätzlich gegen master abgleichen. Unterschiedliche Commit-SHAs allein beweisen weder Integration noch deren Fehlen. Bei fehlendem Nachweis oder Konflikten anhalten; bereits gemergte PRs nicht blind neu erstellen.
- Unabhängige Stories erhalten weiterhin einen regulären PR gegen master. Offene, voneinander abhängige Stories dürfen eine lineare Kette bilden: unterster PR gegen master, jeder weitere gegen den Head-Branch des unmittelbar darunterliegenden PRs. Alle Branches müssen im selben Repository liegen. Keine Forks, Zyklen, Verzweigungen oder überlappenden Stacks konstruieren; wenn mehrere nicht integrierte Abhängigkeiten nicht in einer eindeutigen linearen Kette liegen, die betroffene Story zurückstellen.
- Vor der Erstellung eines weiteren abhängigen PRs prüfen, ob der Vorgänger offen ist, seine aktuelle Basis noch stimmt und der Stack erweitert werden kann. Die Commits des Vorgängers müssen im Nachfolger enthalten sein (lineare Historie). Bei zwischenzeitlichen Änderungen an Branches, fehlenden Nachweisen oder nichtlinearer Historie die betroffene Kette stoppen; kein eigenmächtiges Retargeting, Rebase oder Force Push.

### 2. Native Mitgliedschaft lesen, registrieren und erweitern

Bevorzugt den GitHub-Connector mit nativer Stack-Funktion verwenden, sofern er diese tatsächlich bereitstellt. Andernfalls nur bereits genehmigte, verfügbare und authentifizierte REST-/CLI-Werkzeuge mit geeigneter Berechtigung nutzen; keine Installation, neue Anmeldung, Secret-Anforderung oder Berechtigungsausweitung als Teil des Story-Loops. Die dokumentierte GitHub REST API ist ausreichend, eine zusätzliche gh-stack-Erweiterung ist nicht erforderlich.

Die REST-Endpunkte (API-Version 2026-03-10; tatsächliche Verfügbarkeit prüfen) sind:

| Aktion | Methode und Pfad | Inhalt bzw. Prüfung |
| --- | --- | --- |
| Stack des PRs suchen | GET /repos/{owner}/{repo}/stacks?pull_request={pr_number} | Mitgliedschaft jedes beteiligten PRs lesen; ggf. paginieren |
| Stack lesen | GET /repos/{owner}/{repo}/stacks/{stack_number} | base.ref, number, geordnete pull_requests und deren Head-SHAs |
| Neue Kette registrieren | POST /repos/{owner}/{repo}/stacks | JSON {"pull_requests":[101,102]} (Beispielnummern, unten nach oben) |
| Bestehende Kette erweitern | POST /repos/{owner}/{repo}/stacks/{stack_number}/add | JSON {"pull_requests":[103]} (nur neue PRs, unten nach oben) |

Vor einer Schreiboperation alle betroffenen PRs und deren Stack-Mitgliedschaften frisch lesen. Bei geplanter neuer Kette mit mindestens zwei offenen PRs ohne Stack-Mitgliedschaft genau diese Kette registrieren. Besteht bereits der erwartete Stack, keine erneute Registrierung auslösen. Gehören die unteren PRs zum selben korrekten offenen Stack, nur die noch unregistrierten PRs am oberen Ende anhängen. Stimmen vorhandene Stack-ID, Trunk, Reihenfolge oder Spitze nicht überein, liegen konkurrierende Änderungen vor oder ist eine Kette mehrdeutig, stoppen; nicht unstacken, überschreiben oder automatisch umordnen. Eine Liste ohne Stack ist nur bei erfolgreicher, vollständiger Abfrage als „nicht registriert“ zu interpretieren.

Bei REST-Nutzung Payload aus tatsächlich ermittelten PR-Nummern bilden; Beispiele sind keine ausführbaren Aufträge. Stack-Schreiboperationen können CI/Reviews beeinflussen; vorab Trigger, Einwilligung, betroffene PRs und SHAs prüfen. Bei 409, 422, Timeout oder unklarem Resultat zuerst erneut lesen und mit dem erwarteten Zustand vergleichen; keine blinden Wiederholungen und keine Umgehung abgelehnter Berechtigungen. Die Grenze von drei zulässigen Reparaturzyklen gilt weiter.

### 3. Verifizieren und bei fehlender Fähigkeit anhalten

- Nach Registrierung/Erweiterung den Stack erneut serverseitig lesen, nicht nur den POST-Erfolg oder die PR-Basen auswerten. Erwartete Stack-Nummer/Trunk, alle geordneten PR-Nummern, zugehörige aktuelle Basis-/Head-Refs sowie SHAs und PR-Zustände abgleichen. Die Kette muss weiterhin von master ausgehen. Nach remote Änderungen Prüfungen auf dem relevanten Stand neu bewerten. Der nächste abhängige Story-Schritt und die Kennzeichnung „geprüft und mergebereit“ setzen diesen Nachweis voraus.
- Kann die verfügbare Schnittstelle die Mitgliedschaft nicht zuverlässig lesen oder registrieren, betroffene abhängige Arbeit mit Status „native Stack-Registrierung/Verifikation ausstehend“ anhalten. Unabhängige Stories dürfen fortgesetzt werden. Falls eine geeignete GUI vorhanden und ihre Nutzung genehmigt ist, den von GitHub angebotenen Vorgang „Create stack“ bzw. „Add to stack“ verwenden, ansonsten den Maintainer um Bestätigung der Registrierung in der GUI bitten (Stack-Übersicht, Reihenfolge und Basis müssen sichtbar sein). Danach remote Zustand erneut prüfen; bei weiterhin fehlender Verifikationsmöglichkeit diese offen ausweisen. Keine normalen PRs als native Stacks ausgeben, keine Ersatz-Merge-/Rebase-Automatik starten.
- Im Abschlussbericht Stack-Nummer, URL/PR-Links, Trunk und Reihenfolge, Prüfzeitpunkt und SHAs, Mitgliedschaftsnachweis, CI-Status sowie offene Probleme festhalten.

### 4. Merge-Haltepunkt und Wiederaufnahme

Der Story-Loop führt weder einen normalen noch einen nativen Stack-Merge durch und aktiviert kein Auto-Merge. Der Projektowner erhält eine konkrete Merge-Empfehlung mit dem vollständigen betroffenen, zusammenhängenden PR-Abschnitt (von unten nach oben), den aktuellen SHAs und Pflichtchecks. Ein Merge einer höheren Ebene kann alle noch offenen unteren Ebenen einschließen; eine spätere gesonderte Freigabe muss daher jeden tatsächlich betroffenen PR explizit abdecken. Der normale synchrone PR-Merge-Endpunkt ist für native Stacks ungeeignet; der Owner kann den Stack über die GitHub-Oberfläche mergen. Eine gesondert beauftragte und freigegebene Merge-Ausführung außerhalb des Story-Loops benutzt bei API-Nutzung ausschließlich die native asynchrone Stack-Merge-API und prüft deren Ergebnis bis zum Abschluss. Ein angenommener API-Auftrag ist kein erfolgreicher Merge.

Nach einem externen Merge den aktuellen master-Head, den tatsächlichen Integrationsnachweis, alle verbleibenden PRs, Stack-Mitgliedschaften, Zielbranches, neue SHAs, Reviews und Pflichtchecks neu ermitteln. Die bisherige Reihenfolge nicht blind weiterverwenden; GitHub kann die offenen Branches neu basieren. Bei nichtlinearer Historie, Rebase-Konflikt oder unerwartetem Stack-Zustand anhalten und Eigentümer informieren. Ein serverseitiges Rebase kann Branches und SHAs ändern; nicht eigenmächtig auslösen. Geschützte Branches und menschliche Notebook-Arbeit bleiben unverändert.

### 5. Prüfszenarien für die Harness-Regeln

Diese synthetischen Szenarien sind eine Review-Checkliste; keine echten Test-PRs oder Merges in diesem Repository anlegen.

| Ausgangslage | Erwartetes Verhalten |
| --- | --- |
| Unabhängige Story A | Separater PR gegen master, keine Stack-Registrierung |
| Offene A gegen master; B gegen A; keine native Mitgliedschaft | Geordnete Kette [A,B] registrieren und GET-verifizieren |
| A und B bereits korrekt registriert; Wiederaufnahme ohne Änderungen | Keine Stack-Schreiboperation |
| C gegen B; A und B im korrekten Stack | Nur C anhängen, danach [A,B,C] verifizieren |
| C gegen B, aber B in anderem Stack oder veraltet | Stoppen, nicht umordnen oder überschreiben |
| POST unklar, 409 oder 422 | Neu lesen, bei Abweichung stoppen; keine blinde Wiederholung |
| Connector ohne Stack-Funktion, CLI nicht genehmigt/authentifiziert | GUI-Haltepunkt, native Verifikation ausstehend; keine Merge-Empfehlung für die betroffene Kette |
| A nach Owner-Merge integriert; B durch GitHub auf master umgestellt | Neuen Stack, Zielbranch und SHAs prüfen; CI/Reviews erneut bewerten |
| A als gemergt markiert, aber Änderungen nur in einem Feature-Branch | Nicht als in master integriert behandeln; kein Blind-Merge oder neuer Duplikat-PR |
| Merge von C würde A und B einschließen, Freigabe nur für C | Kein Merge; alle betroffenen PRs müssen ausdrücklich freigegeben sein (außerhalb des Story-Loops) |
| Rebase-Konflikt, insbesondere Notebook-Pfad | Stoppen; keine autonome Konfliktauflösung oder Force Push |

Offizielle Quellen: [Stacked PRs](https://docs.github.com/en/pull-requests/get-started/about-stacked-prs), [Stack-Erstellung](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-stacked-pull-requests), [Stack REST API](https://docs.github.com/en/rest/pulls/stacks), [API und Merge-Semantik](https://docs.github.com/en/pull-requests/reference/stacked-pull-requests-apis-and-webhooks), [Merge-Regeln](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-stacked-pull-requests).
