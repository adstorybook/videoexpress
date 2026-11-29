#!/usr/bin/env python3
"""Inspect a local media file and safely register it in a VideoExpress manifest.

Dry-run is the default. This tool never uploads media, spends generation credits,
approves assets, or marks a scene complete. Pass --write to update the manifest.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from scripts.validate_project import validate_project

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "schemas" / "project.schema.json"
ASSET_TYPES = {"image", "video", "voice", "music", "sfx", "caption", "thumbnail", "other"}
VISUAL_TYPES = {"image", "video", "thumbnail"}
IMAGE_TYPES = {"image", "thumbnail"}
AUDIO_TYPES = {"voice", "music", "sfx"}
ASSET_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def positive_float(value: Any) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) and number > 0 else None


def parse_fraction(value: Any) -> float | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        if "/" in value:
            numerator, denominator = value.split("/", 1)
            denominator_number = float(denominator)
            if denominator_number == 0:
                return None
            value = float(numerator) / denominator_number
        return positive_float(value)
    except (TypeError, ValueError, ZeroDivisionError):
        return None


def probe_media(path: Path, ffprobe: str = "ffprobe", timeout: int = 60) -> dict[str, Any]:
    """Read streams and duration with ffprobe; never invoke a shell."""
    executable = shutil.which(ffprobe)
    if executable is None:
        raise RuntimeError(f"ffprobe was not found ({ffprobe!r}); install FFmpeg and add ffprobe to PATH.")
    if timeout <= 0:
        raise ValueError("ffprobe timeout must be greater than zero.")
    command = [
        executable, "-v", "error", "-show_entries",
        "format=duration,format_name:stream=codec_type,codec_name,width,height,"
        "r_frame_rate,avg_frame_rate,sample_rate,channels,duration",
        "-of", "json", str(path),
    ]
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=False, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"ffprobe timed out after {timeout} seconds.") from exc
    except OSError as exc:
        raise RuntimeError(f"Could not start ffprobe: {exc}") from exc
    if result.returncode:
        raise RuntimeError(f"ffprobe failed: {(result.stderr or 'no diagnostic output').strip()[:1000]}")
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("ffprobe returned invalid JSON.") from exc
    if not isinstance(data, dict) or not isinstance(data.get("streams"), list):
        raise RuntimeError("ffprobe response must contain a JSON object with a streams array.")
    streams = data["streams"]
    video = next((s for s in streams if isinstance(s, dict) and s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if isinstance(s, dict) and s.get("codec_type") == "audio"), None)
    fmt = data.get("format") if isinstance(data.get("format"), dict) else {}
    duration = positive_float(fmt.get("duration"))
    if duration is None:
        durations = [
            value for value in (
                positive_float(video.get("duration")) if video else None,
                positive_float(audio.get("duration")) if audio else None,
            ) if value is not None
        ]
        duration = max(durations) if durations else None
    return {"format_name": fmt.get("format_name"), "duration_seconds": duration,
            "video_stream": video, "audio_stream": audio}


def aspect_ratio(width: int, height: int) -> str:
    divisor = math.gcd(width, height)
    return f"{width // divisor}:{height // divisor}"


def register_asset(
    project: dict[str, Any], media_path: Path, *, asset_id: str, asset_type: str,
    storage_ref: str, scene_id: str | None = None, provider: str | None = "VideoExpress",
    model: str | None = None, prompt: str | None = None, source_uri: str | None = None,
    rights_note: str | None = None, coverage: str = "partial",
    ffprobe: str = "ffprobe", timeout: int = 60, allow_duplicate_checksum: bool = False,
) -> tuple[dict[str, Any], dict[str, Any]]:
    if not isinstance(project, dict):
        raise ValueError("Project manifest must be a JSON object.")
    if not ASSET_ID_RE.fullmatch(asset_id or ""):
        raise ValueError("Asset ID must start with a letter/number and contain only letters, numbers, dot, underscore or hyphen (max 128 characters).")
    if asset_type not in ASSET_TYPES:
        raise ValueError(f"Unsupported asset type: {asset_type}")
    if not isinstance(storage_ref, str) or not storage_ref.strip():
        raise ValueError("A non-empty --storage-ref is required; this tool does not upload files.")
    if coverage not in {"full", "partial", "reference"}:
        raise ValueError("coverage must be full, partial or reference.")
    if not media_path.is_file():
        raise ValueError(f"Media file does not exist or is not a regular file: {media_path}")

    assets = project.get("assets", [])
    if not isinstance(assets, list):
        raise ValueError("Project assets must be an array.")
    if any(isinstance(a, dict) and a.get("asset_id") == asset_id for a in assets):
        raise ValueError(f"Asset ID already exists: {asset_id}")

    checksum = f"sha256:{sha256_file(media_path)}"
    duplicates = [a.get("asset_id") for a in assets if isinstance(a, dict) and a.get("checksum") == checksum]
    if duplicates and not allow_duplicate_checksum:
        raise ValueError(f"File checksum already belongs to {', '.join(map(str, duplicates))}; reuse that asset or pass --allow-duplicate-checksum.")

    media = None
    if asset_type in VISUAL_TYPES | AUDIO_TYPES:
        media = probe_media(media_path, ffprobe=ffprobe, timeout=timeout)
    video = media.get("video_stream") if media else None
    audio = media.get("audio_stream") if media else None
    if asset_type == "video" and (not video or not media.get("duration_seconds")):
        raise ValueError("A video asset must have a video stream and measurable positive duration.")
    if asset_type in IMAGE_TYPES and (
        not video or not isinstance(video.get("width"), int) or not isinstance(video.get("height"), int)
        or video["width"] <= 0 or video["height"] <= 0
    ):
        raise ValueError("An image/thumbnail asset must have a measurable image stream.")
    if asset_type in AUDIO_TYPES and (not audio or not media.get("duration_seconds")):
        raise ValueError(f"A {asset_type} asset must have an audio stream and measurable positive duration.")

    created_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    record: dict[str, Any] = {
        "asset_id": asset_id, "type": asset_type, "status": "pending_review",
        "provider": provider.strip() if provider and provider.strip() else None,
        "model": model.strip() if model and model.strip() else None,
        "prompt": prompt.strip() if prompt and prompt.strip() else None,
        "source_uri": source_uri.strip() if source_uri and source_uri.strip() else None,
        "storage_ref": storage_ref.strip(), "checksum": checksum,
        "rights_note": rights_note.strip() if rights_note and rights_note.strip()
        else "Rights/usage note not supplied; verify before publication.",
        "created_at": created_at,
    }
    if asset_type in VISUAL_TYPES:
        record["coverage"] = coverage
    if media:
        duration = media.get("duration_seconds")
        if asset_type == "video" or asset_type in AUDIO_TYPES:
            record["duration_seconds"] = round(float(duration), 6)
        if video:
            width, height = video.get("width"), video.get("height")
            if isinstance(width, int) and isinstance(height, int) and width > 0 and height > 0:
                record["resolution"] = f"{width}x{height}"
                record["aspect_ratio"] = aspect_ratio(width, height)
            fps = parse_fraction(video.get("avg_frame_rate")) or parse_fraction(video.get("r_frame_rate"))
            if fps:
                record["frame_rate"] = round(fps, 6)
        if audio:
            if audio.get("sample_rate") is not None:
                record["sample_rate"] = str(audio["sample_rate"])
            if audio.get("channels") is not None:
                record["channels"] = int(audio["channels"])

    candidate = copy.deepcopy(project)
    candidate.setdefault("assets", []).append(record)
    if scene_id:
        scene = next((s for s in candidate.get("scenes", []) if s.get("scene_id") == scene_id), None)
        if scene is None:
            raise ValueError(f"Scene not found in project manifest: {scene_id}")
        scene.setdefault("asset_ids", []).append(asset_id)
    workflow = candidate.get("workflow")
    if isinstance(workflow, dict):
        status = workflow.get("status", "assets_generating")
        workflow["updated_at"] = created_at
        workflow.setdefault("history", []).append({
            "status": status, "at": created_at,
            "note": f"Registered {asset_type} asset {asset_id} as pending review"
            + (f" and attached it to {scene_id}." if scene_id else "."),
            "actor": "register_asset.py",
        })
    return candidate, record


def validate_candidate(project: dict[str, Any], project_path: Path, schema_path: Path) -> None:
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=project_path.parent,
            prefix=".videoexpress-check-", suffix=".json", delete=False,
        ) as handle:
            json.dump(project, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
            temporary = Path(handle.name)
        errors = validate_project(temporary, schema_path)
        if errors:
            raise ValueError("Candidate manifest failed validation:\n" + "\n".join(errors))
    finally:
        if temporary:
            temporary.unlink(missing_ok=True)


def write_project(project_path: Path, project: dict[str, Any], schema_path: Path, expected_checksum: str) -> None:
    validate_candidate(project, project_path, schema_path)
    if sha256_file(project_path) != expected_checksum:
        raise RuntimeError("Project manifest changed during registration; reload it before retrying.")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=project_path.parent,
            prefix=".videoexpress-write-", suffix=".json", delete=False,
        ) as handle:
            json.dump(project, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
            temporary = Path(handle.name)
        os.chmod(temporary, project_path.stat().st_mode & 0o777)
        if sha256_file(project_path) != expected_checksum:
            raise RuntimeError("Project manifest changed before write; no changes were saved.")
        os.replace(temporary, project_path)
        temporary = None
    finally:
        if temporary:
            temporary.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Path to project.json")
    parser.add_argument("media", type=Path, help="Local media file to inspect")
    parser.add_argument("--asset-id", required=True)
    parser.add_argument("--type", dest="asset_type", choices=sorted(ASSET_TYPES), required=True)
    parser.add_argument("--storage-ref", required=True, help="Stable local/cloud locator; no upload is performed")
    parser.add_argument("--scene-id")
    parser.add_argument("--provider", default="VideoExpress")
    parser.add_argument("--model")
    prompts = parser.add_mutually_exclusive_group()
    prompts.add_argument("--prompt")
    prompts.add_argument("--prompt-file", type=Path)
    parser.add_argument("--source-uri")
    parser.add_argument("--rights-note")
    parser.add_argument("--coverage", choices=["full", "partial", "reference"], default="partial")
    parser.add_argument("--ffprobe", default="ffprobe")
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--allow-duplicate-checksum", action="store_true")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--write", action="store_true", help="Persist the manifest; default is dry-run")
    args = parser.parse_args(argv)
    try:
        project_path = args.project.expanduser().resolve()
        media_path = args.media.expanduser().resolve()
        schema_path = args.schema.expanduser().resolve()
        if project_path == media_path:
            raise ValueError("The media file and project manifest must be different files.")
        original_checksum = sha256_file(project_path)
        project = json.loads(project_path.read_text(encoding="utf-8"))
        prompt = args.prompt_file.read_text(encoding="utf-8") if args.prompt_file else args.prompt
        candidate, asset = register_asset(
            project, media_path, asset_id=args.asset_id, asset_type=args.asset_type,
            storage_ref=args.storage_ref, scene_id=args.scene_id, provider=args.provider,
            model=args.model, prompt=prompt, source_uri=args.source_uri, rights_note=args.rights_note,
            coverage=args.coverage, ffprobe=args.ffprobe, timeout=args.timeout,
            allow_duplicate_checksum=args.allow_duplicate_checksum,
        )
        if args.write:
            write_project(project_path, candidate, schema_path, original_checksum)
            mode = "written"
        else:
            validate_candidate(candidate, project_path, schema_path)
            mode = "dry_run"
        print(json.dumps({"mode": mode, "project": str(project_path), "asset": asset,
                          "attached_scene": args.scene_id, "approval": "pending_review"},
                         indent=2, ensure_ascii=False))
        if not args.write:
            print("Dry run only; pass --write to update the project manifest.", file=sys.stderr)
        return 0
    except (OSError, json.JSONDecodeError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
