# VideoExpress

GitHub is the versioned **production brain** for the VideoExpress workflow: story/script versions, storyboard and scene instructions, character bibles, prompts/assets references, corrections, render metadata, QA reports, approvals, publishing records, and analytics insights.

## Start here
- [Production restart and current audit](docs/start-here.md) — current status and next actions
- [Production brain architecture](docs/production-brain.md)
- [Workflow foundation](docs/workflow-foundation.md)
- [VideoExpress 3.5 operator guide](docs/videoexpress-3-5-operator-guide.md) — supported browser workflow for references, clips, voices, timeline, and export
- [Local production toolchain](docs/production-toolchain.md) — export, register, assemble, inspect, and review
- [Local video assembly](docs/video-assembly.md)
- [Export inspection and QA report](docs/render-inspection.md)
- [Channel publishing, QA and feedback](docs/channel-publishing-and-feedback.md)
- [Read-only production status report](docs/production-status.md) — scene, asset, and character-reference inventory
- [Local media intake](docs/media-ingestion.md) — inspect and register exported clips and audio

## Projects
- [The Clever Little Rabbits](projects/the-clever-little-rabbits/) — source-checked 5-minute draft, 10-scene storyboard and partial generated assets.
- [Mother Magpie](projects/mother-magpie/) — source-checked 5-minute draft, 9-scene storyboard; assets not yet generated.
- [Reusable project template](projects/_template/)

The original scanned storybook was inspected previously, but the source PDF is not currently available in the Library search. Existing scripts remain drafts. A separate expanded workflow document has alternate character names and 14-scene versions; do not mix it with the GitHub source-checked drafts without reconciliation/approval.

## Media intake and status

After exporting media from VideoExpress, inspect and register it with the safe local intake command. It records a checksum and measured metadata, attaches the asset to a scene, and leaves it pending review. It does not upload media or mark scenes complete. See [Local media intake](docs/media-ingestion.md).

To see the current registered inventory without changing project files:

```bash
python scripts/production_status.py projects/the-clever-little-rabbits/project.json
python scripts/production_status.py projects/mother-magpie/project.json
```

## Local render toolchain

The repository includes local FFmpeg assembly and FFprobe inspection utilities. They work on exported media; they do not call VideoExpress or Runway APIs and do not spend generation credits.

See [Local production toolchain](docs/production-toolchain.md) for the safe end-to-end sequence. Generated video/audio files and render outputs should remain outside Git.

## Validation

Python 3.12+ and FFmpeg/FFprobe for media operations:

```bash
python -m pip install -r requirements.txt
python scripts/validate_project.py projects/the-clever-little-rabbits/project.json
python scripts/validate_project.py projects/mother-magpie/project.json
python -m unittest discover -s tests -v
```

GitHub Actions validates manifests and tests on pushes to feature branches and pull requests to main or the foundation branch.

- [Project manifest schema](schemas/project.schema.json)
- [Correction entry schema](schemas/correction.schema.json)
- [QA report schema](schemas/qa-report.schema.json)
- [Assembly plan schema](schemas/assembly-plan.schema.json)

## Scope and safety

This repository is not a web app or automatic VideoExpress renderer. VideoExpress API availability is unverified. Use the signed-in browser editor unless official API documentation/support confirms a supported integration. Store large media outside Git and reference them with metadata/checksums. Never commit credentials.

The assembly utility creates a local linear draft only; transitions, captions, and visual effects should be completed in VideoExpress or an editor. The final video must be watched end-to-end and checked before approval. Publishing, visibility, or scheduling require explicit user approval and upload readback verification.
