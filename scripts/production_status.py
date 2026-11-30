#!/usr/bin/env python3
"""Print a read-only inventory of scene, media, and character-reference readiness.

This report describes what is registered in a project manifest. It does not
infer that a scene is complete from clip duration, approve media, or change files.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any


def load_project(path: Path) -> dict[str, Any]:
    try:
        project = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Could not read project manifest {path}: {exc}") from exc
    if not isinstance(project, dict):
        raise ValueError("Project manifest must contain a JSON object.")
    return project


def _number(value: Any) -> float | None:
    if isinstance(value, bool):
        return None
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if math.isfinite(result) and result >= 0 else None


def _sorted_counts(values: list[str]) -> dict[str, int]:
    return dict(sorted(Counter(values).items()))


def build_report(project: dict[str, Any]) -> dict[str, Any]:
    """Build an inventory report without changing the project."""
    if not isinstance(project, dict):
        raise ValueError("Project must be a JSON object.")

    scenes = project.get("scenes", [])
    assets = project.get("assets", [])
    characters = project.get("characters", [])
    if not isinstance(scenes, list) or not isinstance(assets, list) or not isinstance(characters, list):
        raise ValueError("Project scenes, assets, and characters must be arrays.")

    warnings: list[str] = []
    asset_by_id: dict[str, dict[str, Any]] = {}
    duplicate_asset_ids: list[str] = []
    for asset in assets:
        if not isinstance(asset, dict):
            warnings.append("An asset entry is not an object.")
            continue
        asset_id = asset.get("asset_id")
        if not isinstance(asset_id, str) or not asset_id:
            warnings.append("An asset entry has no valid asset_id.")
            continue
        if asset_id in asset_by_id:
            duplicate_asset_ids.append(asset_id)
        else:
            asset_by_id[asset_id] = asset
    if duplicate_asset_ids:
        warnings.append("Duplicate asset IDs: " + ", ".join(sorted(set(duplicate_asset_ids))))

    scene_ids: list[str] = []
    scene_reports: list[dict[str, Any]] = []
    linked_asset_ids: set[str] = set()
    missing_scene_asset_refs: list[str] = []
    scene_statuses: list[str] = []
    partial_scene_ids: list[str] = []
    scenes_without_assets: list[str] = []
    planned_seconds = 0.0

    valid_scenes = [scene for scene in scenes if isinstance(scene, dict)]
    ordered_scenes = sorted(
        valid_scenes,
        key=lambda scene: (
            scene.get("order") if isinstance(scene.get("order"), int) else 10**9,
            str(scene.get("scene_id", "")),
        ),
    )

    for scene in ordered_scenes:
        scene_id = str(scene.get("scene_id") or "unknown-scene")
        scene_ids.append(scene_id)
        status = str(scene.get("status") or "unknown")
        scene_statuses.append(status)
        target = _number(scene.get("target_duration_seconds"))
        if target is not None:
            planned_seconds += target

        raw_asset_ids = scene.get("asset_ids", [])
        if not isinstance(raw_asset_ids, list):
            warnings.append(f"{scene_id}: asset_ids is not an array.")
            raw_asset_ids = []

        scene_assets: list[dict[str, Any]] = []
        video_seconds = 0.0
        partial_visual_asset_ids: list[str] = []
        for raw_id in raw_asset_ids:
            if not isinstance(raw_id, str):
                warnings.append(f"{scene_id}: contains a non-string asset reference.")
                continue
            asset_id = raw_id
            linked_asset_ids.add(asset_id)
            asset = asset_by_id.get(asset_id)
            if asset is None:
                missing_scene_asset_refs.append(f"{scene_id}:{asset_id}")
                continue

            asset_type = str(asset.get("type") or "unknown")
            asset_status = str(asset.get("status") or "unknown")
            duration = _number(asset.get("duration_seconds"))
            if asset_type == "video" and duration is not None:
                video_seconds += duration

            coverage = asset.get("coverage")
            if asset_type in {"video", "image"} and (
                coverage == "partial" or "partial" in asset_status.lower()
            ):
                partial_visual_asset_ids.append(asset_id)

            scene_assets.append({
                "asset_id": asset_id,
                "type": asset_type,
                "status": asset_status,
                "coverage": coverage,
                "duration_seconds": duration,
                "resolution": asset.get("resolution"),
                "aspect_ratio": asset.get("aspect_ratio"),
            })

        if not raw_asset_ids:
            scenes_without_assets.append(scene_id)
        if partial_visual_asset_ids:
            partial_scene_ids.append(scene_id)

        scene_reports.append({
            "scene_id": scene_id,
            "order": scene.get("order"),
            "status": status,
            "beat": scene.get("beat"),
            "target_duration_seconds": target,
            "asset_count": len(scene_assets),
            "assets": scene_assets,
            "video_duration_inventory_seconds": round(video_seconds, 6),
            "partial_visual_asset_ids": partial_visual_asset_ids,
            "missing_asset_ids": [
                item.split(":", 1)[1] for item in missing_scene_asset_refs
                if item.startswith(scene_id + ":")
            ],
            "notes": scene.get("notes"),
        })

    if len(scene_ids) != len(set(scene_ids)):
        warnings.append("Duplicate scene IDs are present.")

    if missing_scene_asset_refs:
        warnings.append(
            "Scene references missing from the asset registry: "
            + ", ".join(sorted(missing_scene_asset_refs))
        )

    settings = project.get("settings") if isinstance(project.get("settings"), dict) else {}
    target_runtime = _number(settings.get("runtime_seconds"))
    runtime_delta = None
    if target_runtime is not None:
        runtime_delta = round(planned_seconds - target_runtime, 6)
        if abs(runtime_delta) > 1:
            warnings.append(
                f"Planned scene durations total {planned_seconds:g}s, "
                f"but project runtime is {target_runtime:g}s."
            )

    character_reference_gaps: list[dict[str, Any]] = []
    character_reference_ids: set[str] = set()
    for character in characters:
        if not isinstance(character, dict):
            warnings.append("A character entry is not an object.")
            continue
        character_id = str(character.get("character_id") or "unknown-character")
        refs = character.get("reference_asset_ids", [])
        if not isinstance(refs, list):
            refs = []
        if not refs:
            character_reference_gaps.append({
                "character_id": character_id,
                "name": character.get("name"),
                "reasons": ["No reference asset is registered."],
            })
            continue

        reasons: list[str] = []
        for ref_id in refs:
            if not isinstance(ref_id, str):
                reasons.append("A reference ID is not a string.")
                continue
            character_reference_ids.add(ref_id)
            ref_asset = asset_by_id.get(ref_id)
            if ref_asset is None:
                reasons.append(f"Reference asset {ref_id} is missing from the asset registry.")
            elif ref_asset.get("type") != "image":
                reasons.append(f"Reference asset {ref_id} is not an image.")
            elif not str(ref_asset.get("status") or "").lower().startswith("approved"):
                reasons.append(f"Reference asset {ref_id} is not marked approved.")
        if reasons:
            character_reference_gaps.append({
                "character_id": character_id,
                "name": character.get("name"),
                "reasons": reasons,
            })

    unlinked_assets = sorted(
        asset_id for asset_id in asset_by_id
        if asset_id not in linked_asset_ids and asset_id not in character_reference_ids
    )

    asset_type_values = [str(a.get("type") or "unknown") for a in asset_by_id.values()]
    asset_status_values = [str(a.get("status") or "unknown") for a in asset_by_id.values()]

    return {
        "project_id": project.get("project_id"),
        "title": project.get("title"),
        "workflow_status": (project.get("workflow") or {}).get("status")
        if isinstance(project.get("workflow"), dict) else None,
        "target": {
            "runtime_seconds": target_runtime,
            "resolution": settings.get("resolution"),
            "aspect_ratio": settings.get("aspect_ratio"),
            "visual_style": settings.get("visual_style"),
        },
        "summary": {
            "scene_count": len(ordered_scenes),
            "planned_scene_seconds": round(planned_seconds, 6),
            "runtime_delta_seconds": runtime_delta,
            "asset_count": len(asset_by_id),
            "scene_status_counts": _sorted_counts(scene_statuses),
            "asset_type_counts": _sorted_counts(asset_type_values),
            "asset_status_counts": _sorted_counts(asset_status_values),
            "scenes_without_registered_assets": scenes_without_assets,
            "scenes_with_partial_visual_assets": partial_scene_ids,
            "characters_with_reference_gaps": len(character_reference_gaps),
        },
        "scenes": scene_reports,
        "character_reference_gaps": character_reference_gaps,
        "unlinked_assets": unlinked_assets,
        "warnings": warnings,
        "interpretation": (
            "Registered clip duration is inventory metadata only. It is not proof "
            "of complete visual coverage, scene approval, or final-film readiness."
        ),
    }


def render_markdown(report: dict[str, Any]) -> str:
    summary = report["summary"]
    target = report["target"]
    lines = [
        f"# Production status — {report.get('title') or report.get('project_id') or 'Project'}",
        "",
        f"- **Project ID:** {report.get('project_id') or 'not set'}",
        f"- **Workflow status:** {report.get('workflow_status') or 'not set'}",
        f"- **Target:** {target.get('runtime_seconds')}s; "
        f"{target.get('resolution') or 'resolution not set'}; "
        f"{target.get('aspect_ratio') or 'aspect ratio not set'}",
        f"- **Scenes:** {summary['scene_count']} "
        f"(planned {summary['planned_scene_seconds']:g}s)",
        f"- **Registered assets:** {summary['asset_count']}",
        "",
        "## Inventory",
        "",
        f"- Scene statuses: {summary['scene_status_counts'] or 'none'}",
        f"- Asset types: {summary['asset_type_counts'] or 'none'}",
        f"- Asset statuses: {summary['asset_status_counts'] or 'none'}",
        f"- Scenes without registered assets: "
        f"{', '.join(summary['scenes_without_registered_assets']) or 'none'}",
        f"- Scenes with partial visual assets: "
        f"{', '.join(summary['scenes_with_partial_visual_assets']) or 'none'}",
        f"- Characters with reference gaps: {summary['characters_with_reference_gaps']}",
        "",
        "## Scene-by-scene inventory",
        "",
        "| Order | Scene | Status | Target (s) | Assets | Video seconds registered* |",
        "|---:|---|---|---:|---:|---:|",
    ]
    for scene in report["scenes"]:
        lines.append(
            f"| {scene.get('order') or ''} | {scene['scene_id']} | {scene['status']} | "
            f"{scene.get('target_duration_seconds') if scene.get('target_duration_seconds') is not None else ''} | "
            f"{scene['asset_count']} | {scene['video_duration_inventory_seconds']:g} |"
        )
        if scene.get("notes"):
            lines.append(f"\n**{scene['scene_id']} notes:** {scene['notes']}")
        if scene.get("assets"):
            labels = [
                f"{asset['asset_id']} ({asset['type']}, {asset['status']}"
                + (f", {asset['duration_seconds']:g}s" if asset["duration_seconds"] is not None else "")
                + ")"
                for asset in scene["assets"]
            ]
            lines.append(f"\n**{scene['scene_id']} assets:** " + "; ".join(labels))

    lines.extend(["", "*Video seconds registered are an inventory total, not scene coverage.*", ""])
    lines.append("## Character reference gaps")
    lines.append("")
    if report["character_reference_gaps"]:
        for gap in report["character_reference_gaps"]:
            lines.append(
                f"- **{gap['name'] or gap['character_id']}**: "
                + " ".join(gap["reasons"])
            )
    else:
        lines.append("- None recorded.")

    lines.extend(["", "## Unlinked assets", ""])
    lines.append(", ".join(report["unlinked_assets"]) if report["unlinked_assets"] else "None.")

    lines.extend(["", "## Warnings", ""])
    if report["warnings"]:
        lines.extend(f"- {warning}" for warning in report["warnings"])
    else:
        lines.append("- None.")

    lines.extend(["", "## Interpretation", "", report["interpretation"], ""])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Path to a project.json manifest")
    parser.add_argument(
        "--format", choices=("markdown", "json"), default="markdown",
        help="Report format (default: markdown)",
    )
    args = parser.parse_args(argv)

    try:
        report = build_report(load_project(args.project))
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
