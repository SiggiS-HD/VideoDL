# Standalone Build (Windows)

## Voraussetzungen

- Windows
- Python 3.12
- Virtuelle Umgebung `.venv`

## Setup (einmalig)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Build

```bash
powershell -ExecutionPolicy Bypass -File .\scripts\build.ps1
```

Ergebnis: `dist\VideoDL.exe`

## Hinweise

- Für Downloads wird `yt-dlp` genutzt (bereits in `requirements.txt`).
- Optional für Audio-Only: `ffmpeg` muss im `PATH` sein.
- Für dieses Projekt sind `build.spec` und CI-Build nicht notwendig.
