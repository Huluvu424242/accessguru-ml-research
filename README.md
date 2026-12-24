# AccessGuru ML Research

Wissenschaftliche Projektarbeit zum klassischen maschinellen Lernen für ausgewählte syntaktische und semantische Barrierefreiheitsverletzungen in HTML. Einstieg mit lokal erkennbaren syntaktischen Verstößen; Vergleich unterschiedlicher Informationsgrundlagen (Snippet, DOM-Kontext, vollständiges HTML), Featuregruppen und klassischer ML-Modelle, insbesondere Decision Tree und Random Forest auf CPU. Der mögliche Mehrwert gegenüber einer regelbasierten Referenz wird ergebnisoffen betrachtet. Keine LLMs, Embeddings oder externen KI-Dienste – auch nicht bei der Datenaufbereitung.

Die vereinbarten [Projektziele und Rahmenbedingungen](docs/scope.md) dokumentieren die erweiterte Ausrichtung. Die wissenschaftlichen Arbeitsentwürfe und Notebooks werden vom menschlichen Autor eigenständig daran angepasst.

## Einstieg

Voraussetzungen: Git, Python 3.12 und [uv](https://docs.astral.sh/uv/). Das eingecheckte `uv.lock` ermöglicht reproduzierbare Installationen. Änderungen an Abhängigkeiten erfordern eine bewusste Aktualisierung des Lockfiles.

```sh
uv python install 3.12
uv sync --locked --all-groups
uv run --locked pytest
uv run --locked ruff check .
uv run --group notebooks jupyter lab
uv run --locked --no-default-groups --group docs zensical serve
```

Für die technische Qualitätsprüfung ohne Notebook-Ausführung: `uv sync --locked --group dev`, `uv run --locked ruff check .`, `uv run --locked pytest --cov=accessguru_ml --cov-report=term-missing`. Die Tests unter `tests/unit` und `tests/integration` verwenden synthetische Fixtures. Coverage misst Zeilen und Verzweigungen; ein Mindestwert wird hier noch nicht erzwungen. Ruff schließt Notebook-Dateien ausdrücklich aus.

Mutationstests (Mutmut 3, CPU) prüfen ausschließlich `src/accessguru_ml` mit `tests/unit` in einem frischen temporären Verzeichnis ohne Notebooks. Lokal: `uv run --locked python scripts/mutation_gate.py --accepted <gültiger Wert auf master>` (bei erstmaliger Einführung 1). Der versionierte Vorschlag liegt in `configs/mutation-threshold.txt` (Prozent, zwei Dezimalstellen, abgerundet). Ausschließlich getötete Mutanten zählen positiv; überlebende, nicht abgedeckte und Timeouts zählen im Nenner mit. Leere, unvollständige, übersprungene oder technische Fehlerläufe werden abgelehnt. Jede Erhöhung ist ein Owner-Review-Vorschlag, kein automatischer Merge. CI vergleicht den Vorschlag mit dem aktuellen Wert auf `master` und der tatsächlichen Messung.

Die Dokumentation wird mit Zensical gebaut; `mkdocs.yml` bleibt als kompatible Konfigurationsdatei erhalten. Der lokale strikte Build erfolgt mit:

```sh
uv sync --locked --no-default-groups --group docs --python 3.12
uv run --locked --no-default-groups --group docs --python 3.12 zensical build --clean --strict
```

In Jupyter den Kernel der Projektumgebung auswählen. Falls nötig: `uv run --group notebooks python -m ipykernel install --user --name accessguru-ml --display-name "AccessGuru ML"`.

Die Notebooks in numerischer Reihenfolge bearbeiten. Die ersten beiden Dateien sind Platzhalter für die bereits erstellten eigenen Notebooks; diese können die Platzhalter ersetzen. Die übrigen sind Arbeitsgerüste, keine fertigen Untersuchungen.

## Daten

Siehe [Datenkonzept](data/README.md) und [Datenbeschreibung](docs/datasets.md). Originaldaten erst nach Prüfung der Nutzungsrechte unter `data/raw/accessguru/` ablegen. Große Daten werden standardmäßig nicht mit Git versioniert. DVC oder Git LFS können später bewusst eingeführt werden.

## GitHub

1. Leeres Repository `accessguru-ml-research` anlegen (ohne automatisch erzeugte README oder Lizenz).
2. ZIP entpacken und im Projektverzeichnis ausführen:

```sh
git init -b master
uv lock
git add .
git commit -m "Initialize AccessGuru ML research project"
git remote add origin https://github.com/Huluvu424242/accessguru-ml-research.git
git push -u origin master
```

3. In GitHub unter Settings → Pages → Build and deployment → Source **GitHub Actions** wählen.
4. Workflow `Documentation` bei Bedarf manuell starten. CI und Dokumentationsprüfung laufen bei Pull Requests. Nur auf `master` werden bei Push oder manuellem Start Pages-Artefakte hochgeladen und veröffentlicht; auf Feature-Branches erfolgt beim manuellen Start ausschließlich der Build.

Die erwartete Adresse lautet https://huluvu424242.github.io/accessguru-ml-research/ (bei entsprechendem Repository und aktivierten Pages).

## Dokumentation und Vorlagen

- [Projektaufgabe](docs/projektaufgabe.md): Arbeitsentwurf gemäß HTWD-Vorlage.
- [Lehrposter](docs/lehrposter.md): inhaltliches Gerüst gemäß HTWD-Vorlage.
- [Methodik](docs/methodology.md), [Abgrenzung](docs/scope.md), [Ergebnisse](docs/results.md).
- Originale ODP-Vorlagen verbleiben separat bei den Studienunterlagen; keine Veröffentlichung fremder Gestaltungselemente.

## Lizenz

Eigener Code und eigene Dokumentation: MIT. Fremddaten sind davon ausgenommen (siehe [DATA_LICENSE.md](DATA_LICENSE.md) und [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).
