# VideoExpress 3.5 — Cheatsheet and Prompting Playbook

**Status:** Working guidance derived from the linked tutorial transcript/visual analysis and inspection of the linked community skill repository.  
**Tutorial:** https://youtu.be/-859w5Tr024  
**Tutorial GitHub project:** https://github.com/ratava/videoexpress-scripting-skill  
**Last reviewed:** 2026-12-02

> This is an operational guide for our production workflow, not official VideoExpress documentation. UI labels and capabilities can change. Verify current UI behaviour before relying on version-specific details.

## 1. Operating workflow

1. Open VideoExpress and choose **Create with AI → Create Video From Prompt**.
2. Choose **Landscape 16:9** for standard YouTube films or **Vertical 9:16** for Shorts.
3. Prepare the start image and character reference images before writing the motion prompt.
4. Enter the structured image prompt or video/audio prompt.
5. Configure Consistent Character, Advanced Mode, sound, manual length and lip-sync options as needed.
6. Generate a small test or first take; inspect it before scaling to a batch.
7. Save approved takes and their final frames, assemble clips in story order, and save the project.
8. Export a preview, inspect the entire video, correct defects, then obtain approval before publishing.

## 2. Image prompt recipe

Use a searchable label and stable, concrete descriptions:

~~~text
[IMAGE: CHARACTER_OR_SHOT_ID]

[SUBJECT]
Exact subject identity, count, appearance, clothing, proportions and expression.

[FRAMING AND POSITION]
Shot size, camera angle, subject placement, facing direction and amount of frame occupied.

[BACKGROUND]
Specific visible environment, objects and spatial relationships.

[LIGHT AND STYLE]
Light source and direction, time of day, palette, medium and consistent style anchor.

[NEGATIVES]
No unwanted characters, extra limbs, changed clothing, distorted faces, logos or text.
~~~

Tutorial advice: describe the subject the same way each time; make framing, position, background, light and style explicit; put exclusions at the end. The tutorial recommends a strong character reference image with one person, a large sharp face, frontal view and plain neutral background.

## 3. Character references and identity lock

- Prepare a clean, approved reference for each recurring character.
- Prefer one clearly visible character per reference image; avoid collages where the UI expects a single subject.
- Enable **Use Consistent Character** and assign the primary subject to **Reference Photo 1** and a second recurring subject to **Reference Photo 2**, where appropriate.
- Disable the character option for shots that genuinely contain no characters if the model otherwise inserts them.
- Repeat the canonical identity description word-for-word in each relevant clip.
- Keep clothing, colours, markings, body proportions, accessories and voice descriptions in the project Character Bible.
- A reference image helps identity; it does not replace a precise scene prompt or continuity instructions.

For our projects, GitHub character IDs and approved image asset IDs are the canonical references. Do not invent a reference ID or claim an image is saved unless it is registered.

## 4. Video/audio prompt template

Use the tutorial's tagged structure. Adapt time ranges and tags to the actual clip:

~~~text
[CLIP 01 — UNIQUE_SEARCHABLE_NAME]

[REFERENCE USE]
The supplied start image is the exact opening frame. State what each character reference is used for.

[IDENTITY / CONTINUITY]
Repeat the approved character description word-for-word. List what must remain unchanged: cast, faces, clothing, markings, props and positions.

[SCENE]
Describe the location, visible background, time of day, spatial layout and relevant details just outside the frame.

[ACTION 0–5s]
Describe one clear action chronologically from beginning to end. State what moves and what remains still.

[CAMERA]
Specify framing and one camera move with its destination, or say "locked-off camera". State the final composition.

[LIGHT AND IMAGE]
Repeat the approved lighting, palette and visual-style anchor.

[PRODUCTION SOUND 0–5s]
Specify short, distinct sounds tied to visible actions and aligned to the action time range.

[NEGATIVES]
No unwanted characters, duplicated subjects, identity or costume changes, warped anatomy, unintended text, unwanted camera reversal or other known failure modes.
~~~

### Prompt-writing rules

