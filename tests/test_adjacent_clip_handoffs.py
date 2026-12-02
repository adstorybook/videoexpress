"""Regression tests for exact adjacent-clip handoff requirements in both prompt packs."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROMPT_FILES = (
    ROOT / "projects" / "the-clever-little-rabbits" / "visual-prompts.md",
    ROOT / "projects" / "mother-magpie" / "visual-prompts.md",
)


class AdjacentClipHandoffPromptTests(unittest.TestCase):
    def test_each_project_defines_incoming_and_outgoing_frames(self):
        for path in PROMPT_FILES:
            with self.subTest(project=path.parent.name):
                prompt = path.read_text(encoding="utf-8")
                self.assertIn("## Adjacent-clip handoff contract", prompt)
                self.assertIn("INCOMING FIRST FRAME", prompt)
                self.assertIn("OUTGOING FINAL FRAME", prompt)
                self.assertIn("actual final frame", prompt.lower())
                self.assertIn("exact opening frame", prompt.lower())

    def test_each_project_requires_match_in_before_intentional_cut(self):
        for path in PROMPT_FILES:
            with self.subTest(project=path.parent.name):
                prompt = path.read_text(encoding="utf-8")
                self.assertIn("0.3–0.5 seconds", prompt)
                self.assertIn("HARD CUT", prompt)

    def test_rabbit_next_shot_has_explicit_three_knock_timing(self):
        prompt = PROMPT_FILES[0].read_text(encoding="utf-8")
        self.assertIn("exactly three distinct, clearly visible contacts", prompt)
        self.assertIn("2.0s, 3.3s and 4.6s", prompt)
        self.assertIn("Door stays fully closed", prompt)


if __name__ == "__main__":
    unittest.main()
