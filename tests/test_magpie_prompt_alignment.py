"""Regression tests for Magpie prompt-to-storyboard alignment and clip timing."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "projects" / "mother-magpie" / "project.json"
PROMPTS = ROOT / "projects" / "mother-magpie" / "visual-prompts.md"


class MotherMagpiePromptAlignmentTests(unittest.TestCase):
    def test_scene_prompt_headings_match_manifest_beats(self):
        project = json.loads(PROJECT.read_text(encoding="utf-8"))
        prompt_text = PROMPTS.read_text(encoding="utf-8")
        headings = list(re.finditer(r"^### Scene (\d{2}) — (.+)$", prompt_text, re.MULTILINE))

        self.assertEqual(len(headings), len(project["scenes"]))
        for heading, scene in zip(headings, project["scenes"]):
            self.assertEqual(heading.group(1), f'{scene["order"]:02d}')
            self.assertEqual(heading.group(2), scene["beat"])

    def test_each_scene_has_four_short_clips_summing_to_target(self):
        project = json.loads(PROJECT.read_text(encoding="utf-8"))
        prompt_text = PROMPTS.read_text(encoding="utf-8")
        headings = list(re.finditer(r"^### Scene (\d{2}) — (.+)$", prompt_text, re.MULTILINE))

        self.assertEqual(len(headings), len(project["scenes"]))
        for index, (heading, scene) in enumerate(zip(headings, project["scenes"])):
            block_start = heading.end()
            if index + 1 < len(headings):
                block_end = headings[index + 1].start()
            else:
                marker = prompt_text.find("\\n## Continuity / editing", block_start)
                block_end = marker if marker >= 0 else len(prompt_text)
            block = prompt_text[block_start:block_end]
            durations = [
                int(value)
                for value in re.findall(r"^- Clip [A-D] \\((\\d+)s\\):", block, re.MULTILINE)
            ]
            self.assertEqual(len(durations), 4, f'Scene {scene["order"]} must have four clip prompts')
            self.assertTrue(all(5 <= duration <= 10 for duration in durations))
            self.assertEqual(sum(durations), scene["target_duration_seconds"])

    def test_magpie_scene_targets_still_total_five_minutes(self):
        project = json.loads(PROJECT.read_text(encoding="utf-8"))
        self.assertEqual(
            sum(scene["target_duration_seconds"] for scene in project["scenes"]),
            project["settings"]["runtime_seconds"],
        )


if __name__ == "__main__":
    unittest.main()