- Be concrete: the model renders nouns and visible details, not vague intentions.
- Each generation receives only its supplied opening image and current prompt; do not assume it remembers earlier clips or unseen scene details.
- Describe desired content positively in the body of the prompt. Put exclusions in the final **[NEGATIVES]** section.
- Give each clip a unique identifier that can also be used in the media library and GitHub asset register.
- One clear action beat per short clip is easier to control than several unrelated actions.
- Time-label action and sound consistently.
- Specify where a camera move ends. If there is no movement, explicitly request a locked-off camera.
- Avoid asking for "silence"; the tutorial warns this can produce rumble or hiss. Specify the intended sound bed or concise action sounds instead.
- Keep the style anchor identical across clips; do not stack conflicting styles.

## 5. Multi-shot prompts and cuts

A multi-shot prompt is several timed scenarios in one generation. Each scenario needs its own time range, action, camera, light/image and sound instructions.

Example:

~~~text
[ACTION 0–5s]
The rabbit looks toward the cottage door and takes one cautious step.

[CAMERA]
Medium shot, locked-off.

[PRODUCTION SOUND 0–5s]
Soft footsteps on wooden floor.

[ACTION 5–10s]
HARD CUT. Exterior close shot: the wolf raises one paw and knocks.

[CAMERA]
Hard cut to a close shot of the closed cottage door; camera remains locked.

[PRODUCTION SOUND 5–10s]
Three distinct wooden knocks.
~~~

Use **HARD CUT** in the next camera section when a deliberate cut between scenarios is wanted. Do not use a multi-shot prompt as a substitute for a separate clip when a precise handoff, independent review, or a different reference image is required.

## 6. Settings from the tutorial

| Setting | Tutorial guidance |
|---|---|
| Aspect ratio | Landscape 16:9 or Vertical 9:16 |
| Automatic image prompt enhancement | Useful for a rough one-line idea; turn off for finalized structured prompts |
| Advanced Mode → Enhance my video prompt | Keep off when using a carefully structured prompt |
| Video Only | Removes generated sound entirely |
| Manual Video Length | Tutorial shows a 3–10 second range |
| Use Consistent Character | Use reference photo slots for recurring characters; disable for appropriate empty shots |
| Lip Sync HD | Up to two actors; each script line under 100 characters; duration is calculated automatically |
| Inline dialogue | Put actual spoken words in quotation marks inside an action segment; manually set duration to fit the line |

These are tutorial-reported controls. Check the live interface because options and limits may change by account or product version.

## 7. Dialogue and lip sync

**Lip Sync HD**
- Use for dialogue-led shots where automatic duration is useful.
- Describe who is speaking and their position/appearance.
- Enter each actor's spoken line in the corresponding script field.
- Tutorial limit: up to two actors, under 100 characters per actor.
- The clip stops when the line ends, according to the tutorial.

**Inline dialogue**
- Put only words actually spoken in quotation marks inside the timed action.
- Describe the speaker, voice and visible mouth movement.
- Manually choose a clip length that accommodates the line and action.
- Prefer this when the scene needs tighter action/camera control or longer dialogue.

Do not put narration in a character's dialogue unless that character is actually speaking. Keep voice identity and pronunciation guidance in the project audio/character notes.

## 8. Clip chaining and visual handoff — mandatory production rule

A chained clip starts from a still frame, not from the previous clip's motion history. Therefore:

1. Generate and review clip N.
2. Select the approved take, not merely the newest take.
3. Save/extract its actual final frame.
4. Inspect that frame and register it with a unique name.
5. Use that exact still as clip N+1's start image when supported.
6. In **[REFERENCE USE]**, state that it is the exact opening frame.
7. In **[IDENTITY / CONTINUITY]**, restate all relevant locked character, costume, prop and location details.
8. Continue the action from the visible pose and geometry. Do not restart or reverse motion accidentally.
9. Explicitly design the new final frame for the following clip.

**Match across every adjacent pair:** character identity, screen position, left/right direction, facing, scale, camera angle, lens/framing, lighting, background geography, prop position, body pose and motion direction. If any element intentionally changes, describe the change as an action.

The final frame of clip N should be a deliberate visual handoff to the first frame of clip N+1. Never rely on a generic "smooth transition" instruction alone.

## 9. Generation, review and timeline discipline

