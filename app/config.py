"""Zentrale Konfiguration für die Anwendung."""

from .strings import STRINGS_DE, STRINGS_EN

# GUI
APP_TITLE = "VideoDownloader"
WINDOW_SIZE = "620x240"
WINDOW_RESIZABLE = (False, False)

ENTRY_URL_WIDTH = 50
ENTRY_FOLDER_WIDTH = 38
PADDING = {"padx": 10, "pady": 8}

UI_LANGUAGE = "de"

LANGUAGE_MAP = {
    "de": STRINGS_DE,
    "en": STRINGS_EN,
}
UI_STRINGS = LANGUAGE_MAP.get(UI_LANGUAGE, STRINGS_DE)


def set_ui_language(language: str) -> None:
    global UI_LANGUAGE
    global UI_STRINGS
    UI_LANGUAGE = language
    UI_STRINGS = LANGUAGE_MAP.get(UI_LANGUAGE, STRINGS_DE)

# Download-Defaults
YDL_NO_PLAYLIST = True
YDL_QUIET = True
YDL_NO_WARNINGS = True
YDL_OUTPUT_TEMPLATE = "%(title)s.%(ext)s"

YDL_AUDIO_FORMAT = "bestaudio/best"
YDL_AUDIO_CODEC = "mp3"
YDL_AUDIO_QUALITY = "192"

# Timeouts / Retry
# None bedeutet: yt-dlp-Standard verwenden.
YDL_SOCKET_TIMEOUT = None
YDL_RETRIES = 10
YDL_FRAGMENT_RETRIES = 10
YDL_FILE_ACCESS_RETRIES = 3
YDL_RETRY_SLEEP = None

# Pfad- und Dateinamensregeln
# None bedeutet: yt-dlp-Standard verwenden.
YDL_RESTRICT_FILENAMES = False
YDL_WINDOWS_FILENAMES = None
YDL_TRIM_FILE_NAME = 0
YDL_OUTTMPL_NA_PLACEHOLDER = "NA"

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s %(levelname)s %(message)s"

# Feature-Flags
ENABLE_OPEN_FOLDER = True
ENABLE_AUDIO_ONLY = True
ENABLE_CANCEL = True
