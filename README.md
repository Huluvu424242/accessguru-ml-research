# AccessGuru ML Research

Wissenschaftliche Projektarbeit zum klassischen maschinellen Lernen für semantische Barrierefreiheitsverletzungen in HTML-Snippets. Vergleich von Decision Tree und Random Forest auf CPU. Keine LLMs, Embeddings oder externen KI-Dienste – auch nicht bei der Datenaufbereitung.

## Einstieg

Voraussetzungen: Git, Python 3.12 und [uv](https://docs.astral.sh/uv/). Das Lockfile ist im Gerüst noch nicht enthalten; `uv lock` erzeugt es beim ersten Setup mit Internetzugang. Vor dem ersten Push muss `uv.lock` eingecheckt sein.

```sh
uv python install 3.12
uv lock
uv sync --all-groups
uv run pytest
uv run ruff check .
uv run --group notebooks jupyter lab
uv run --group docs mkdocs serve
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
4. Workflow `Documentation` bei Bedarf manuell starten. CI und Dokumentationsprüfung laufen bei Pull Requests; die Veröffentlichung erfolgt auf `master`.

Die erwartete Adresse lautet https://huluvu424242.github.io/accessguru-ml-research/ (bei entsprechendem Repository und aktivierten Pages).

## Dokumentation und Vorlagen

- [Projektaufgabe](docs/projektaufgabe.md): Arbeitsentwurf gemäß HTWD-Vorlage.
- [Lehrposter](docs/lehrposter.md): inhaltliches Gerüst gemäß HTWD-Vorlage.
- [Methodik](docs/methodology.md), [Abgrenzung](docs/scope.md), [Ergebnisse](docs/results.md).
- Originale ODP-Vorlagen verbleiben separat bei den Studienunterlagen; keine Veröffentlichung fremder Gestaltungselemente.

## Lizenz

Eigener Code und eigene Dokumentation: MIT. Fremddaten sind davon ausgenommen (siehe [DATA_LICENSE.md](DATA_LICENSE.md)).
