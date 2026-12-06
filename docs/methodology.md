# Methodik

1. Datenimport und EDA des vollständigen Bestands.
2. Filterung und dokumentierte Bereinigung; Duplikate und gemeinsame Herkunft identifizieren.
3. Geeignete fehlerfreie Beispiele fachlich prüfen und ihrer Herkunft zuordnen.
4. Gruppierter Train-Test-Split nach Website/Herkunft; Ziel ca. 2:1 und möglichst gute Klassenabdeckung. Verhältnis ist kein garantiertes Ergebnis.
5. Datenerweiterung nur für Training; Varianten derselben Quelle nicht über Gruppen verteilen.
6. Merkmalsextraktion mit gleicher Definition für Training und Test. Datenabhängige Transformationen ausschließlich auf Training fitten.
7. Hyperparameter nur anhand gruppierter Validierung im Training wählen. Bei Cross-Validation auch Augmentation und gelernte Transformationen innerhalb der jeweiligen Trainingsfolds durchführen.
8. Finaler Test mit identischen Testdaten für beide Modelle; Macro-F1, Accuracy, Precision, Recall und Konfusionsmatrix berichten. Vergleich mit einfacher Baseline vorsehen.

Random Seed und Split-IDs festhalten. Keine Auswahl von Merkmalen oder Hyperparametern anhand der finalen Testleistung.
