import unittest


class TestImports(unittest.TestCase):
    def test_import_app(self) -> None:
        from app import run

        self.assertTrue(callable(run))

    def test_import_gui(self) -> None:
        from app.gui import run_gui

        self.assertTrue(callable(run_gui))


if __name__ == "__main__":
    unittest.main()
