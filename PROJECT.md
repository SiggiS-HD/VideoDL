# PROJECT.md
# Projektbeschreibung

## Projektziel
Dieses Projekt implementiert einen VideoDownloader als Python-Anwendung.

Die Anwendung soll:
- eine Video-URL entgegennehmen
- einen Zielordner auswählen lassen
- das zugehörige Video in diesem Ordner speichern

## Empfohlene Struktur

```text
VideoDownloader/
│
├─ AGENTS.md
├─ PROJECT.md
├─ TASKS.md
├─ README.md
├─ requirements.txt
├─ main.py
│
├─ app/
│   ├─ __init__.py
│   ├─ config.py
│   ├─ gui.py
│   ├─ downloader.py
│   └─ utils.py
│
├─ tests/
│   └─ test_downloader.py
│
└─ docs/
    └─ notes.md
```

## Verantwortlichkeiten
- `main.py`: Einstiegspunkt
- `app/gui.py`: GUI
- `app/downloader.py`: Download-Logik
- `app/config.py`: Konfiguration
- `app/utils.py`: Hilfsfunktionen

## Python-Umgebung
- Python >= 3.11, bevorzugt 3.12
- Virtuelle Umgebung `.venv`

## Projektspezifische Hinweise
- GUI möglichst einfach halten
- Download-Logik von GUI trennen
- Fehler sauber an den Benutzer melden
