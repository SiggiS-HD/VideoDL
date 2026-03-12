import logging
import os
import subprocess
import sys

from . import config
from .errors import UserFacingError


def open_folder(path: str) -> None:
    if not os.path.isdir(path):
        raise UserFacingError("Der Zielordner existiert nicht.")

    if hasattr(os, "startfile"):
        os.startfile(path)  # type: ignore[attr-defined]
        return

    if sys.platform.startswith("darwin"):
        subprocess.run(["open", path], check=False)
        return

    if sys.platform.startswith("linux"):
        subprocess.run(["xdg-open", path], check=False)
        return

    raise UserFacingError("Der Zielordner kann auf diesem System nicht geöffnet werden.")


def setup_logging() -> None:
    """Initialisiert zentrales Logging."""
    logging.basicConfig(level=config.LOG_LEVEL, format=config.LOG_FORMAT)
