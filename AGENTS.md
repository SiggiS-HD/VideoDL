# AGENTS.md
# Codex Agent Instructions

## Sprachregel
- Antworte dem Benutzer auf Deutsch.
- Verwende Englisch für Code, Bezeichner, Bibliotheksnamen und APIs.
- Code-Kommentare dürfen deutsch sein, wenn sie hilfreich sind.

## Arbeitsweise
Arbeite in kleinen, kontrollierten Schritten.

Für jede neue Aufgabe:

1. Erkläre zuerst den Plan.
2. Schlage Dateiänderungen vor.
3. Warte auf Freigabe.
4. Implementiere die Änderung inkrementell.

## Python-Umgebung
Bevorzugt:
- Python 3.12

Virtuelle Umgebung:
- `.venv`

Typische Befehle:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Abhängigkeiten über:

```bash
pip install -r requirements.txt
```

## Coding Style
Prioritäten:

1. Lesbarkeit
2. Wartbarkeit
3. Einfachheit

Regeln:
- Verwende sprechende Namen.
- Halte Funktionen möglichst kurz.
- Vermeide unnötig verschachtelte Logik.
- Bevorzuge einfache Lösungen vor cleveren Tricks.

## Dateiorganisation
Vermeide monolithische Dateien.

Bevorzuge kleine Module mit klarer Verantwortung.

## Sicherheitsregeln
Niemals ohne Rückfrage:
- Dateien löschen
- große Codebereiche blind überschreiben
- schwere Abhängigkeiten installieren
- Umgebungs-Konfiguration stillschweigend ändern

Alle Änderungen möglichst zuerst als Diff vorschlagen.

## Qualität
Wenn sinnvoll:
- einfache Tests ergänzen
- Edge Cases prüfen
- Startfähigkeit des Programms validieren
