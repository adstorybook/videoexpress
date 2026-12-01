# Copy-ready scene and shot packets

Use `scripts/prepare_scene.py` to compile one scene or one named shot into a copy-ready VideoExpress production packet. The command reads the canonical project manifest, its `visual-prompts.md`, and its `script.md`.

## Examples

Prepare the Rabbit Scene 3 shot-level knock prompt:

```bash
python scripts/prepare_scene.py \
  projects/the-clever-little-rabbits/project.json scene-03 \
  --shot-heading "Next clip — Wolf knocks (10 seconds)"
```

Prepare the complete Magpie Scene 1 prompt block (including its four short coverage prompts):

```bash
python scripts/prepare_scene.py \
  projects/mother-magpie/project.json scene-01
```

Save a packet as a new file without overwriting an existing packet:

```bash
python scripts/prepare_scene.py \
  projects/the-clever-little-rabbits/project.json scene-03 \
  --shot-heading "Next clip — Wolf knocks" \
  --output /path/to/exports/rabbit-scene3-knock-packet.md
```

Use `--format json` for downstream tooling. `--prompts` and `--script` can override the default files beside `project.json`.

## What the packet contains

- Project delivery settings and scene target duration.
- Master style and character-lock text from the canonical prompt pack.
- Exact canonical character descriptions and continuity notes for the scene.
- Registered reference assets, their type/status, and missing-reference warnings.
- The selected scene prompt or exact named shot section.
- The narration/dialogue source text from the canonical script.
- General continuity notes and a mandatory human review gate.

## Safety and interpretation

- Read-only: no project manifest, prompt pack, script, or QA report is changed.
- No provider API is called and no generation credits are spent.
- A packet is a preparation aid, not proof that a clip was generated or approved.
- Missing or unapproved references are surfaced as warnings; do not ignore them when character continuity matters.
- A short shot is partial coverage, not a completed scene.
- The canonical GitHub scripts remain the source of truth. Do not silently substitute alternate expanded retellings or character names.
- The voice profile is shown as unconfigured when no profile ID is locked in the manifest. Keep the same narrator across the film and review any generated speech separately.
