# Repository guidance for AI assistants

Before creating or revising any VideoExpress.ai 3.5 image prompt, video prompt, scene plan, or production instruction:

1. Read [docs/videoexpress-35-cheatsheet.md](docs/videoexpress-35-cheatsheet.md) first.
2. Read [docs/start-here.md](docs/start-here.md) for the current production state and next action.
3. Read the relevant project's manifest, Character Bible, storyboard, visual prompt pack, and correction history. Do not guess character names, approved references, clip status, or story canon.
4. Apply the tagged prompt structure: [REFERENCE USE], [IDENTITY / CONTINUITY], [SCENE], timed [ACTION], [CAMERA], [LIGHT AND IMAGE], timed [PRODUCTION SOUND], and final [NEGATIVES].
5. Preserve exact character descriptions, costumes, props, location geography, camera axis, screen direction, and lighting across adjacent clips.
6. For chained clips, use the approved previous clip's actual final frame as the next clip's exact opening image when supported. Explicitly plan both the incoming first frame and outgoing final frame.
7. Keep automatic prompt enhancement off for finalized structured prompts. Verify current VideoExpress UI controls because settings may change.
8. Use short, testable clips and change one prompt variable at a time when diagnosing a failure.
9. Record generated assets, prompt versions, settings, review status, continuity handoffs, corrections, and QA evidence in the project records.
10. Never mark an asset or scene approved/complete without evidence. Never spend generation credits, publish, merge, deploy, or change visibility without explicit user approval.

## Source-of-truth order

1. User-approved project canon and decisions.
2. Current project manifest, Character Bible, storyboard, and approved correction records.
3. Repository-wide production rules.
4. The VideoExpress 3.5 cheatsheet and external tutorial/community references.

If sources conflict, stop and surface the conflict rather than silently reconciling it. Do not copy third-party skill source files into this repository; the cheatsheet is an independently written summary with source attribution.
