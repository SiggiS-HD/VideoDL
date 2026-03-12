import unittest

from app.errors import format_user_error


class TestErrorFormatting(unittest.TestCase):
    def test_ffmpeg_message(self) -> None:
        message = format_user_error(Exception("ffmpeg not found"))
        self.assertIn("FFmpeg", message)

    def test_permission_message(self) -> None:
        message = format_user_error(Exception("Access is denied"))
        self.assertIn("Schreibrechte", message)

    def test_generic_message(self) -> None:
        message = format_user_error(Exception("some unknown error"))
        self.assertIn("unerwarteter Fehler", message)


if __name__ == "__main__":
    unittest.main()
