# Datenverzeichnis

| Pfad | Zweck |
| --- | --- |
| raw/accessguru | unveränderte Originale |
| interim/filtered | gefilterte Beispiele |
| interim/cleaned | bereinigte Beispiele |
| interim/normalized | einheitliches Schema |
| synthetic | algorithmisch/manuell erzeugte Trainingsvarianten |
| splits | Zuordnung von Beispiel- und Herkunfts-IDs |
| processed/train, processed/test | numerische Merkmaltabellen |
| samples | kleine, selbst erstellte technische Beispiele |

Alle großen Datenpfade sind zunächst gitignoriert. Kleine geprüfte Metadaten können in `reports/` oder `docs/` versioniert werden. Bei Bedarf DVC/LFS bewusst einrichten, nicht blind `git add -f` verwenden. Originale nicht verändern. Keine Originaldaten im ZIP.
