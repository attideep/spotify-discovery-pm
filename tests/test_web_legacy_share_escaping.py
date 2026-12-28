from pathlib import Path
import unittest


APP_JS = Path(__file__).resolve().parents[1] / "web" / "app.js"


class LegacyShareEscapingTests(unittest.TestCase):
    def test_novelty_journey_escapes_track_name_attribute(self):
        source = APP_JS.read_text()

        self.assertNotIn('title="${t.name}"', source)
        self.assertIn('title="${escapeHtml(t.name || "")}"', source)


if __name__ == "__main__":
    unittest.main()
