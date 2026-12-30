import tempfile
import unittest
from pathlib import Path

from without.path_utils import resolve_within


class ResolveWithinTests(unittest.TestCase):
    def test_resolves_file_inside_base_directory(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            base_directory = Path(temporary_directory) / "uploads"
            base_directory.mkdir()

            resolved = resolve_within(base_directory, "video.mp4")

            self.assertEqual(resolved, str(base_directory / "video.mp4"))

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            base_directory = Path(temporary_directory) / "uploads"
            base_directory.mkdir()

            with self.assertRaises(ValueError):
                resolve_within(base_directory, "../outside.mp4")

    def test_rejects_symlink_escaping_base_directory(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            base_directory = root / "uploads"
            external_directory = root / "external"
            base_directory.mkdir()
            external_directory.mkdir()
            (base_directory / "linked").symlink_to(external_directory, target_is_directory=True)

            with self.assertRaises(ValueError):
                resolve_within(base_directory, "linked/outside.mp4")


if __name__ == "__main__":
    unittest.main()
