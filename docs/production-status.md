# Read-only production status report

Use scripts/production_status.py to audit a project's registered scenes, assets, character references, and planned runtime. It reads the canonical project.json and prints either Markdown (default) or JSON.

## Usage

From the repository root:

\`\`\`bash
python scripts/production_status.py projects/the-clever-little-rabbits/project.json
python scripts/production_status.py projects/mother-magpie/project.json
python scripts/production_status.py projects/the-clever-little-rabbits/project.json --format json
\`\`\`

No third-party dependency or FFmpeg installation is required.

## What it reports

- Workflow status and delivery targets from the project settings.
- Scene order, scene status, target duration, linked assets, and scene notes.
- Registered video duration as an inventory figure only.
- Partial visual assets, scenes with no registered assets, and unlinked assets.
- Asset counts by type and status.
- Character reference gaps, missing scene-to-asset references, duplicate IDs, and planned-runtime mismatches.

## Safety and interpretation

This is a read-only report. It does not update manifests, write reports, approve assets, mark scenes complete, upload media, call a provider, or spend generation credits.

**Registered clip duration is not proof of complete visual coverage.** A scene can contain one or more short clips and still need additional shots. Scene status and human review remain authoritative. In particular, a pending-review or partial clip must not be treated as final coverage merely because its duration is measurable.

Use the Local media intake guide to register an exported file after inspecting it. Use the scene's visual prompt pack to identify missing coverage, then update the manifest only through the reviewed production workflow.
