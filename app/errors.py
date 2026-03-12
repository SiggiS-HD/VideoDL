from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class UserFacingError(Exception):
    """Fehler mit einer benutzerfreundlichen Nachricht."""

    message: str

    def __str__(self) -> str:  # pragma: no cover - simple passthrough
        return self.message


class DownloadCancelled(Exception):
    """Download wurde vom Benutzer abgebrochen."""


def format_user_error(exc: Exception) -> str:
    """Mappt technische Fehler auf verständliche Meldungen."""
    text = str(exc)

    if "ffmpeg" in text.lower():
        return "FFmpeg wurde nicht gefunden. Bitte FFmpeg installieren und im PATH verfügbar machen."
    if "incomplete youtube id" in text.lower() or "looks truncated" in text.lower():
        return "Die Video-ID wirkt unvollständig. Bitte die URL prüfen (möglicherweise abgeschnitten)."
    if "http error 403" in text.lower() or "http error 404" in text.lower():
        return "Die Video-URL ist nicht erreichbar (403/404). Bitte die URL prüfen."
    if "network is unreachable" in text.lower() or "timed out" in text.lower():
        return "Netzwerkfehler. Bitte Internetverbindung prüfen und erneut versuchen."
    if "permission denied" in text.lower() or "access is denied" in text.lower():
        return "Keine Schreibrechte im Zielordner. Bitte einen anderen Ordner wählen."
    if "unsupported url" in text.lower():
        return "Die URL wird nicht unterstützt. Bitte eine gültige Video-URL angeben."
    if "downloaderror" in text.lower() or "error:" in text.lower():
        return "Der Download ist fehlgeschlagen. Bitte die URL prüfen (ungültig oder abgeschnitten)."

    return "Beim Download ist ein unerwarteter Fehler aufgetreten."
