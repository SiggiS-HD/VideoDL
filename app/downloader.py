import logging
import os
from threading import Event
from typing import Callable, Optional

from yt_dlp import YoutubeDL

from . import config
from .errors import DownloadCancelled, UserFacingError, format_user_error

logger = logging.getLogger(__name__)

StatusCallback = Optional[Callable[[str], None]]


def download_video(
    url: str,
    target_folder: str,
    on_status: StatusCallback = None,
    audio_only: bool = False,
    cancel_event: Optional[Event] = None,
) -> None:
    if not os.path.isdir(target_folder):
        raise UserFacingError("Der Zielordner existiert nicht.")
    if not os.access(target_folder, os.W_OK):
        raise UserFacingError("Keine Schreibrechte im Zielordner. Bitte einen anderen Ordner wählen.")

    if on_status:
        on_status(config.UI_STRINGS["status_download_start"])

    def progress_hook(data: dict) -> None:
        if cancel_event and cancel_event.is_set():
            raise DownloadCancelled()
        if not on_status:
            return
        status = data.get("status")
        if status == "downloading":
            total = data.get("total_bytes") or data.get("total_bytes_estimate")
            downloaded = data.get("downloaded_bytes")
            speed = data.get("speed")

            percent = ""
            if total and downloaded is not None:
                percent = f"{(downloaded / total) * 100:.1f}%"
            speed_text = f"{(speed / 1024):.0f} KB/s" if speed else ""

            parts = [p for p in [percent, speed_text] if p]
            prefix = config.UI_STRINGS["status_download_progress"]
            suffix = " ".join(parts)
            on_status(f"{prefix} {suffix}" if suffix else prefix)
        elif status == "finished":
            on_status(config.UI_STRINGS["status_download_processing"])

    output_template = os.path.join(target_folder, config.YDL_OUTPUT_TEMPLATE)
    ydl_opts = {
        "outtmpl": output_template,
        "noplaylist": config.YDL_NO_PLAYLIST,
        "quiet": config.YDL_QUIET,
        "no_warnings": config.YDL_NO_WARNINGS,
        "retries": config.YDL_RETRIES,
        "fragment_retries": config.YDL_FRAGMENT_RETRIES,
        "file_access_retries": config.YDL_FILE_ACCESS_RETRIES,
        "restrictfilenames": config.YDL_RESTRICT_FILENAMES,
        "trim_file_name": config.YDL_TRIM_FILE_NAME,
        "outtmpl_na_placeholder": config.YDL_OUTTMPL_NA_PLACEHOLDER,
        "progress_hooks": [progress_hook],
    }
    if config.YDL_SOCKET_TIMEOUT is not None:
        ydl_opts["socket_timeout"] = config.YDL_SOCKET_TIMEOUT
    if config.YDL_RETRY_SLEEP is not None:
        ydl_opts["retry_sleep"] = config.YDL_RETRY_SLEEP
    if config.YDL_WINDOWS_FILENAMES is not None:
        ydl_opts["windowsfilenames"] = config.YDL_WINDOWS_FILENAMES

    if audio_only:
        ydl_opts.update(
            {
                "format": config.YDL_AUDIO_FORMAT,
                "postprocessors": [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": config.YDL_AUDIO_CODEC,
                        "preferredquality": config.YDL_AUDIO_QUALITY,
                    }
                ],
            }
        )

    logger.info("Starte Download: %s", url)
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except DownloadCancelled:
        if on_status:
            on_status(config.UI_STRINGS["status_download_cancelled"])
        return
    except UserFacingError:
        raise
    except Exception as exc:
        logger.exception("Technischer Fehler beim Download")
        raise UserFacingError(format_user_error(exc)) from exc

    if on_status:
        on_status(config.UI_STRINGS["status_download_finished"])