- Start with one test take to validate the prompt and references.
- Change one variable at a time when diagnosing a failure.
- Review every take for character identity, action, camera, location, sound and ending frame.
- Record the chosen take and its library position/identifier; don't rely on tile order alone.
- Save last frames with unique project/version/clip names.
- Add accepted clips to the timeline in story order.
- Check timeline clip count and order; use the editor's alignment feature if gaps appear.
- Save the project frequently, especially after adding accepted clips.
- Keep unapproved takes and partial scene coverage marked as such in GitHub.

## 10. Common failure → correction

| Failure | Prompt/workflow correction |
|---|---|
| Character face or outfit drifts | Reuse approved reference and exact canonical description; reduce competing details |
| Extra or missing character | State exact cast and count; specify who is in/out of frame |
| Character appears in empty shot | Disable Consistent Character for that shot if appropriate |
| Background/location changes | Reuse matching start frame and repeat fixed location geography |
| Camera wanders | Request locked-off camera or one move with explicit endpoint |
| Camera direction reverses | State screen direction, facing and start/end positions |
| Action is vague, frozen or out of order | Use one observable action with timed beginning, progression and finish |
| Prop changes shape or location | Describe its exact form, hand/side, grip and position |
| Style drifts | Repeat one exact style anchor and lighting palette |
| Hiss/rumble in audio | Avoid "silence"; request only intended short, distinct sounds |
| Dialogue is clipped | Shorten line or increase manual duration; use Lip Sync HD when suitable |
| Unwanted text appears | Add it to final negatives and avoid text-like objects in scene description |

When a problem persists, make a controlled test: preserve the approved start frame and all stable prompt text, change only the suspected cause, compare the result, then record the correction and evidence.

## 11. Production prompt pack and GitHub record

For each project, keep:
- Approved script and storyboard.
- Character Bible and location Bible.
- Reference images with asset IDs and approval status.
- Clip-by-clip start-image prompts and video/audio prompts.
- Clip IDs, generation settings, durations, output metadata and selected take.
- Previous-clip final-frame and next-clip opening-frame handoff notes.
- Corrections with scope (project or channel), status (proposed/approved/rejected), evidence and date.
- QA report, export metadata, final approval and publishing readback.

Only promote a correction to a reusable channel-wide rule after the user approves it. Keep project-specific rules scoped to that film.

## 12. Final export and YouTube QA

Before approval:
- Watch the complete export end-to-end.
- Check story accuracy and runtime.
- Check character, costume, prop and location continuity.
- Check every scene handoff and transition.
- Check dialogue, narration, music, sound effects and clipping.
- Check captions, spelling and safe areas.
- Verify actual export dimensions, aspect ratio, frame rate and file integrity; don't infer metadata from a project setting.
- Confirm no unintended text, watermarks, black gaps or frozen frames.
- Record defects with scene and timecode, fix, rerender and re-watch.
- Obtain explicit user approval before publishing or changing visibility/scheduling.

## 13. Our channel/project defaults (confirm against project manifest)

For The Clever Little Rabbits and Mother Magpie, follow the currently approved GitHub project manifests and docs/start-here.md:
- Separate five-minute films.
- Landscape 16:9, Full HD 1920×1080.
- Pixar-inspired 3D storybook look (descriptive style target, not affiliation).
- Stable narration/voice, clear dialogue and balanced sound.
- Full end-to-end review before upload.

The manifest and approved project Bible take precedence if this guide conflicts with a project-specific decision.

## 14. Source and provenance

**Primary tutorial analysed**
- https://youtu.be/-859w5Tr024
- English transcript reviewed and visual walkthrough analysed.
- Tutorial's final GitHub reference: https://github.com/ratava/videoexpress-scripting-skill

**Community skill repository inspected**
- https://github.com/ratava/videoexpress-scripting-skill
- README and VideoExpress Scripting skill/references inspected.
- README identifies the project as an independent community skill, not affiliated with or endorsed by VideoExpress/PaulPonna.com.
- Repository README states CC BY-NC 4.0. This document is an independently written operational summary; do not copy the community repository's source files wholesale. Check its licence before redistributing/adapting its actual files.

**Confidence labels**
- "Tutorial" items above are directly supported by the linked video's transcript and visual analysis.
- Chaining, detailed production tracking, QA and approval gates are our project workflow rules, informed by the inspected community skill and this repository's production requirements.
- Treat UI details as version-sensitive and re-verify them in the live editor.


