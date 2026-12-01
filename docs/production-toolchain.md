# Local production toolchain

This guide connects the repository's canonical project manifests and local media tools into one repeatable workflow:

1. Prepare and export clips/audio in VideoExpress.
2. Register each export in the correct project manifest.
3. Assemble an ordered draft MP4 with FFmpeg.
4. Inspect the resulting MP4 with FFprobe.
5. Watch the complete film and record human approval separately.

The tools in this guide operate on local files. They do not call VideoExpress or Runway APIs, control a browser, spend generation credits, upload files, or publish to YouTube.

## Requirements

- Python 3.12+
- Install Python dependencies: `python -m pip install -r requirements.txt`
- FFmpeg and FFprobe on `PATH` for media probing and assembly
- Exported VideoExpress clips, narration, music, and any other audio stored outside Git

## 1. Check the project before production

From the repository root:

```bash
python scripts/validate_project.py projects/the-clever-little-rabbits/project.json
python scripts/production_status.py projects/the-clever-little-rabbits/project.json
python scripts/validate_project.py projects/mother-magpie/project.json
python scripts/production_status.py projects/mother-magpie/project.json
```

Use the canonical manifest and prompt pack for each film. Do not substitute the separate expanded-retelling scripts without an explicit story/canon reconciliation.

## 2. Export and register media

Export a short scene clip or audio file from VideoExpress. Keep the original export in a local media folder or approved storage location outside Git.

Run media intake in dry-run mode first:

```bash
python scripts/register_asset.py projects/the-clever-little-rabbits/project.json /path/to/rabbit-wolf-knock.mp4 --asset-id rabbit-scene3-wolf-knock-001 --type video --scene-id scene-03 --storage-ref local:exports/rabbit/rabbit-wolf-knock.mp4 --provider VideoExpress --model "VideoExpress 3.5" --coverage partial --prompt-file /path/to/wolf-knock-prompt.txt
```

Review the measured metadata, checksum, scene association, and storage reference. If they are correct, repeat the same command with `--write`. New assets remain `pending_review`; the tool does not approve them or mark the scene complete.

Use a distinct asset ID for each shot. A short clip can be partial coverage of a longer scene. Do not stretch a 6–10 second shot to represent a complete 30-second scene.

## 3. Prepare an assembly plan

Copy `examples/assembly-plan.example.json` to a new plan file inside the repository's `examples/` folder, for example `examples/rabbits-assembly-plan.json`. Replace every placeholder media path with the real exported file path. Paths in the plan are resolved relative to the plan file.

List clips in exact storyboard order. Add trims only when they have been reviewed. The sum of clip durations must match the manifest's 300-second target within the default ±1-second tolerance for a full assembly.

Add narration and music as explicit audio tracks. Source audio embedded in video clips is not carried into the final mix. Keep music gain low enough that narration remains clear.

Generated media and output MP4s should be stored in ignored local folders such as `media/`, `audio/`, and `renders/`, not committed to Git.

## 4. Validate and assemble

First validate the plan without rendering:

```bash
python scripts/assemble_render.py examples/rabbits-assembly-plan.json --dry-run
```

If the plan is valid and all inputs exist, assemble the draft:

```bash
python scripts/assemble_render.py examples/rabbits-assembly-plan.json
```

The default is a full-runtime assembly with at least one audio track. A shorter rough cut requires `--allow-partial-preview`; a silent visual-only rough cut requires `--allow-silent-preview`. These flags are for previews, not final delivery. The output must be a new MP4 path; existing outputs and source files are never overwritten.

The utility is a linear assembler. It does not add transitions, captions, or visual effects. Finish those in VideoExpress or an editor before final export if they are required.

## 5. Inspect the exported MP4

Run the technical QA inspector on the resulting MP4:

```bash
python scripts/inspect_render.py projects/the-clever-little-rabbits/project.json renders/rabbits-preview.mp4 --output renders/rabbits-preview-qa.json
```

The report checks the MP4 container, video/audio streams, duration, resolution, aspect ratio, frame rate, codec, and SHA-256. Store the report outside the canonical project folders until it has been reviewed.

A technically passing report is still `incomplete`: it never marks the film as watched or approved. If the file changes, run inspection again because the checksum identifies the exact inspected file.

## 6. Human review and approval

Watch the entire movie from beginning to end. Check:

- Character identity, outfits, size, and facial continuity across every cut.
- Scene order, story accuracy, and continuity of locations and props.
- Smooth transitions and absence of jumps, duplicated frames, or unexplained scene changes.
- Narration timing, pronunciation, dialogue, music level, and sound effects.
- Caption spelling, timing, legibility, and safe placement.
- Exact runtime, 1920×1080 resolution, 16:9 aspect ratio, and audible final mix.

Record timecodes and corrections in the project's correction history. Only a human review may set full-watch and approval fields. A successful assembly or metadata report is not approval to publish.

## Current integration boundary

The repository deliberately uses the VideoExpress browser editor for generation until VideoExpress publishes and support confirms an official API contract. Do not reverse-engineer undocumented endpoints or reuse browser session cookies. The local tools are provider-neutral and can also assemble approved Runway exports if video generation becomes available in the connected account.
