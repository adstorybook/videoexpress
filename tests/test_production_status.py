import json
import unittest
from pathlib import Path

from scripts.production_status import build_report, render_markdown


def sample_project():
    return {
        "project_id": "test-film",
        "title": "Test Film",
        "workflow": {"status": "assets_generating"},
        "settings": {
            "runtime_seconds": 10,
            "resolution": "1920x1080",
            "aspect_ratio": "16:9",
            "visual_style": "3D storybook",
        },
        "characters": [
            {"character_id": "hero", "name": "Hero", "reference_asset_ids": []},
            {"character_id": "wolf", "name": "Wolf", "reference_asset_ids": ["wolf-ref"]},
        ],
        "scenes": [
            {
                "scene_id": "scene-01",
                "order": 1,
                "status": "generating",
                "target_duration_seconds": 6,
                "asset_ids": ["clip-01"],
                "notes": "Only partial visual coverage is registered.",
            },
            {
                "scene_id": "scene-02",
                "order": 2,
                "status": "planned",
                "target_duration_seconds": 4,
                "asset_ids": [],
            },
        ],
        "assets": [
            {
                "asset_id": "clip-01",
                "type": "video",
                "status": "approved_partial_scene_coverage",
                "coverage": "partial",
                "duration_seconds": 3.5,
            },
            {
                "asset_id": "wolf-ref",
                "type": "image",
                "status": "approved_character_reference",
                "coverage": "reference",
            },
        ],
    }


class ProductionStatusTests(unittest.TestCase):
    def test_reports_partial_clip_inventory_without_promoting_scene(self):
        report = build_report(sample_project())
        scene = report["scenes"][0]
        self.assertEqual(scene["video_duration_inventory_seconds"], 3.5)
        self.assertEqual(scene["status"], "generating")
        self.assertEqual(scene["partial_visual_asset_ids"], ["clip-01"])
        self.assertEqual(report["summary"]["scenes_with_partial_visual_assets"], ["scene-01"])

    def test_reports_scenes_without_registered_assets(self):
        report = build_report(sample_project())
        self.assertEqual(report["summary"]["scenes_without_registered_assets"], ["scene-02"])

    def test_reports_missing_character_reference(self):
        report = build_report(sample_project())
        self.assertEqual(
            [gap["character_id"] for gap in report["character_reference_gaps"]],
            ["hero"],
        )

    def test_reports_missing_scene_asset_reference(self):
        project = sample_project()
        project["scenes"][0]["asset_ids"].append("missing-asset")
        report = build_report(project)
        self.assertTrue(any("scene-01:missing-asset" in item for item in report["warnings"]))

    def test_reports_duplicate_asset_ids(self):
        project = sample_project()
        project["assets"].append(dict(project["assets"][0]))
        report = build_report(project)
        self.assertTrue(any("Duplicate asset IDs" in item for item in report["warnings"]))

    def test_reports_scene_runtime_mismatch(self):
        project = sample_project()
        project["scenes"][1]["target_duration_seconds"] = 2
        report = build_report(project)
        self.assertEqual(report["summary"]["planned_scene_seconds"], 8)
        self.assertTrue(any("project runtime is 10s" in item for item in report["warnings"]))

    def test_markdown_explains_duration_is_not_scene_coverage(self):
        markdown = render_markdown(build_report(sample_project()))
        self.assertIn("not scene coverage", markdown.lower())
        self.assertIn("scene-01", markdown)
        self.assertIn("Character reference gaps", markdown)

    def test_report_is_json_serialisable(self):
        report = build_report(sample_project())
        decoded = json.loads(json.dumps(report))
        self.assertEqual(decoded["project_id"], "test-film")


    def test_canonical_story_manifests_can_be_reported(self):
        root = Path(__file__).resolve().parents[1]
        for relative in (
            "projects/the-clever-little-rabbits/project.json",
            "projects/mother-magpie/project.json",
        ):
            project = json.loads((root / relative).read_text(encoding="utf-8"))
            report = build_report(project)
            self.assertEqual(report["summary"]["scene_count"], len(project["scenes"]))
            self.assertAlmostEqual(
                report["summary"]["planned_scene_seconds"],
                project["settings"]["runtime_seconds"],
                delta=1,
            )


if __name__ == "__main__":
    unittest.main()