## 15. Live help-centre verification — 2026-12-22

The official VideoExpress Help Center was checked on 2026-12-22. Treat these as current help-centre statements, and re-check the signed-in editor before generation because controls can vary by plan and account:

- **First Frame / Last Frame:** the Getting Started help article says this is available beyond Basic. For a static-camera shot, it recommends using the same image as both first and last frame and explicitly describing a locked camera.
- **Plan wording conflict:** the official help article says “beyond Basic”, while VideoExpress's own first/last-frame tutorial-style blog article describes that mode as All-Access. Do not infer the user's entitlement from either page. Check whether the control is actually present in the signed-in account; do not purchase an upgrade to unlock it.
- **Image aspect ratio:** the Help Center says uploaded images must be exactly 16:9 or 9:16; a landscape reference should be 1920×1080 for this production. Use Outpainting to extend a frame when needed rather than cropping away important character/location geometry.
- **Export:** the Help Center directs users to Export Video in the Timeline Editor, then My Video to download the MP4. Verify the downloaded file's actual metadata with the repository's ffprobe-based intake workflow; do not trust project settings alone.
- **Animal reference detection:** if VideoExpress reports “No face found in the image” for an animal character, its troubleshooting page says to change Image Type from Human to 3D or Other, and use a clear, front-facing reference with both eyes visible. Disable Use Consistent Character only when the shot does not need that character anchor.
- **Longer scenes:** the Help Center describes Video Length Booster for prompt-to-video, but says it cannot be combined with Motion Brush. Prefer our short, single-action clip plan for continuity-sensitive story beats; do not rely on the booster to replace shot coverage.

Official sources checked:
- Getting started / image ratio, export, first/last frame, and length booster: https://videoexpress.ai/knowledge-base/getting-started/
- Troubleshooting / animal image type and reference framing: https://videoexpress.ai/knowledge-base/troubleshooting/
- VideoExpress tutorials / current v3.5 tutorial library: https://videoexpress.ai/tutorials/index.html
- First/last frame article (plan wording differs from the Help Center): https://cdn-land.videoexpress.ai/blog/image-to-video-ai-first-last-frame/

**Production application:** For the next Rabbit knock shot, use the actual final frame of the approved Wolf-arrival clip as the incoming frame only if the control is present in the user's account. If not, use the best supported reference workflow without spending credits, and keep the exact-frame handoff as a pending QA requirement rather than claiming continuity. Before generating animal reference sheets for Mother Magpie, choose Image Type 3D or Other if the editor's face detector rejects the birds.


## 16. Live character-consistency and clip-limit verification — 2026-12-23

The official VideoExpress character-consistency guide was checked again on 2026-12-23. It recommends locking a reference image, reusing identical character-description wording, keeping clips short, and rendering scenes with consistent model/settings. It also says previews are unlimited and only fully rendered clips count against the stated monthly allowance; use previews to check identity/framing before any paid render. The guide lists Basic clips up to 5 seconds and All-Access clips up to 10 seconds, and lists multi-character consistency as All-Access. These are vendor-published plan statements, not evidence of the user's entitlement. Verify the signed-in controls and current account allowance; do not upgrade or render without approval.

For our next Rabbit pickup, keep the shot to one action beat. If the signed-in account exposes only a 5-second clip length, split the knock into two separately reviewable beats (knock 1–2, then knock 3 plus reaction) and preserve the actual outgoing-to-incoming frame handoff. Do not describe a 10-second generation as available unless the editor confirms it. For Mother Magpie's birds, use a single clear character reference per identity where possible; don't depend on multi-character consistency being available. Preserve the fixed Character Bible wording and reuse approved reference assets once registered.

Official source checked 2026-12-23: https://videoexpress.ai/blog/consistent-character-ai-video/ (updated 2026-12-07). This article is published by VideoExpress itself; treat plan and allowance claims as vendor statements and re-check the account UI.


## 17. Live help-centre recheck — 2026-12-24

The official VideoExpress Help Center was rechecked on 2026-12-24:

