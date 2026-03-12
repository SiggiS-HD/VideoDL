# TASKS.md
# Zentrale Aufgabenliste für die Implementierung

Diese Datei steuert die gesamte Entwicklung des Projekts.

## Regeln für Codex

- Arbeite immer nur an **einer Aufgabe gleichzeitig**.
- Wähle die **erste offene Aufgabe** der aktuellen Phase.
- Erkläre vor jeder Implementierung zuerst den Plan.
- Ändere nur Dateien, die für die Aufgabe notwendig sind.
- Markiere erledigte Aufgaben mit `[x]`.
- Ergänze neue Teilaufgaben nur wenn unbedingt notwendig.

---

## Phase 1 – Initialisierung

Ziel: Projekt muss startfähig sein.

- [x] Projektstruktur erstellen
- [x] Virtuelle Umgebung `.venv` erstellen
- [x] `requirements.txt` anlegen
- [x] minimales `main.py` erzeugen

Akzeptanz:
- Projekt startet ohne Fehler

---

## Phase 2 – Grundgerüst

Ziel: Saubere Modulstruktur.

- [x] Ordner `app/` anlegen
- [x] `app/__init__.py` erstellen
- [x] `app/config.py` erstellen
- [x] Startfluss von `main.py` definieren

Akzeptanz:
- Einstiegspunkt funktioniert
- Module sind getrennt

---

## Phase 3 – Kernfunktion

Ziel: Hauptfunktion des Projekts.

- [x] Hauptfunktion implementieren
- [x] Benutzereingaben verarbeiten
- [x] Ergebnis erzeugen

Akzeptanz:
- Minimaler Workflow funktioniert

---

## Phase 4 – Stabilität

- [x] Eingaben validieren
- [x] Fehlerbehandlung ergänzen
- [x] Logging oder Statusmeldungen hinzufügen

---

## Phase 5 – Tests

- [x] `tests/` Ordner erstellen
- [x] Basistest implementieren

---

## Phase 6 – Dokumentation

- [x] README vervollständigen
- [x] Projektstruktur dokumentieren

---

## Phase 7 – Download

- [x] `yt-dlp` integrieren

---

## Phase 8 – Verbesserungen

- [x] Fortschrittsanzeige aus `yt-dlp` integrieren
- [x] Option „nur Audio herunterladen“ (ffmpeg im PATH)
- [x] Benutzerfreundliche Fehlertexte ergänzen
- [x] GUI um „Abbrechen“ und „Zielordner öffnen“ erweitern

---

## Phase 9 – Konfiguration

- [x] GUI-Konstanten zentralisieren (`app/config.py`)
- [x] Download-Defaults zentralisieren (`app/config.py`)
- [x] Timeouts/Retry-Parameter ergänzen
- [x] Pfad- und Dateinamensregeln zentralisieren
- [x] Logging-Konfiguration zentralisieren
- [x] Feature-Flags ergänzen
- [x] UI-Strings zentralisieren (Vorbereitung für Lokalisierung)
