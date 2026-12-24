"""Exercise the link checker against small, isolated vaults."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "check_links.py"


class MarkdownLinksTest(unittest.TestCase):
    def check_vault(self, text, *files):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "Home.md").write_text(text, encoding="utf-8")
            for name in files:
                (root / name).touch()
            return subprocess.run(
                [sys.executable, str(CHECKER), "--repo-root", directory],
                text=True, capture_output=True,
            )

    def test_angle_destination_with_spaces_and_title(self):
        result = self.check_vault(
            '[trip](<Day Trip (draft).md> "Trip")', "Day Trip (draft).md"
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_existing_prefix_cannot_hide_a_missing_file(self):
        result = self.check_vault("Intro\n[trip](<Day Missing.md>)", "Day")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Home.md:2: missing link target: Day Missing.md", result.stderr)

    def test_encoded_filename_before_query_and_fragment(self):
        result = self.check_vault(
            '[spec](Spec%20%23A.md?view=1#summary "Read")', "Spec #A.md"
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_empty_fragment_and_external_destinations(self):
        result = self.check_vault(
            "[empty](   ) [here](#intro) [web](<https://example.invalid/a>)"
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