- A prompt creates one short clip, not an entire multi-scene film. Build the story as separately generated clips and assemble them in Timeline Editor.
- Uploaded reference images must be exactly 16:9 or 9:16. For this film workflow, use 1920×1080 landscape references; use Outpainting to extend rather than crop away character or location geometry.
- The documented export route remains Timeline Editor → Export Video → My Video → download MP4. Verify actual downloaded metadata before registering an asset.
- The Help Center says First Frame / Last Frame is available beyond Basic. This is not proof of the user's account entitlement; inspect the signed-in UI and do not upgrade to unlock it.
- The current official character-consistency article (updated 2026-12-07) says previews are unlimited and only fully rendered clips count toward the stated allowance. Treat this as a vendor statement; do not initiate a full render without the user's approval.
- That article lists 5-second clips on Basic and 10-second clips on All-Access, with multi-character consistency listed as All-Access. Check actual controls; never assume the user's plan.

**Rabbit Scene 3 fallback if the editor only offers 5 seconds:** use two independently reviewable 5-second clips, not a compressed 10-second action. Clip A: match the actual Wolf-arrival final frame; show exactly two distinct door contacts; end on a stable pose with the paw poised for the third knock. Clip B: open on Clip A's actual final frame; show exactly one third contact, then listening and a restrained mischievous reaction. Preserve the same Wolf reference, cottage, camera axis, screen direction, lighting and door panel. Add exactly three knock sound effects in editing, synchronized to the three visible contacts. Reject duplicate/missing contacts or an unverified handoff. This is a contingency prompt plan, not evidence that either clip has been generated.

Official sources checked 2026-12-24:
- https://videoexpress.ai/knowledge-base/getting-started/
- https://videoexpress.ai/blog/consistent-character-ai-video/ (updated 2026-12-07)
- https://videoexpress.ai/knowledge-base/troubleshooting/


## 18. Live Help Center recheck — 2026-12-25

The official VideoExpress Getting Started Help Center was rechecked on 2026-12-25:

- **One prompt = one short clip:** a multi-scene prompt does not create a complete film. Generate each planned shot separately, then combine the clips in Timeline Editor. This reinforces the project's shot-by-shot workflow; do not compress an entire storyboard scene into one prompt.
- **Supported media uploads:** the Help Center lists JPG, JPEG, PNG, MP3 and MP4 for the media library. Keep generated reference stills and exported clips in the correct media type; do not assume other formats are accepted.
- **Video Length Booster:** the Help Center describes it as a way to lengthen prompt-to-video output, but says it cannot be combined with Motion Brush. For continuity-sensitive Rabbit and Magpie shots, prefer explicit short coverage clips and exact handoffs rather than relying on a length booster.
- **Export and download:** assemble the project in Timeline Editor, choose Export Video, then open My Video and download the MP4. The downloaded file—not the project setting—is the evidence for final dimensions, frame rate, duration and audio streams.
- **First Frame / Last Frame and Outpainting:** the Help Center continues to say First Frame / Last Frame is available beyond Basic and that Outpainting extends images to 16:9 or 9:16 without cropping; it does not outpaint videos. Plan-level descriptions differ across official pages, so inspect the signed-in account controls and do not infer entitlement or purchase an upgrade.

Official source checked 2026-12-25:
- https://videoexpress.ai/knowledge-base/getting-started/
- https://videoexpress.ai/tutorials/

**Production application:** continue generating one action beat per clip. Use the 5-second two-clip knock fallback if that is the only length exposed in the signed-in UI. Keep the 10-second prompt as an option only if the account UI confirms it. After export, download the MP4 and verify it with ffprobe before asset registration. No generation, render, upgrade or app-side change is authorized by this documentation update.


## 19. Preview-first, no-credit production gate (reviewed 2026-12-26)

The current official VideoExpress Help Center and character-consistency guide describe previews as unlimited and state that only fully rendered clips count toward the daily render allowance. This is vendor-published guidance; verify the signed-in UI labels and current account behavior before relying on it.

**For this project, apply the following safety gate:**

