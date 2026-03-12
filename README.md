# VideoDownloader

Einfache Windows-GUI zum Angeben einer Video-URL und eines Zielordners.

Unterstützt viele Plattformen über `yt-dlp`, z. B. YouTube, Vimeo, Dailymotion,
Twitch, SoundCloud und Bandcamp. Die tatsächliche Unterstützung hängt von der
Quelle und dem aktuellen Stand von `yt-dlp` ab.

## Setup

1. Virtuelle Umgebung anlegen:

```bash
python -m venv .venv
```

2. Umgebung aktivieren (Windows):

```bash
.venv\Scripts\activate
```

3. Abhängigkeiten installieren:

```bash
pip install -r requirements.txt
```

## Start

```bash
python main.py
```

## Tests

```bash
python -m unittest
```

## Standalone Build (Windows)

```bash
pip install -r requirements-dev.txt
powershell -ExecutionPolicy Bypass -File .\scripts\build.ps1
```

Ergebnis: `dist\VideoDL.exe`
