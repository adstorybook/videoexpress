import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.register_asset import aspect_ratio, probe_media, register_asset, sha256_file, write_project

ROOT = Path(__file__).resolve().parents[1]
RABBIT_MANIFEST = ROOT / "projects" / "the-clever-little-rabbits" / "project.json"
SCHEMA = ROOT / "schemas" / "project.schema.json"

VIDEO_PROBE = {
    "duration_seconds": 10.0,
    "video_stream": {"codec_type": "video", "width": 1920, "height": 1080,
                     "avg_frame_rate": "24/1", "r_frame_rate": "24/1"},
    "audio_stream": {"codec_type": "audio", "sample_rate": "48000", "channels": 2},
}


class RegisterAssetTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.media = self.root / "clip.mp4"
        self.media.write_bytes(b"fake test media")
        self.project = json.loads(RABBIT_MANIFEST.read_text(encoding="utf-8"))

    def tearDown(self):
        self.temp.cleanup()

    def add_video(self, project=None, **overrides):
        args = {
            "asset_id": "rabbit-scene3-wolf-knock-001", "asset_type": "video",
            "storage_ref": "local:exports/rabbit/wolf-knock.mp4", "scene_id": "scene-03",
            "provider": "VideoExpress", "model": "VideoExpress 3.5",
            "prompt": "Wolf knocks three times on the closed cottage door.", "coverage": "partial",
        }
        args.update(overrides)
        with patch("scripts.register_asset.probe_media", return_value=copy.deepcopy(VIDEO_PROBE)):
            return register_asset(project or self.project, self.media, **args)

    def test_video_metadata_checksum_and_scene_attachment(self):
        candidate, asset = self.add_video()
        self.assertEqual(asset["status"], "pending_review")
        self.assertEqual(asset["duration_seconds"], 10.0)
        self.assertEqual(asset["resolution"], "1920x1080")
        self.assertEqual(asset["aspect_ratio"], "16:9")
        self.assertEqual(asset["frame_rate"], 24.0)
        self.assertEqual(asset["checksum"], f"sha256:{sha256_file(self.media)}")
        self.assertIn("rabbit-scene3-wolf-knock-001", candidate["scenes"][2]["asset_ids"])
        self.assertEqual(candidate["scenes"][2]["status"], "generating")

    def test_duplicate_asset_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Asset ID already exists"):
            self.add_video(asset_id="rabbit-opening-clip-001")

    def test_duplicate_checksum_is_rejected_by_default(self):
        project = copy.deepcopy(self.project)
        project["assets"][0]["checksum"] = f"sha256:{sha256_file(self.media)}"
        with self.assertRaisesRegex(ValueError, "checksum"):
            self.add_video(project=project)

    def test_unknown_scene_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Scene not found"):
            self.add_video(scene_id="scene-999")

    def test_video_requires_video_stream(self):
        with patch("scripts.register_asset.probe_media", return_value={
            "duration_seconds": 10, "video_stream": None, "audio_stream": VIDEO_PROBE["audio_stream"]
        }):
            with self.assertRaisesRegex(ValueError, "video stream"):
                register_asset(self.project, self.media, asset_id="no-video", asset_type="video",
                               storage_ref="local:no-video.mp4")

    def test_audio_requires_audio_stream(self):
        with patch("scripts.register_asset.probe_media", return_value={
            **VIDEO_PROBE, "audio_stream": None
        }):
            with self.assertRaisesRegex(ValueError, "audio stream"):
                register_asset(self.project, self.media, asset_id="no-audio", asset_type="voice",
                               storage_ref="local:no-audio.mp4")

    def test_image_requires_dimensions(self):
        with patch("scripts.register_asset.probe_media", return_value={
            **VIDEO_PROBE, "video_stream": {"codec_type": "video"}
        }):
            with self.assertRaisesRegex(ValueError, "image stream"):
                register_asset(self.project, self.media, asset_id="bad-image", asset_type="image",
                               storage_ref="local:bad-image.png")

    def test_aspect_ratio_is_reduced(self):
        self.assertEqual(aspect_ratio(1920, 1080), "16:9")
        self.assertEqual(aspect_ratio(1080, 1920), "9:16")

    def test_ffprobe_parses_streams_without_shell(self):
        payload = {"format": {"format_name": "mp4", "duration": "10"},
                   "streams": [VIDEO_PROBE["video_stream"], VIDEO_PROBE["audio_stream"]]}
        completed = subprocess.CompletedProcess(
            args=["ffprobe"], returncode=0, stdout=json.dumps(payload), stderr=""
        )
        with patch("scripts.register_asset.shutil.which", return_value="/usr/bin/ffprobe"):
            with patch("scripts.register_asset.subprocess.run", return_value=completed) as run:
                result = probe_media(self.media)
        self.assertEqual(result["duration_seconds"], 10.0)
        self.assertEqual(result["video_stream"]["width"], 1920)
        self.assertEqual(result["audio_stream"]["channels"], 2)
        self.assertNotIn("shell", run.call_args.kwargs)

    def test_write_project_validates_and_updates_manifest(self):
        manifest = self.root / "project.json"
        manifest.write_text(json.dumps(self.project, indent=2) + "\n", encoding="utf-8")
        digest = sha256_file(manifest)
        candidate, _ = self.add_video()
        write_project(manifest, candidate, SCHEMA, digest)
        saved = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertIn("rabbit-scene3-wolf-knock-001", saved["scenes"][2]["asset_ids"])
        self.assertEqual(saved["assets"][-1]["status"], "pending_review")

    def test_write_refuses_stale_manifest(self):
        manifest = self.root / "project.json"
        manifest.write_text(json.dumps(self.project), encoding="utf-8")
        digest = sha256_file(manifest)
        candidate, _ = self.add_video()
        manifest.write_text(manifest.read_text(encoding="utf-8") + "\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "changed during registration"):
            write_project(manifest, candidate, SCHEMA, digest)


if __name__ == "__main__":
    unittest.main()
