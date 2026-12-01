#!/usr/bin/env python3
"""Build a copy-ready, read-only VideoExpress scene/shot production packet.

The packet is compiled from the canonical project manifest, script, and visual
prompt pack. It never calls a generation provider or changes project files.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
RABBIT_SCENE_RE = re.compile(r"^(\d+)\.\s+\*\*(.+?)\*\*\s*(.*)$")
MAGPIE_SCENE_RE = re.compile(r"^###\s+Scene\s+(\d{2})\s+â€”\s+(.+)$")
SCRIPT_SCENE_RE = re.compile(r"^###\s+Scene\s+(\d+)\s+â€”\s+(.+)$")


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Could not read project manifest {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("Project manifest must contain a JSON object.")
    return value


def read_text(path: Path, label: str) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"Could not read {label} {path}: {exc}") from exc


def heading_sections(markdown: str) -> list[dict[str, Any]]:
    matches = list(HEADING_RE.finditer(markdown))
    sections: list[dict[str, Any]] = []
    for index, match in enumerate(matches):
        level = len(match.group(1))
        end = len(markdown)
        for later in matches[index + 1 :]:
            if len(later.group(1)) <= level:
                end = later.start()
                break
        sections.append({
            "level": level,
            "title": match.group(2).strip(),
            "body": markdown[match.end() : end].strip(),
        })
    return sections


def extract_section(markdown: str, title_query: str) -> dict[str, Any] | None:
    query = title_query.casefold()
    for section in heading_sections(markdown):
        if query in section["title"].casefold():
            return section
    return None


def extract_scene_prompt(prompt_text: str, order: int) -> tuple[str, str] | None:
    """Support the canonical Magpie H3 headings and Rabbit numbered prompt list."""
    for section in heading_sections(prompt_text):
        match = MAGPIE_SCENE_RE.match("### " + section["title"] if not section["title"].startswith("###") else section["title"])
        if match and int(match.group(1)) == order:
            return match.group(2).strip(), section["body"]

    scene_list = extract_section(prompt_text, "Scene prompts")
    if scene_list:
        for line in scene_list["body"].splitlines():
            match = RABBIT_SCENE_RE.match(line.strip())
            if match and int(match.group(1) == order:
                return match.group(2).strip().rstrip(":"), match.group(3).strip()
    return None


def extract_script_scene(script_text: str, order: int) -> tuple[str, str] | None:
    for section in heading_sections(script_text):
        match = SCRIPT_SCENE_RE.match("### " + section["title"] if not section["title"].startswith("###") else section["title"])
        if match and int(match.group(1)) == order:
            return match.group(2).strip(), section["body"]
    return None



def build_packet(
    project: dict[str, Any],
    prompt_text: str,
    script_text: str,
    scene_id: str,
    shot_heading: str | None = None,
) -> dict[str, Any]:
    scenes = project.get("scenes", [])
    if not isinstance(scenes, list):
        raise ValueError("Project scenes must be an array.")
    scene = next((item for item in scenes if isinstance(item, dict) and item.get("scene_id") == scene_id), None)
    if scene is None:
        raise ValueError(f"Unknown scene ID: {scene_id}")

    order = scene.get("order")
    if not isinstance(order, int) or isinstance(order, bool):
        raise ValueError(f"Scene {scene_id} has no valid integer order.")

    warnings: list[str] = []
    if shot_heading:
        selected = extract_section(prompt_text, shot_heading)
        if selected is None:
            raise ValueError(f"No prompt heading contains: {shot_heading}")
        prompt_title = selected["title"]
        video_prompt = selected["body"]
    else:
        selected_scene_prompt = extract_scene_prompt(prompt_text, order)
        if selected_scene_prompt is None:
            prompt_title, video_prompt = "", ""
            warnings.append(f"No visual prompt section found for {scene_id} (order {order}).")
        else:
            prompt_title, video_prompt = selected_scene_prompt

    script_scene = extract_script_scene(script_text, order)
    if script_scene is None:
        narration_title, narration = "", ""
        warnings.append(f"No script narration section found for {scene_id} (order {order}).")
    else:
        narration_title, narration = script_scene

    characters_by_id = {
        item.get("character_id"): item
        for item in project.get("characters", [])
        if isinstance(item, dict) and isinstance(item.get("character_id"), str)
    }
    assets_by_id = {
        item.get("asset_id"): item
        for item in project.get("assets", [])
        if isinstance(item, dict) and isinstance(item.get("asset_id"), str)
    }
    character_details: list[dict[str, Any]] = []
    reference_details: list[dict[str, Any]] = []

    for character_id in scene.get("character_ids", []):
        character = characters_by_id.get(character_id)
        if character is None:
            warnings.append(f"Scene references unknown character ID: {character_id}")
            continue
        reference_ids = character.get("reference_asset_ids", [])
        if not isinstance(reference_ids, list):
            reference_ids = []
        detail = {
            "character_id": character_id,
            "name": character.get("name"),
            "canonical_description": character.get("canonical_description"),
            "continuity_notes": character.get("continuity_notes", []),
            "reference_asset_ids": reference_ids,
        }
        character_details.append(detail)
        if not reference_ids:
            warnings.append(f"No registered character reference for {character.get('name', character_id)}.")
        for reference_id in reference_ids:
            asset = assets_by_id.get(reference_id)
            if asset is None:
                warnings.append(f"Reference asset {reference_id} for {character_id} is not registered.")
                reference_details.append({"asset_id": reference_id, "registered": False})
                continue
            ref = {
                "asset_id": reference_id,
                "registered": True,
                "type": asset.get("type"),
                "status": asset.get("status"),
                "coverage": asset.get("coverage"),
                "storage_ref": asset.get("storage_ref"),
            }
            reference_details.append(ref)
            if "approved" not in str(asset.get("status", "")).casefold():
                warnings.append(f"Reference asset {reference_id} is not recorded as approved.")
            if asset.get("type") == "video":
                warnings.append(f"Reference asset {reference_id} is video; confirm VideoExpress accepts video references or capture a still.")

    settings = project.get("settings", {}) if isinstance(project.get("settings"), dict) else {}
    style = extract_section(prompt_text, "Master style and continuity prompt")
    character_lock = extract_section(prompt_text, "Character lock") or extract_section(prompt_text, "Character and location lock")
    reference_truth = extract_section(prompt_text, "Reference-source truth")
    continuity = extract_section(prompt_text, "Continuity / editing")

    return {
        "project_id": project.get("project_id"),
        "project_title": project.get("title"),
        "scene_id": scene_id,
        "scene_order": order,
        "scene_title": narration_title or prompt_title,
        "scene_beat": scene.get("beat"),
        "target_duration_seconds": scene.get("target_duration_seconds"),
        "settings": {
            "resolution": settings.get("resolution"),
            "aspect_ratio": settings.get("aspect_ratio"),
            "runtime_seconds": settings.get("runtime_seconds"),
            "frame_rate": settings.get("frame_rate"),
            "visual_style": settings.get("visual_style"),
            "language": settings.get("language"),
            "voice_profile_id": settings.get("voice_profile_id"),
            "music_direction": settings.get("music_direction"),
        },
        "master_style_prompt": style["body"] if style else "",
        "character_lock_prompt": character_lock["body"] if character_lock else "",
        "reference_source_notes": reference_truth["body"] if reference_truth else "",
        "continuity_notes": continuity["body"] if continuity else "",
        "selected_prompt_heading": prompt_title,
        "video_prompt": video_prompt,
        "narration_heading": narration_title,
        "narration_and_dialogue": narration,
        "characters": character_details,
        "reference_assets": reference_details,
        "scene_notes": scene.get("notes"),
        "warnings": warnings,
        "approval_required": True,
        "generation_started": False,
    }


def render_markdown(packet: dict[str, Any]) -> str:
    settings = packet["settings"]
    lines = [
        f"# VideoExpress production packet â€” {packet['project_title']}",
        "",
        f"- Scene: `{packet['scene_id']}` (order {packet['scene_order']})",
        f"- Beat: {packet.get('scene_beat') or 'Not specified'}",
        f"- Target duration: {packet.get('target_duration_seconds') or 'Not specified'} seconds",
        f"- Output: {settings.get('resolution') or 'Not set'}, {settings.get('aspect_ratio') or 'not set'}",
        f"- Visual style: {settings.get('visual_style') or 'Not set'}",
        f"- Voice profile: {settings.get('voice_profile_id') or 'Not configured; keep the same narrator across the film'}",
        "",
        "## Master style prompt",
        packet.get("master_style_prompt") or "No master style section found.",
        "",
        "## Character and continuity lock",
        packet.get("character_lock_prompt") or "No character-lock section found.",
    ]
    for character in packet["characters"]:
        lines.extend([
            "",
            f"### {character.get('name')} (`{character's['character_id']}`)"
            character.get("canonical_description") or "No canonical description recorded.",
        ])
        for note in character.get("continuity_notes", []):
            lines.append(f"- {note}")
    lines.extend(["", "## Reference assets"])
    if packet["reference_assets"]:
        for reference in packet["reference_assets"]:
            lines.append(f"- `{reference['asset_id']}` â€” ­çŞ­éÜz­·*^ºy'£	ìµ«n²·Ÿz·§qè¶ËZ¶ë'¢ÚŞ‚+-z·²Ú+j«y÷«zwël¶ŠÚêŞ~Šç¢ÚŞrŠİyÒVÇ6S ¢Æ–æW2æVæB‚"Òæò&Vv—7FW&VB6†&7FW"&VfW&Væ6R76WG2&RÆ–æ¶VBFòF†—266VæRâ"¢–b6¶WBævWB‚'&VfW&Væ6U÷6÷W&6Uöæ÷FW2"“ ¢Æ–æW2æW‡FVæB…²""Â"222&ö×B×6²&VfW&Væ6RwV–Fæ6R"Â6¶WE²'&VfW&Væ6U÷6÷W&6Uöæ÷FW2%ÕÒ¢Æ–æW2æW‡FVæB…°¢""À¢"22f–FVò&ö×B(	BÛÜH[ÈšY[Ñ^™\ÜÈ‹ˆˆŠŠ”Ù[XİY›Û\ÙXİ[ÛŠŠˆÜXÚÙ]™Ù]
	ÜÙ[XİYÜ›Û\ÚXY[™ÉÊHÜˆ	ÜØÙ[™H›Û\	ßH‹ˆˆ‹ˆXÚÙ]™Ù]
šY[×Ü›Û\ŠHÜˆ“›ÈØÙ[™HšY[È›Û\›İ[™ÈÈ›İÙ[™\˜]H[[Û™H\È™\\™Yˆ‹ˆˆ‹ˆˆÈÈ˜\œ˜][Ûˆ[™X[ÙİYHÛİ\˜ÙH‹ˆXÚÙ]™Ù]
›˜\œ˜][Û—Ø[™ÙX[ÙİYHŠHÜˆ“›È˜\œ˜][ÛˆÙXİ[Ûˆ›İ[™ÈÈ›İÙ[™\˜]H›ÚXÙH[[HØÜš\\ÈÚXÚÙYˆ‹ˆˆ‹ˆ•›ÚXÙH›İNˆ\ÙHÛ™HÛÛœÚ\İ[˜\œ˜]Üˆ›ÚXÙH›İYÚİ]\Èš[Kˆ][İYÜYXÚ\È\ÙˆHØÜš\[™X^H™H›ÚXÙYÙ\\˜][HYˆHY]Üˆİ\ÜÈ]ÈHØ[›ÛšXØ[X[šY™\İÙ\È›İY]ØÚÈH›ÚXÙH›Ùš[Kˆ‹ˆˆ‹ˆˆÈÈØÙ[™HÛÛ[Z]HÈY][™È›İ\È‹ˆXÚÙ]™Ù]
˜ÛÛ[Z]WÛ›İ\ÈŠHÜˆ“›ÈÙ[™\˜[ÛÛ[Z]HÙXİ[Ûˆ›İ[™ˆ‹ˆXÚÙ]™Ù]
œØÙ[™WÛ›İ\ÈŠHÜˆˆ‹ˆˆ‹ˆˆÈÈ™KYÙ[™\˜][ÛˆØ\›š[™ÜÈ‹ˆJBˆYˆXÚÙ]ÉİØ\›š[™ÜÉ×N‚ˆ[™\Ë™^[™
ˆ‹HİØ\›š[™ßHˆ›ÜˆØ\›š[™È[ˆXÚÙ]ÈØ\›š[™ÜÈ—JBˆ[ÙN‚ˆ[™\Ë˜\[™
‹H›Û™H]XİYœ›ÛHHX[šY™\İ[™›Û\XÚËˆŠBˆ[™\Ë™^[™
Âˆˆ‹ˆˆÈÈ™]šY]ÈØ]H‹ˆ‹HÙY\HÙ[™\˜]YÛ\[™[™È™]šY]È[[]ÈXİX[š[Kœ˜[Y\Ë[™Y]Y]H\™H[œÜXİYˆ‹ˆ‹HÛÛ™š\›HH™Y™\™[˜ÙHÚ\˜Xİ\œÈ[™ØØ][ÛˆX]ÚH\›İ™Y\ÜÙ]Ëˆ‹ˆ‹HHÚÜÛ\\È\X[ØÙ[™HÛİ™\˜YÙNÈÈ›İX\šÈH[ØÙ[™HÛÛ\]Hœ›ÛHÛ™HÚİˆ‹ˆ‹H›ÈÙ[™\˜][ÛˆØ\Èİ\YH\ÈXÚÙ]ÛÛ[X[™ˆ‹ˆˆ‹ˆJBˆ™]\›ˆ—ˆ‹š›Ú[Š[™\ÊB‚‚‚™YˆXZ[Š\™İˆ\İÜİ—H›Û™HH›Û™JHOˆ[‚ˆ\œÙ\ˆH\™Ü\œÙK\™İ[Y[\œÙ\Š\ØÜš\[ÛW×ÙØ××ÊBˆ\œÙ\‹˜YØ\™İ[Y[
œ›Ú™Xİ‹\OT][H”]ÈØ[›ÛšXØ[›Ú™XİšœÛÛˆŠBˆ\œÙ\‹˜YØ\™İ[Y[
œØÙ[™WÚY‹[H”ØÙ[™HQ›Üˆ^[\HØÙ[™KLÈŠBˆ\œÙ\‹˜YØ\™İ[Y[
‹K\›Û\È‹\OT][H•š\İX[›Û\XÚÈ
Y˜][ÈÈš\İX[\›Û\Ë›Y™\ÚYH›Ú™XİšœÛÛŠHŠBˆ\œÙ\‹˜YØ\™İ[Y[
‹K\ØÜš\‹\OT][H“˜\œ˜][ÛˆØÜš\
Y˜][ÈÈØÜš\›Y™\ÚYH›Ú™XİšœÛÛŠHŠBˆ\œÙ\‹˜YØ\™İ[Y[
‹K\ÚİZXY[™È‹[H”Ù[XİHÜXÚYšXÈ›Û\\XÚÈXY[™ËK™Ëˆ	Ó™^Û\8 %ÛÛˆÛ›ØÚÜÉÈŠBˆ\œÙ\‹˜YØ\™İ[Y[
‹KY›Ü›X]‹ÚÚXÙ\ÏJ›X\šÙİÛˆ‹šœÛÛˆŠKY˜][H›X\šÙİÛˆŠBˆ\œÙ\‹˜YØ\™İ[Y[
‹K[İ]]‹\OT][H“Ü[Û˜[™]Èİ]]š[NÈ^\İ[™Èš[\È\™H™]™\ˆİ™\Üš][ˆŠBˆ\™ÜÈH\œÙ\‹œ\œÙWØ\™ÜÊ\™İŠB‚ˆ›Û\×Ü]H\™ÜËœ›Û\ÈÜˆ\™ÜËœ›Ú™XİÚ]Û˜[YJš\İX[\›Û\Ë›YŠBˆØÜš\Ü]H\™ÜËœØÜš\Üˆ\™ÜËœ›Ú™XİÚ]Û˜[YJœØÜš\›YŠBˆN‚ˆ›Ú™XİHØYÚœÛÛŠ\™ÜËœ›Ú™Xİ
Bˆ›Û\İ^H™XYİ^
›Û\×Ü]š\İX[›Û\XÚÈŠBˆØÜš\İ^H™XYİ^
ØÜš\Ü]œØÜš\ŠBˆXÚÙ]HZ[ÜXÚÙ]
›Ú™Xİ›Û\İ^ØÜš\İ^\™ÜËœØÙ[™WÚY\™ÜËœÚİÚXY[™ÊBˆ™[™\™YH™[™\—ÛX\šÙİÛŠXÚÙ]
HYˆ\™ÜË™›Ü›X]OH›X\šÙİÛˆˆ[ÙHœÛÛ‹™[\ÊXÚÙ][™[L‹[œİ\™WØ\ØÚZOQ˜[ÙJH
È—ˆ‚ˆYˆ\™ÜË›İ]]‚ˆ\™ÜË›İ]]œ\™[›ZÙ\Š\™[ÏUYK^\İÛÚÏUYJBˆÚ]\™ÜË›İ]]›Ü[Š‹[˜ÛÙ[™ÏH]‹NŠH\Èİ™X[N‚ˆİ™X[KÜš]J™[™\™Y
Bˆš[
ˆ•Ü›İH›ÙXİ[ÛˆXÚÙ]ˆØ\™ÜË›İ]]HŠBˆ[ÙN‚ˆš[
™[™\™Y[™HˆŠBˆ^Ù\
ÔÑ\œ›Ü‹˜[YQ\œ›ÜŠH\È^Î‚ˆš[
ˆ‘T”“ÔˆÙ^ßH‹š[O\Ş\Ëœİ\œŠBˆ™]\›ˆ‚ˆ™]\›ˆ‚‚šYˆ×Û˜[YW×ÈOH—×ÛXZ[—×È‚ˆ˜Z\ÙHŞ\İ[Q^]
XZ[Š
JB