# AccessGuru ML Research

**Status: Projektentwurf – noch keine empirischen Ergebnisse.**

Die Projektarbeit betrachtet ausgewählte syntaktische und semantische Barrierefreiheitsverletzungen in HTML. Im Mittelpunkt der vereinbarten [Projektziele](scope.md) stehen der Einfluss der verfügbaren Informationen (HTML-Snippets, DOM-Kontext und vollständige HTML-Dokumente), die Merkmalsrepräsentation und der mögliche Mehrwert klassischer ML-Verfahren gegenüber einer regelbasierten Referenz. Decision Tree und Random Forest bleiben zentrale Modelle; ein Vorteil von ML wird nicht vorausgesetzt.

Die [Projektaufgabe](projektaufgabe.md) und das [Lehrposter](lehrposter.md) folgen den bereitgestellten HTWD-Vorlagen. Die Inhalte sind Arbeitsentwürfe, keine von der Hochschule bestätigten Festlegungen. Die wissenschaftlichen Arbeitsentwürfe (einschließlich Forschungsfragen, Methodik und Lehrposter) werden durch den menschlichen Autor eigenständig an die aktualisierte Projektabgrenzung angepasst.

Die Untersuchung erfolgt lokal, ohne LLMs, Embeddings oder externe KI-Dienste (API oder Agenten Nutzung). Siehe [Abgrenzung](scope.md) und [Methodik](methodology.md).

ℹ️ **Nutzung von AI**: Zur Lösung programmiertechnischer Routine Aufgaben wie das Bereitstellen der Projektinfrastruktur und der technischen Umsetzung der Vorverarbeitung oder benötigter Pipelines wird generative KI verwendet, genauso wie zur Überarbeitung der textuellen Formulierungen. Ab dem Zeitpunkt 06.12.2026 ist dies ChatGPT 6.2 von OpenAI. 

ℹ️ **Rechtliche Aspekte**: Das als Basis verwendete Datenset wurde unter 
[Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) lizensiert 
und stammt ursprünglich von der Uni Stuttgart. Ich nutze die im github Projekt [AccessGuruLLM](https://github.com/NadeenAhmad/AccessGuruLLM) veröffentlichte Version.  
Die Projekteigner wünschen wie folgt zitiert zu werden:

  ```bibtex
  @inproceedings{fathallah2025accessguru,
  title     = {AccessGuru: Leveraging LLMs to Detect and Correct Web Accessibility Violations in HTML Code},
  author    = {Fathallah, Nadeen and Hernández, Daniel and Staab, Steffen},
  booktitle = {Proceedings of the 27th International ACM SIGACCESS Conference on Computers and Accessibility},
  series    = {ASSETS '25},
  year      = {2025},
  address   = {Denver, CO, USA},
  publisher = {ACM},
  numpages  = {22},
  doi       = {10.1145/3663547.3746360}
  }
  ```
Die Nutzung des Datensets soll wie folgt zitiert werden:
  ```bibtex
  @misc{fathallah2025accessgurudataset,
    title     = {AccessGuru},
    author    = {Fathallah, Nadeen and Hernández, Daniel and Staab, Steffen},
    year      = {2025},
    publisher = {DaRUS},
    doi       = {10.18419/DARUS-5177}
  }
  ```

Alle Drittanbieterrechte werden erläutert unter:
[THIRD_PARTY_NOTICES.md](https://github.com/Huluvu424242/accessguru-ml-research/blob/master/THIRD_PARTY_NOTICES.md)

Die eigene Software im Projekt wird unter MIT Lizenz gestellt. 
