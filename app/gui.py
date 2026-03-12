import logging
import os
import threading
import tkinter as tk
from tkinter import filedialog

from . import config
from .downloader import download_video
from .errors import UserFacingError
from .utils import open_folder

logger = logging.getLogger(__name__)


class AppWindow(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(config.APP_TITLE)
        self.geometry(config.WINDOW_SIZE)
        self.resizable(*config.WINDOW_RESIZABLE)

        self.url_var = tk.StringVar()
        self.folder_var = tk.StringVar()
        self.audio_only_var = tk.BooleanVar(value=False)
        self._cancel_event = threading.Event()
        self.language_var = tk.StringVar(value=config.UI_LANGUAGE)

        self._build_layout()

    def _build_layout(self) -> None:
        padding = config.PADDING
        strings = config.UI_STRINGS

        self.url_label = tk.Label(self, text=strings["label_url"])
        self.language_label = tk.Label(self, text=strings["label_language"])
        self.language_label.grid(row=0, column=0, sticky="w", **padding)
        self.language_menu = tk.OptionMenu(
            self,
            self.language_var,
            *config.LANGUAGE_MAP.keys(),
            command=self._apply_language,
        )
        self.language_menu.grid(row=0, column=1, sticky="w", **padding)

        self.url_label.grid(row=1, column=0, sticky="w", **padding)
        tk.Entry(self, textvariable=self.url_var, width=config.ENTRY_URL_WIDTH).grid(
            row=1, column=1, columnspan=2, sticky="we", **padding
        )

        self.audio_only_checkbox = tk.Checkbutton(
            self, text=strings["label_audio_only"], variable=self.audio_only_var
        )
        if config.ENABLE_AUDIO_ONLY:
            self.audio_only_checkbox.grid(row=1, column=3, sticky="w", **padding)

        self.folder_label = tk.Label(self, text=strings["label_folder"])
        self.folder_label.grid(row=2, column=0, sticky="w", **padding)
        tk.Entry(self, textvariable=self.folder_var, width=config.ENTRY_FOLDER_WIDTH).grid(
            row=2, column=1, sticky="we", **padding
        )
        self.select_folder_button = tk.Button(
            self, text=strings["button_select_folder"], command=self._select_folder
        )
        self.select_folder_button.grid(row=2, column=2, sticky="e", **padding)
        self.open_folder_button = tk.Button(
            self, text=strings["button_open_folder"], command=self._open_folder
        )
        if config.ENABLE_OPEN_FOLDER:
            self.open_folder_button.grid(row=2, column=3, sticky="e", **padding)

        self.status_label = tk.Label(self, text=strings["label_status_ready"], anchor="w")
        self.status_label.grid(row=3, column=0, columnspan=2, sticky="we", **padding)
        self.start_button = tk.Button(self, text=strings["button_start"], command=self._start_download)
        self.start_button.grid(row=3, column=2, sticky="e", **padding)
        self.cancel_button = tk.Button(
            self, text=strings["button_cancel"], command=self._cancel_download, state=tk.DISABLED
        )
        if config.ENABLE_CANCEL:
            self.cancel_button.grid(row=3, column=3, sticky="e", **padding)

        self.grid_columnconfigure(1, weight=1)

    def _select_folder(self) -> None:
        folder = filedialog.askdirectory(title="Zielordner auswählen")
        if folder:
            self.folder_var.set(folder)

    def _start_download(self) -> None:
        try:
            url = self.url_var.get().strip()
            folder = self.folder_var.get().strip()

            if not url:
                logger.info("Validierung fehlgeschlagen: URL leer")
                self._set_status(config.UI_STRINGS["status_url_required"])
                return
            if not (url.startswith("http://") or url.startswith("https://")):
                logger.info("Validierung fehlgeschlagen: URL ohne http/https")
                self._set_status(config.UI_STRINGS["status_url_invalid"])
                return
            if not folder:
                logger.info("Validierung fehlgeschlagen: Zielordner leer")
                self._set_status(config.UI_STRINGS["status_folder_required"])
                return
            if not os.path.isdir(folder):
                logger.info("Validierung fehlgeschlagen: Zielordner existiert nicht")
                self._set_status(config.UI_STRINGS["status_folder_missing"])
                return

            logger.info("Validierung ok, Download wird gestartet")
            self._cancel_event.clear()
            self._set_running_state(True)
            self._set_status(config.UI_STRINGS["status_download_progress"])

            thread = threading.Thread(
                target=self._run_download,
                args=(url, folder, self.audio_only_var.get(), self._cancel_event),
                daemon=True,
            )
            thread.start()
        except Exception as exc:
            logger.exception("Unerwarteter Fehler")
            self._set_status(f"Fehler: {exc}")
            self._set_running_state(False)

    def _run_download(
        self, url: str, folder: str, audio_only: bool, cancel_event: threading.Event
    ) -> None:
        try:
            download_video(
                url,
                folder,
                self._set_status,
                audio_only=audio_only,
                cancel_event=cancel_event,
            )
        except UserFacingError as exc:
            logger.info("Benutzerfehler: %s", exc)
            self._set_status(str(exc))
        except Exception as exc:
            logger.exception("Download fehlgeschlagen")
            self._set_status(config.UI_STRINGS["status_download_error"])
        finally:
            self._set_running_state(False)

    def _set_status(self, message: str) -> None:
        self.after(0, lambda: self.status_label.config(text=message))

    def _set_running_state(self, is_running: bool) -> None:
        def apply_state() -> None:
            if is_running:
                self.start_button.config(state=tk.DISABLED)
                if config.ENABLE_CANCEL:
                    self.cancel_button.config(state=tk.NORMAL)
            else:
                self.start_button.config(state=tk.NORMAL)
                if config.ENABLE_CANCEL:
                    self.cancel_button.config(state=tk.DISABLED)

        self.after(0, apply_state)

    def _cancel_download(self) -> None:
        if not config.ENABLE_CANCEL:
            return
        if not self.cancel_button.cget("state") == tk.NORMAL:
            return
        self._set_status(config.UI_STRINGS["status_cancel_requested"])
        self._cancel_event.set()

    def _open_folder(self) -> None:
        if not config.ENABLE_OPEN_FOLDER:
            return
        folder = self.folder_var.get().strip()
        if not folder:
            self._set_status(config.UI_STRINGS["status_folder_required"])
            return
        if not os.path.isdir(folder):
            self._set_status(config.UI_STRINGS["status_folder_missing"])
            return
        try:
            open_folder(folder)
        except UserFacingError as exc:
            self._set_status(str(exc))
        except Exception:
            logger.exception("Ordner konnte nicht geöffnet werden")
            self._set_status(config.UI_STRINGS["status_folder_open_error"])

    def _apply_language(self, language: str) -> None:
        config.set_ui_language(language)
        strings = config.UI_STRINGS
        self.title(config.APP_TITLE)
        self._update_text(self.url_label, strings["label_url"])
        self._update_text(self.folder_label, strings["label_folder"])
        self._update_text(self.select_folder_button, strings["button_select_folder"])
        self._update_text(self.open_folder_button, strings["button_open_folder"])
        self._update_text(self.audio_only_checkbox, strings["label_audio_only"])
        self._update_text(self.language_label, strings["label_language"])
        self._update_text(self.start_button, strings["button_start"])
        self._update_text(self.cancel_button, strings["button_cancel"])
        self._update_text(self.status_label, strings["label_status_ready"])

    def _update_text(self, widget: tk.Widget, text: str) -> None:
        if widget.winfo_ismapped():
            widget.config(text=text)


def run_gui() -> None:
    logger.info("GUI gestartet")
    app = AppWindow()
    app.mainloop()
