import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from kb import answer


class Search(unittest.TestCase):
    @patch("kb.ask", return_value="星期五 [1]")
    def test_notes(self, model):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "工作.md"
            path.write_text("星期五做資料備份", encoding="utf8")
            self.assertIn("星期五 [1]", answer(root, "備份", True))
            self.assertIn("工作.md", model.call_args.args[0])
            path.write_text("星期三做資料備份", encoding="utf8")
            self.assertIn("星期三", answer(root, "備份"))
            path.unlink()
            self.assertIn("搵唔到", answer(root, "備份", True))
            model.assert_called_once()
