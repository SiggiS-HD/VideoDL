# Codex Chat Exporter

Diese Version verarbeitet jetzt auch das reale Codex-JSONL-Format mit:

- `type`
- `payload`
- `payload.role`
- `payload.content[].text`

## Wichtigste Verbesserungen

- korrektes Auslesen von `payload.role`
- korrektes Extrahieren von Text aus `payload.content`
- `--input-file` zum Testen einzelner Dateien
- `text-only` funktioniert jetzt auch mit payload-basierten Logs

## Beispiele

Eine einzelne Datei testen:

```bash
python scripts/codex_log_to_md.py --input-file "/pfad/zur/datei.jsonl" --mode text-only --force
```

Nur einen bestimmten Tag exportieren:

```bash
python scripts/codex_log_to_md.py --mode text-only --date 2026-03-09 --force
```

Etwas ausführlicher:

```bash
python scripts/codex_log_to_md.py --mode readable --date 2026-03-09 --force
```
