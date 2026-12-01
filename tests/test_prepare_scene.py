"""Tests for copy-ready VideoExpress scene packet generation."""
import unittest

from scripts.prepare_scene import build_packet, extract_scene_prompt, render_markdown


RABBIT_PROJECT = {
    "project_id": "clever-little-rabbits",
    "title": "The Clever Little Rabbits",
    "settings": {
        "runtime_seconds": 300,
        "resolution": "1920x1080",
        "aspect_ratio": "16:9",
        "visual_style": "Pixar-inspired 3D storybook film",
        "language": "English",
        "voice_profile_id": None,
    },
    "characters": [
        {"character_id": "wolf", "name": "Wolf", "canonical_description": "Blue-violet wolf, brown hat, green outfit.", "reference_asset_ids": ["wolf-ref"], "continuity_notes": ["Keep hat and outfit unchanged."]},
        {"character_id": "rabbit-1", "name": "Rabbit 1", "canonical_description": "Small white rabbit in red-orange vest.", "reference_asset_ids": [], "continuity_notes": []},
    ],
    "assets": [
        {"asset_id": "wolf-ref", "type": "image", "status": "approved_reference", "coverage": "reference", "storage_ref": "VideoExpress media library"},
    ],
    "scenes": [
        {"scene_id": "scene-03", "order": 3, "target_duration_seconds": 30, "beat": "Wolf approaches and knocks.", "character_ids": ["wolf"], "asset_ids": ["wolf-arrival"], "notes": "Knock is still missing."},
    ],
}

RABBIT_PROMPTS = """# Rabbit prompts
## Master style and continuity prompt
Family-friendly cinematic 3D animation.
## Character lock
Preserve rabbit and wolf designs.
## Reference-source truth
Use the approved wolf image; the opening is a video reference.
## Scene prompts (visual clips)
1. **Cozy rabbit home (30s):** Rabbits share carrots.
2. **Mother goes out (30s):** Mother gives the safety instruction.
3. **Wolf arrives (30s):** Wolf walks to the cottage.
## Continuity / editing
Keep the same cottage.
### Next clip — Wolf knocks (10 seconds)
Use the approved wolf reference. Wolf knocks three times on the closed door.
### Generation order
Knock, reaction, imitation, refusal.
"""

RABBIT_SCRIPT = """# Rabbit script
### Scene 3 — A hungry wolf arrives (1:00–1:30 | 30s)
The wolf notices the cottage. \"Aha!\" He knocks three times.
"""


class PrepareSceneTests(unittest.TestCase):
    def test_rabbit_numbered_scene_prompt_is_selected(self):
        result = extract_scene_prompt(RABBIT_PROMPTS, 3)
        self.assertEqual(result, ("Wolf arrives (30s)", "Wolf walks to the cottage."))

    def test_specific_rabbit_shot_heading_is_selected(self):
        packet = build_packet(
            RABBIT_PROJECT, RABBIT_PROMPTS, RABBIT_SCRIPT,
            "scene-03", "Next clip — Wolf knocks",
        )
        self.assertIn("knocks three times", packet["video_prompt"])
        self.assertEqual(packet["target_duration_seconds"], 30)
        self.assertEqual(packet["reference_assets"][0]["status"], "approved_reference")
        self.assertFalse(packet["generation_started"])

    def test_packet_warns_when_character_reference_is_missing(self):
        project = dict(RABBIT_PROJECT)\n        project["scenes"] = [{**RABBIT_PROJECT["scenes"][0], "character_ids": ["rabbit-1"]}]
        packet = build_packet(project, RABBIT_PROMPTS, RABBIT_SCRIPT, "scene-03")
        self.assertTrue(any("No registered character reference" in warning for warning in packet["warnings"]))

    def test_packet_includes_script_narration_and_review_gate(self):
        packet = build_packet(RABBIT_PROJECT, RABBIT_PROMPTS, RABBIT_SCRIPT, "scene-03")
        rendered = render_markdown(packet)
        self.assertIn("The wolf notices the cottage", rendered)
        self.assertIn("Keep the generated clip pending review", rendered)
        self.assertIn("No generation was started", rendered)

    def test_unknown_scene_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown scene ID"):
            build_packet(RABBIT_PROJECT, RABBIT_PROMPTS, RABBIT_SCRIPT, "scene-99")

    def test_missing_requested_shot_heading_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "No prompt heading contains"):
            build_packet(RABBIT_PROJECT, RABBIT_PROMPTS, RABBIT_SCRIPT, "scene-03", "missing shot")

    def test_magpie_scene_heading_and_multi_clip_prompt_are_preserved(self):
        project = {
            **RABBIT_PROJECT,
            "project_id": "mother-magpie",
            "title": "Mother Magpie",
            "characters": [],
            "scenes": [{"scene_id": "scene-01", "order": 1, "target_duration_seconds": 35, "beat": "Two nests.", "character_ids": [], "asset_ids": []}],
        }
        prompts = """# Magpie prompts
2# Master style and continuity prompt
Detailed feathers and stable nest geography.
## Character and location lock
Exactly two nests.
## Scene prompts — aligned to storyboard.json
### Scene 01 — Establish the large tree with two neighboring magpie nests.
- Clip A (8s): Wide view of exactly two nests.
- Clip B (9s): Mother A tends two chicks.
## Continuity / editing
Keep nest positions fixed.
"""
        script = """# Magpie script
### Scene 1 — Two families in one tree (0:00–0:35 | 35s)
Two families live in a tree with two nests.