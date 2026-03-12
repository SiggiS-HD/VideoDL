from .gui import run_gui
from .utils import setup_logging


def run_app() -> None:
    """Hauptfunktion der Anwendung."""
    setup_logging()
    run_gui()