1. Use preview mode only to check framing, character identity, action timing, exact subject count, location geography, and incoming/outgoing frame composition.
2. Do not click a control that starts a full render, final generation, or paid/credit-consuming operation without the user's explicit approval.
3. A preview is not a production asset and must not be registered as an approved video clip or used to advance a scene status.
4. Before a full render is ever authorized, freeze the prompt, reference assignments, aspect ratio, clip length, and acceptance checklist; ask for approval of that specific render.
5. After an approved render, export/download the MP4, inspect its actual metadata and frames, and register it as partial or complete coverage only after human QA.
6. Keep all preview candidates clearly labelled as previews; do not infer that "unlimited previews" means unlimited final renders.

**Account-plan note:** The official sources currently describe Basic as up to 5 seconds per rendered clip and All-Access as up to 10 seconds; they also describe multi-character consistency and First Frame / Last Frame as All-Access features. Treat these as vendor-published plan descriptions, not proof of the user's entitlement. Never recommend or initiate an upgrade as an automatic workaround.

Sources checked 2026-12-26:
- https://videoexpress.ai/knowledge-base/getting-started/
- https://cdn-land.videoexpress.ai/blog/consistent-character-ai-video/
- https://cdn-land.videoexpress.ai/knowledge-base/



## 20. Live official VideoExpress recheck — 2026-12-27

Official VideoExpress pages were searched and checked again on 2026-12-27:

- The current FAQ says users can preview before rendering and that previews do not count toward the daily rendered-video allowance; only fully rendered AI videos count. This is vendor guidance, not independent verification of the signed-in account's behavior. Before using preview mode, confirm the UI labels it as a preview and does not show a render/credit charge. Never start a full render without explicit user approval.
- The current character-consistency guide (updated 2026-12-24) recommends one locked reference per recurring character, identical character-description wording, a fixed scene list, consistent model/settings and short clips with one action or line each. It advises previewing identity/framing before rendering and re-rendering only a failed clip after approval.
- The guide currently lists Basic as up to 5 seconds and All-Access as up to 10 seconds, and lists multi-character consistency as All-Access. These are vendor plan descriptions, not evidence of the user's current entitlement.
- The Help Center says First Frame / Last Frame is available beyond Basic, while other vendor plan material groups this feature with All-Access. This discrepancy remains unresolved; inspect the signed-in controls and do not upgrade.
- The Help Center confirms image-to-video can start from a library image and that first/last-frame mode can connect supplied start and end images. Outpainting applies to images, not videos.

**Production application:** keep the Rabbit knocking pickup split into two 5-second beats if that is the clip length exposed: first two distinct contacts; then one final contact plus listening/reaction. Use the Wolf-arrival clip's actual last frame as the next shot's incoming frame only if supported. For Magpie, approve each individual bird reference and the two-nest geography before any scene clip. A preview is not an asset, is not QA-approved footage, and must not advance manifest status. Do not spend credits, initiate a paid render, or upgrade as part of this workflow.

Official vendor sources checked 2026-12-27:
- https://videoexpress.ai/blog/faq/
- https://cdn-land.videoexpress.ai/blog/consistent-character-ai-video/ (updated 2026-12-24)
- https://videoexpress.ai/knowledge-base/getting-started/
- https://videoexpress.ai/knowledge-base/


## 21. Live official-source recheck — 2026-12-28

The official VideoExpress character-consistency guide and Help Center were searched again on 2026-12-28:

- The character guide, updated 2026-12-24, recommends locking one reference image per recurring character, copying the exact same character description into each prompt, freezing the scene list, using the same model/settings/aspect ratio, and keeping each clip to one action or one spoken line.
- The guide states previews are unlimited and only fully rendered clips count toward the daily allowance. Treat this as vendor-published guidance, not a guarantee about the user's current account or a reason to click an ambiguous generation control. Confirm that the UI explicitly says preview before proceeding.
- The current Help Center lists Basic clips up to 5 seconds and All-Access clips up to 10 seconds, plus daily fair-use render limits. Do not infer the user's plan from these public descriptions. No upgrade or paid render is authorized.
- The official troubleshooting page says animal/non-human references should use Image Type 3D or Other rather than Human when face detection fails; use a clear front-facing reference with both eyes visible where possible.
- The official guide cautions that consistency is not absolute: crowded scenes, extreme angles, occlusion and fast action increase drift. Keep the Wolf's face and outfit visible during the knock sequence and keep the four Magpie chicks visually separated in reference/establishing shots.

