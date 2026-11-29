# Local media intake

Use this command after exporting a clip, still reference, narration file, music track, or sound effect from VideoExpress or another approved provider. It inspects the local file and prepares an asset record for the selected project manifest.

## Safety defaults

- Dry-run is the default. No manifest changes occur unless you pass --write.
- Media files are not uploaded or copied into GitHub; keep large media in approved local or cloud storage and supply its locator with --storage-ref.
- Every new asset is registered as pending_review. The command never approves an asset or marks a scene complete.
- Video/image/audio metadata is read with ffprobe without a shell.
- SHA-256 is calculated for duplicate detection and traceability.
- Duplicate IDs, duplicate checksums, unknown scene IDs, and media/type mismatches are rejected by default.
- Before writing, the candidate manifest is checked against the project schema and cross-reference validator. Writes are atomic and guarded against concurrent manifest edits.

## Prerequisites

- Python 3.12+
- Install repository dependencies with python -m pip install -r requirements.txt
- Install FFmpeg so ffprobe is available on PATH for video, image, voice, music and sound-effect assets. Caption and other file types need no media probe.

## Example: register the next Rabbit shot

First run a dry-run (this does not change the manifest):

~~~bash
python scripts/register_asset.py projects/the-clever-little-rabbits/project.json /path/to/rabbit-wolf-knock.mp4 --asset-id rabbit-scene3-wolf-knock-001 --type video --scene-id scene-03 --storage-ref local:exports/rabbit/rabbit-wolf-knock.mp4 --provider VideoExpress --model "VideoExpress 3.5" --coverage partial --prompt-file /path/to/wolf-knock-prompt.txt
~~~

Inspect the printed metadata and ensure the storage reference points to the place where the media is actually retained. If correct, repeat the same command with --write to update project.json.

The command adds the asset ID to the selected scene but deliberately leaves the scene status unchanged. A 10-second knock shot is only partial Scene 3 coverage; do not mark the scene complete from this clip alone.

## Other asset types

For a master character image, use --type image --coverage reference. For voice/music/SFX use --type voice, --type music, or --type sfx. For captions or other non-media files, use the matching type; the command still records the checksum and storage locator.

Use --provider Runway and the actual model name only when that provider generated the file. The command does not call providers or spend credits.

## Review and assembly

After registering, inspect the actual frames and listen to the audio. Record the review outcome and any correction in the project workflow before using the asset in an assembly plan. Pending assets must not be treated as approved final coverage.
