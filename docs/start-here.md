# Start here — VideoExpress production reset and audit

**Audited:** 2026-12-02  
**Active development branch:** `feat/video-pipeline-foundation`  
**Repository:** https://github.com/adstorybook/videoexpress  
**Channel:** TheStorybook_ad

This is the current source of truth for restarting the production workflow from the beginning. Keep production records on the development branch; do not merge into `main`, publish, or change upload visibility without explicit approval.

## 0. Project audit

- The foundation branch contains story manifests, scripts, storyboards, scene prompts, schemas, validation, tests, workflow documentation, and GitHub Actions.
- The validator and regression suite are in place. The last independently verified full test run recorded in the production log is [#46381277091](https://github.com/adstorybook/videoexpress/actions/runs/46381277091) on commit `ceaafecdf271a6a2fa122bb09c9c5868ccae958a` (31 tests and both manifest validators passed). The branch head at the 2026-12-02 audit start (`eb95a62287d33ecf439917013261fdb2cd7f6ea2`) returned no combined status entries and no commit-associated workflow runs; do not claim CI passed for that head. Recheck the new push-triggered run after today's changes.
- **Branch safety:** at the 2026-12-02 audit start, `feat/video-pipeline-foundation` was **141 commits ahead and 2 behind** `main`. Sixteen audit commits from this run (including the follow-up prompt-marker correction and regression test) will leave the branch **157 ahead and 2 behind** if this update succeeds. The branches remain diverged. The two main-only commits add separate Hare-and-Tortoise workflow notes and a future five-story series handler; these are not part of the current two-film scope. Do not merge or cherry-pick without explicit approval.
- VideoExpress 3.5 is available through the signed-in browser editor. A field labelled API key is not proof of a documented API; the API integration remains unverified.
- The original scanned story PDF is not currently available in the Library search. Existing GitHub scripts were previously source-checked; if exact source re-verification is needed, re-upload the PDF.
- A separate user workflow document contains expanded 14-scene retellings and character names (e.g. Mama Hazel/Pip/Clover/Nutmeg/Grizzle and Mama Nell/Tilly/Dot/Dash/Pebble/Button). It differs from the GitHub drafts' scene counts and some character descriptions. **Do not silently mix these versions.** The GitHub source-checked drafts remain the working canon until the user approves a reconciliation.

## 1. Locked output targets

For each story:
- Separate 5-minute film (300 seconds)
- Landscape 16:9
- 1920×1080 Full HD
- Pixar-inspired 3D storybook look (descriptive style only)
- English narration, consistent voice, music under narration, checked captions
- Short title/end cards within the runtime
- MP4 export, full-film review before approval

## 2. Story 1 — The Clever Little Rabbits

**Status:** Assets generating; no finished scene or film yet.

Reviewed partial assets in VideoExpress:
1. `rabbit-opening-clip-001` — 6.04 sec family opening/reference
2. `rabbit-scene2-hug-001` — 6.04 sec mother and children hug; partial Scene 2
3. `rabbit-scene2-departure-001` — 6.04 sec mother leaves and children wave; partial Scene 2
4. `rabbit-scene3-wolf-arrival-001` — 10.04 sec wolf approaches cottage; partial Scene 3
5. `wolf-character-reference-001` — approved Wolf reference stored in VideoExpress; original file/checksum unavailable

**Next shot to generate (sequence order):** (1) 10-second Wolf knocks at the cottage door; (2) rabbits hear/react to the knock; (3) Wolf imitates Mother Rabbit's voice; (4) rabbits refuse and recognize the voice. Prompts have been shared for all four, but **no uploaded clips are logged for these shots as of 2026-11-29**. Scene 2 also still needs a clear visual safety-instruction shot. Use the approved Wolf reference for Wolf shots; rabbit group reference for interior reaction shots; if available, add a cottage frame to anchor exterior location. Do not skip the knock/reaction beats.

The four video clips are partial coverage only. Do not stretch them to fill long scenes or claim any scene is complete.

## 3. Story 2 — Mother Magpie

**Status:** Script/storyboard draft; no generated assets logged.

The visual prompt pack contains copy-ready reference prompts for both mothers, both chick pairs, the blue eagle, and the tree with two nests, plus the mandatory exact-frame handoff standard. Start with:
1. Generate and approve the character reference sheets and location reference.
2. A wide establishing clip showing the same large tree and exactly two nests (two chicks in each nest).
3. Lock nest geography and chick markings before scene generation.

Maintain source-story constraints: Mother A is carried away and does not return; the neighbor mother adopts the two chicks; the final family has four chicks; eagle sequence is non-graphic.

## 4. Production sequence

1. **Canon check:** confirm title, script, scene count, character descriptions, and source accuracy; reconcile the separate expanded workflow document before adopting it.
2. **Character references:** create and approve one master image per character plus a group/location reference.
3. **Scene coverage:** generate short 5–10 second clips; track prompt, reference IDs, duration, resolution, frame rate, asset ID, and review status. Longer scenes require multiple coverage shots.
4. **Narration:** use one consistent narrator; record/produce narration separately from visual clips if generated speech is unreliable.
5. **Assembly:** arrange coverage to storyboard timings; add narration, music, SFX, transitions, captions, and title/end cards.
6. **Preview export:** private/draft MP4, 1080p; inspect full runtime and audio/video quality.
7. **QA and corrections:** watch the complete video; record scene/timecode defects and correction outcomes in GitHub.
8. **Final export:** recheck exact runtime, Full HD, 16:9, sound, captions, continuity, and story accuracy.
9. **Publishing:** only after explicit user approval; confirm Made for Kids setting, title/description/tags/thumbnail, visibility and schedule. Verify upload readback.

## 5. API and automation

Until VideoExpress provides official API documentation and support confirms the endpoint/authentication/job/export capabilities, use the browser editor with user-guided steps. Never reverse-engineer undocumented endpoints, use session cookies as credentials, or commit API keys. No paid generation should be triggered without the user's clear approval of the action/credits.

## 6. Current handoff

- **Rabbit:** generate the 10-second Wolf-knocking shot next. Use `wolf-character-reference-001`; for the second reference, prefer a still from the final seconds of `rabbit-scene3-wolf-arrival-001` (or that clip itself if video references are supported) so the knock matches the cottage immediately preceding it. The arrival cottage differs somewhat from earlier family shots; keep that mismatch flagged rather than switching cottages mid-sequence. The approved Rabbit-family opening is a video reference, not a registered still; capture a still from it if image-only reference is required. Keep the door closed and show three distinct knocks. The new clip review gate is in `projects/the-clever-little-rabbits/visual-prompts.md`. Continue in strict order with rabbit reaction, Wolf imitation, and refusal. No clips for those beats have been received as of 2026-11-30.
- **Magpie:** begin character references and establishing-tree shot once the character design/canon is reconciled.
- **Repository:** record every generated/reviewed asset in the manifest and production log; run validation after edits.
- **QA baselines:** both projects now have `qa-report.json` linked from their manifests. Both reports are `incomplete`, pre-render only, with `full_watch_completed=false` and `approval.approved=false`.
- **Validation:** the manifest validator checks character reference asset IDs against the asset registry. The Magpie prompt/manifest alignment regression test passed in GitHub Actions run [#128](https://github.com/adstorybook/videoexpress/actions/runs/46241703392).


## 2026-11-27 handoff note
The Rabbit knock prompt now includes explicit VideoExpress setup and clip acceptance criteria. The shot is not generated yet. When the user supplies the MP4, inspect frames and actual metadata before registering it; do not promote Scene 3 to complete based on one 10-second clip. The latest pre-update GitHub Actions run passed; the run for today's commits remains pending verification.


## 2026-11-28 handoff note
- Pre-update live comparison: `feat/video-pipeline-foundation` was **95 commits ahead and 2 behind** `main`; the branch remains diverged. Do not merge or modify `main` without explicit approval.
- The pre-update branch-head validation run for `6fbcf00a4203fe98e17ef31fc1f550bca158f65e` succeeded (GitHub Actions run [45964657962](https://github.com/adstorybook/videoexpress/actions/runs/45964657962)). The current audit commit triggers a new push validation.
- Rabbit: four partial video clips plus one approved Wolf reference. The opening reference is 6.04 seconds, 1920×1080, 16:9. Mother departure is Scene 2; Wolf arrival is Scene 3. The 10-second Wolf knock remains the next user-generated shot.
- Scene 2 also needs an explicit safety-instruction pickup before final assembly; its new prompt is in `visual-prompts.md`. Keep it on the backlog after the active Scene 3 knock/reaction/imitation/refusal sequence.
- Magpie: nine planned scenes / 300 seconds, seven character designs, no generated reference images or footage. Approve character and two-nest location references before the establishing shot.
- Both QA reports remain pre-render and incomplete. No final render, full watch, publication approval or upload is recorded.


## 2026-11-29 handoff note
- Pre-update live comparison: `feat/video-pipeline-foundation` is **104 commits ahead and 2 behind** `main`; it remains diverged. Do not merge or modify `main`.
- Rabbit: no new MP4 or still reference is registered. Four partial videos and one approved Wolf image reference remain. Generate the 10-second Wolf knock next; do not mark Scene 3 complete from that clip alone.
- Magpie: corrected a prompt/storyboard mismatch. The nine prompt headings now exactly match the nine manifest beats; four 5–9-second clips per scene sum to the target scene duration. A regression test protects this mapping.
- Magpie still has no generated character references or footage. Generate/approve both mothers, both chick pairs, the eagle, and the two-nest tree reference before the establishing shot.
- CI for the newly added Magpie prompt-alignment test is pending; verify the push-triggered Actions result before reporting it as passed.
- Both QA reports remain pre-render and incomplete. No final render, full watch, publication approval, or upload is recorded.


## 2026-11-29 — Safe media intake
- Added a local media-registration command at scripts/register_asset.py with a dry-run default. It uses ffprobe without a shell to capture duration, resolution, aspect ratio, frame rate, and audio stream details where relevant; it calculates SHA-256 and validates the candidate project manifest before an explicit write.
- The command attaches a new asset ID to an optional scene but always leaves the asset pending_review and leaves scene status unchanged. It does not upload media, spend provider credits, approve assets, or mark a scene complete.
- Usage and safeguards are documented in docs/media-ingestion.md. New unit tests cover metadata extraction, duplicate protection, media-type validation, scene linking, and atomic/stale-manifest write protection. GitHub Actions run [#129](https://github.com/adstorybook/videoexpress/actions/runs/46242874341) passed on commit 9c7214193143ca13a7a66e251e6c7c2132504586: all 22 unit tests and both project-manifest validators succeeded.
- Rabbit remains blocked on the 10-second Wolf-knocking clip; no new MP4 was received in this run. The next scene sequence remains knock → rabbit reaction → Wolf imitation → rabbit refusal.
- Mother Magpie remains at reference-image preparation; no generated assets are registered. Runway is authenticated, but the connected workspace currently exposes image models only; video, speech, music, and sound-effect models are unavailable. No Runway generation was initiated.
- The current VideoExpress browser editor could not be operated from this automation context. No VideoExpress credits were spent and no publishing occurred.


## 2026-11-30 audit update
- Added a read-only production inventory command:
  - python scripts/production_status.py projects/the-clever-little-rabbits/project.json
  - python scripts/production_status.py projects/mother-magpie/project.json
- The report distinguishes registered video duration from actual scene coverage and surfaces missing scene assets and character-reference gaps. It does not change manifests or approvals.
- Latest CI validation: [run #46381043133](https://github.com/adstorybook/videoexpress/actions/runs/46381043133) passed on commit 853eb3de897da755b149fe934c394fab8cbebea8 (30 tests plus both project-manifest validators).
- Current inventory is unchanged: Rabbit has four partial videos and one approved Wolf reference; Magpie has no generated assets and seven character references still to create.
- Runway is connected, but this workspace has image models only; video, speech, music and sound-effect models are unavailable, and no saved workflows exist. No credits were spent.
- The FFprobe inspector and FFmpeg assembler remain in unmerged draft PR branches (#2 and #3); neither is in the active foundation branch. PR #3 depends on PR #2. No merge was attempted.
- No new VideoExpress clip was received. The next Rabbit shot remains the 10-second Wolf knock, then rabbit reaction, Wolf imitation and refusal.


## 2026-11-30 reference continuity clarification
- Rabbit-family opening `rabbit-opening-clip-001` is a registered approved **video** visual reference (6.041667s, 1920×1080, 16:9), not an image asset. No Rabbit character still images are registered. Use the clip as a reference only if supported; otherwise capture/export a still before relying on an image-only reference slot.
- For the next Wolf knock, use the last frame of `rabbit-scene3-wolf-arrival-001` as the immediate cottage/location anchor if a second reference is supported. This preserves the Scene 3 cut; the difference from earlier family-cottage shots remains an open QA warning.
- Live inventory remains four partial Rabbit videos plus one approved Wolf image reference; Mother Magpie has zero registered assets and seven character-reference gaps. No new media was received in this audit.


## 2026-12-01 handoff note
- Live comparison at audit start: `feat/video-pipeline-foundation` is **127 commits ahead and 2 behind** `main` (diverged). The checked branch head was `9a12df5f722afe554e47e4515d6d8a6c23f10855`; do not merge, cherry-pick, or modify `main`.
- Live manifest audit: Rabbit has 10 planned scenes / 300 seconds, five registered assets (four partial videos plus one approved Wolf image), and four Rabbit character still-reference gaps. The approved opening is a 6.041667-second 1920×1080 16:9 **video** reference, not a still. Mother Magpie has nine planned scenes / 300 seconds, zero registered assets, and seven character-reference gaps.
- Corrected stale Scene 2 wording that called the Rabbit-family opening a saved image. The prompt pack now consistently says it is a video; use it only if VideoExpress supports video references, otherwise capture/export and register a still before selecting an image-only reference slot.
- Separated Scene 3 arrival from the dedicated knock pickup. The 10-second knock prompt now specifies 0–1.5s match-in, 1.5–5.5s exactly three visible knocks, 5.5–7.5s listening pause, and 7.5–10s reaction. Match the first frame to the final frame of the Wolf-arrival clip; keep the door closed and preserve the camera axis/cottage geography. Add three knock SFX in editing rather than relying on generated dialogue.
- No new Rabbit/Magpie MP4 or still was received or registered. A separate user-uploaded 116.48-second vertical fantasy clip was reviewed on 2026-12-01; it does not depict either children's film and was deliberately excluded from both manifests. Scene statuses and asset approvals were not advanced. No VideoExpress UI action or generation occurred; no credits were spent.
- Latest verified code/test workflow remains run [#46381277091](https://github.com/adstorybook/videoexpress/actions/runs/46381277091) on commit `ceaafecdf271a6a2fa122bb09c9c5868ccae958a` (31 tests and both manifest validators passed). The later branch-head commit `9a12df5f722afe554e47e4515d6d8a6c23f10855` is a production-log-only commit; its combined status endpoint returned no status entries. Do not claim a fresh CI pass for the current head.
- Current user action: generate the 10-second Wolf-knocking shot with the approved Wolf reference and, if supported, a still from the final frame of `rabbit-scene3-wolf-arrival-001`; upload the MP4 for metadata/frame review. Mother Magpie remains at character/location reference generation.


## 2026-12-02 live handoff
- Library metadata audit found no new Rabbit or Magpie video/reference assets after 2026-12-01. Rabbit remains four partial videos plus the approved Wolf image; Magpie remains zero assets with seven character-reference gaps. A separate upload titled `THE CURSE OF THE LOST SUN(1).mp4` is outside this two-film scope and was not inspected or registered.
- Both prompt packs now define incoming first frame and outgoing final frame, require the approved previous clip's actual final frame as the next clip's exact opening image where supported, preserve pose/camera/axis/location/lighting/props, and require a 0.3–0.5-second match-in hold before intentional HARD CUTs for location changes.
- Rabbit has a structured 10-second Wolf-knock prompt and a following Rabbit-reaction handoff prompt. The knock remains ungenerated. Do not create the reaction clip until the knock is approved and its actual final frame is extracted.
- Mother Magpie has the same handoff rule plus locked Nest A (left) / Nest B (higher-right) geography and exact chick-count/marking continuity. No Magpie media exists yet.
- Both QA reports record the handoff prompt spec as a documentation-only pass. Actual clip-to-clip continuity remains not_checked; final approval remains false.
- Added `tests/test_adjacent_clip_handoffs.py` to guard the prompt requirements. Current-head Actions result must be checked after this push; do not assume the tests passed until GitHub reports it.
- No VideoExpress generation, export, publication, paid upgrade, merge or deployment occurred. No credits were spent.


### Regression guard note — 2026-12-02
The new handoff unit test checks exact marker text as well as the match-in/HARD CUT rule and the Rabbit three-knock timing. A source-readback pass caught and corrected missing marker wording in both prompt packs before treating the assertions as satisfied. Python tests have not been independently executed in this run; await the GitHub Actions result.


### Rabbit marker follow-up — 2026-12-02
A source readback caught a missed literal-marker replacement in the Rabbit prompt list; the exact INCOMING FIRST FRAME / OUTGOING FINAL FRAME labels and “exact opening frame” wording are now present. The handoff regression assertions were checked against both prompt files by source inspection. Python tests and current-head CI remain unconfirmed.