**Production application:**
1. Rabbit Scene 3 remains the next shot. Use the approved Wolf image, keep the canonical character block unchanged, and split into two five-second beats if the signed-in UI exposes only five seconds: two knocks; then one knock plus listening/reaction. The actual prior clip's final frame is the required incoming reference only if the feature is visible and usable.
2. Do not add generated-preview assets to either manifest. A preview is not approved footage and cannot advance a scene status.
3. For Mother Magpie, prepare clear individual reference images and the two-nest environment reference before attempting multi-character scenes. Avoid generating all birds in a crowded group reference; confirm each identity separately.
4. Before any final render, freeze prompt/reference/settings and obtain explicit user approval. After an approved render, inspect the downloaded MP4's actual metadata and frame continuity before registration.

Official sources checked 2026-12-28:
- https://videoexpress.ai/blog/consistent-character-ai-video/ (updated 2026-12-24)
- https://videoexpress.ai/knowledge-base/billing-and-refunds/
- https://videoexpress.ai/knowledge-base/troubleshooting/
- https://videoexpress.ai/knowledge-base/


## 22. Live official-source recheck — 2026-12-29

The official VideoExpress character-consistency and getting-started pages were searched again on 2026-12-29. The character-consistency article is dated 2026-12-24.

- Keep one clean, front-facing approved reference for each recurring character and paste its canonical description verbatim into every applicable prompt. Do not paraphrase wardrobe, markings, colours, proportions or signature accessories between clips.
- Keep each clip to one visible action or one short spoken line where practical. For dialogue, prefer one speaker per clip, keep the line short, and stage the speaker so the mouth is visible. This reduces lip-sync and identity ambiguity.
- Use the same model, visual style, aspect ratio and generation settings throughout a film. Change only one prompt variable when diagnosing drift.
- The vendor guide says previews are unlimited and only fully rendered clips count toward its stated daily allowance. It lists 200 rendered clips/day for Basic and 400/day for All-Access, with up to 5 seconds per Basic clip and 10 seconds per All-Access clip. These are vendor claims, not confirmation of this user's plan or allowance. A preview is not an approved production asset.
- The official troubleshooting page recommends Image Type 3D or Other for animal references when Human face detection fails; use a clear front-facing reference with both eyes visible.
- The Help Center and product pages continue to describe First Frame / Last Frame as plan-dependent, with inconsistent plan wording across pages. Only use the feature if it is visibly available in the signed-in account; do not upgrade to obtain it.

**Project-specific application**
- Rabbits: keep the Wolf canonical block identical in both knock clips. Use one beat per clip: exactly two knocks, then exactly one knock plus listening/reaction. Do not include spoken dialogue in these action clips; record/add the three synchronized knock effects in the edit. The incoming frame for Clip B must be the actual reviewed final frame of Clip A. The prior Wolf-arrival final frame is the incoming reference for Clip A only if the UI supports it.
- Mother Magpie: create and approve one reference per bird before any multi-character shot. For dialogue, isolate the speaking bird in a readable medium/close shot with beak visible; avoid putting all four chicks in a crowded speaking shot. Preserve the fixed two-nest geography and chick count.
- Preview only when the UI explicitly labels the operation as a preview. Do not click a render/final-generate control, spend credits, or initiate a paid upgrade without explicit user approval. After an approved render, download the MP4 and verify metadata and adjacent-frame handoff before asset registration.

Official sources checked 2026-12-29:
- https://cdn-land.videoexpress.ai/blog/consistent-character-ai-video/ (updated 2026-12-24)
- https://cdn-land.videoexpress.ai/blog/how-to-use-videoexpress-ai/
- https://cdn-land.videoexpress.ai/knowledge-base/troubleshooting/
- https://cdn-land.videoexpress.ai/knowledge-base/getting-started/


## 23. Official creation sequence and prompt separation — 2026-12-31

The official VideoExpress Getting Started page was rechecked on 2026-12-31. It describes a two-stage creation flow:

1. In **Create Video from Prompt**, enter the still-image composition in **Image Prompt** and choose **Create Image**.
2. Select the resulting image.
3. Enter movement, timing and any dialogue in **Video and Audio Prompt**.
4. Choose **Create Video** to create the short clip.
5. Repeat for each planned shot, then assemble the clips in Timeline Editor. A multi-scene text description does not create a complete multi-scene film in one operation.

