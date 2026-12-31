from pathlib import Path
import unittest

from inspector.app import summarize_workspace


class SummarizeWorkspaceTests(unittest.TestCase):
    def test_counts_python_files_and_directories(self) -> None:
        root = Path(__file__).resolve().parent
        summary = summarize_workspace(root)
        self.assertGreaterEqual(summary.python_files, 1)
        self.assertEqual(summary.root, str(root))

    def test_as_dict_shape(self) -> None:
        root = Path(__file__).resolve().parent
        payload = summarize_workspace(root).as_dict()
        self.assertEqual(set(payload), {"root", "python_files", "directories"})


if __name__ == "__main__":
    unittest.main()