**Prompt-pack rule for both films:** keep the still-image prompt and motion/audio prompt separate. The image prompt defines the exact opening composition (character identity, count, wardrobe/markings, location geography, camera angle, lighting and prop placement). The video/audio prompt defines only the action beat, duration, camera movement, visible sound cues/dialogue, and the required outgoing final frame. Do not ask the image prompt to describe a whole sequence of motion. This separation makes the starting frame reviewable before any video operation.

**Safety gate:** creating an image or video may be a generation action. Do not click Create Image, Create Video, Render, or any control with an ambiguous charge/credit implication during this automation. The user must perform any generation after reviewing the prompts; no render or paid operation is authorized here. A generated still is not an approved character reference until reviewed and registered; a preview is not an approved video asset.

**Rabbit Scene 3 application:**
- Still-image prompt A: approved Wolf at the closed cottage door, matched to the actual Wolf-arrival final-frame composition; no knock action in the still.
- Motion prompt A: exactly two distinct paw-to-door contacts, then hold with paw poised for the third; preserve Wolf identity, door geography, screen direction, lighting and camera axis.
- Still-image prompt B: same Wolf and door, paw poised at the exact Clip A outgoing composition.
- Motion prompt B: exactly one final contact, then Wolf listens and gives a restrained mischievous reaction. Clip B must start from Clip A's actual reviewed final frame if the feature is available.
- If still-image creation itself is not clearly a no-cost preview, stop and ask the user to create or provide the still; do not assume preview pricing applies to image generation.

**Mother Magpie application:** create and approve each individual bird still and the separate two-nest environment still before video shots. Keep the four chick identities visually separable; do not rely on a crowded group image as the only reference. Preserve Nest A left and Nest B higher/right.

Official sources checked 2026-12-31:
- https://cdn-land.videoexpress.ai/knowledge-base/getting-started/
- https://cdn-land.videoexpress.ai/blog/consistent-character-ai-video/ (updated 2026-12-24)
- https://cdn-land.videoexpress.ai/knowledge-base/troubleshooting/


## 24. Official plan and preview allowance clarification — 2027-01-01

Fresh public checks of the official VideoExpress Help Center and FAQ were completed on 2027-01-01. The current vendor pages state:

- Basic: AI clips up to 5 seconds; stated daily fair-use allowances of 200 completed video renders and 600 AI images.
- All-Access: AI clips up to 10 seconds; stated daily fair-use allowances of 400 completed video renders and 900 AI images.
- Video previews do not count toward the daily completed-video-render allowance; only completed AI video renders count.
- The FAQ describes the preview-before-render workflow and confirms clips are assembled in the Timeline Editor. The Help Center's getting-started guide separates still-image creation (Image Prompt → Create Image) from motion/video creation (Video and Audio Prompt → Create Video).

**Do not interpret “unlimited video previews” as “free image generation.”** The public allowance explicitly tracks AI images separately, and the vendor pages do not establish that clicking Create Image is a no-cost preview. Treat Create Image as a potentially allowance-consuming generation action unless the signed-in UI explicitly says otherwise and the user has authorised it. This automation must not click Create Image, Create Video, Render, or upgrade.

**Project application**
- Rabbits: keep the current two-beat Wolf knock plan (two knocks, then one knock plus listening/reaction) as prompt-only. The five-second Basic clip limit makes the split suitable if that is the user's visible plan; use ten seconds only if the account already exposes it. Do not infer entitlement or buy an upgrade. Preserve the Wolf's exact canonical description and use actual reviewed final frames for handoffs.
- Mother Magpie: create/approve individual bird references and the separate two-nest environment reference before scene generation. Each still-generation action must be treated as potentially allowance-consuming; no images have been generated in this audit.
- Never register a preview or unreviewed output as an approved asset. Only register exported media after checking its actual metadata and visual continuity.

Official sources checked 2027-01-01:
- https://videoexpress.ai/knowledge-base/billing-and-refunds/
- https://videoexpress.ai/blog/faq/
- https://videoexpress.ai/knowledge-base/getting-started/
- https://videoexpress.ai/blog/consistent-character-ai-video/ (updated 2026-12-24)
