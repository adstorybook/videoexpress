# The Clever Little Rabbits — Visual Generation Prompt Pack

**Production target:** 5:00 / 300 seconds; 16:9; 1920×1080 final; narration-led edit. Generate short visual clips for each beat and assemble them to the scene timings in storyboard.json. Use separate narration/audio in the edit rather than relying on generated dialogue.

## Master style and continuity prompt
Family-friendly cinematic 3D storybook animation, soft fluffy fur, expressive eyes, rounded appealing shapes, rich but natural colors, warm cinematic global illumination, gentle depth of field, polished animated-film quality, 16:9 composition. Preserve character designs across shots. No on-screen text, no captions, no logos, no watermark. Suspense is playful and non-threatening; no graphic injury.

## Character lock
- Mother Rabbit: adult white rabbit, gentle face, blue puff-sleeve dress with cream apron, calm warm eyes, upright ears.
- Rabbit 1: smallest white rabbit, red-orange vest, lively and brave.
- Rabbit 2: white rabbit, yellow scarf/outfit, thoughtful.
- Rabbit 3: white rabbit, green overalls, energetic.
- Wolf: large blue-violet furry wolf, brown floppy hat, green outfit, expressive but comically sly; keep his silhouette, hat, clothing, and fur color identical.
- Cottage: cozy small timber cottage, rounded wooden door, meadow flowers; consistent interior and exterior geography.

## Reference-source truth (audited 2026-11-30)
- The approved Rabbit-family opening asset `rabbit-opening-clip-001` is a **video clip** (6.041667 seconds, 1920×1080, 16:9), not a registered still image. No individual Rabbit character image references are registered in the manifest.
- For Rabbit interior shots, use that opening clip as a reference only if VideoExpress accepts video references. If the editor accepts images only, capture/export a still frame from the clip and load that still. Until such a still is registered, do not describe a separate approved “three-rabbit reference” image as already available.
- The only registered approved character image reference is `wolf-character-reference-001`. Keep this distinction explicit in prompts and QA records.

## Scene prompts (visual clips; narration is in script.md)
1. **Cozy rabbit home (30s):** Establishing wide of flower meadow and cottage, push in through window to mother and three white rabbit siblings sharing carrots, playing gently; show each outfit clearly, sunlight and birds.
2. **Mother goes out (30s):** Build as five short shots using the approved opening video clip as a character reference only if VideoExpress supports video references; if the editor accepts images only, capture/export and register a still from that clip first: (A) 6s medium shot, Mother Rabbit crouches at the children's eye level and gently reminds them to stay inside and never open the door to a stranger; (B) 6s close shot, all three children listen seriously, their outfit colors and faces unchanged; (C) 6s warm group hug, mother embraces each child; (D) 6s medium-wide from cottage doorway, mother steps outside and walks down the flower path, door closes; (E) 6s inside looking toward the window, three children wave as mother walks away, then turn back indoors. Keep cottage layout, morning light, character sizes and outfits consistent. No new characters, no text, no cut to unrelated locations. Generate each short clip separately. The approved family opening is a video clip, not a registered still image: use it only if VideoExpress supports video references; otherwise capture/export and register a still before using an image-only reference slot. Enable Consistent Character where available.
3. **Wolf arrives (30s):** Wide meadow shot; blue-violet wolf in brown floppy hat and green outfit walks in, stomach rumble, notices cottage, mischievous smile; approaches the cottage, notices the closed door, and pauses with one paw raised; reserve the actual three-knock action for the dedicated 10-second Scene 3 pickup below.
4. **Imitation (35s):** Inside cottage: rabbits exchange cautious looks as muffled knock/voice comes from outside; close-up on ears listening, they whisper and hold the door closed; exterior wolf attempts an exaggerated sweet expression.
5. **Tail test (35s):** Low view of door and narrow gap; rabbits call for proof; wolf confidently pushes his fluffy tail toward gap; suspenseful but humorous, tail visible only through gap.
6. **Door trap (35s):** Rabbits count together, brace, push wooden door closed; quick cartoon impact, wolf startled outside, tail caught; no injury detail; use clear cause-and-effect and comic reaction.
7. **Mother returns (30s):** Mother arrives, sees wolf at door and children safe inside; she takes a small wooden stick and gives a non-graphic cartoon bonk to wolf's head; exaggerated stars/soft comedic reaction, no violence detail.
8. **Wolf escapes (30s):** Wolf pulls away, small cartoon tail-tip left at door, he runs across meadow howling; keep tail gag mild and non-graphic; mother opens door cautiously, gathers children in a hug.
9. **Safe together (30s):** Warm medium and close-ups: mother praises children for staying together and not opening door; three rabbits hug her; she checks each child, closes door securely; golden afternoon light.
10. **Happy ending (15s):** Family cuddled together by cottage window; gentle camera pull-back to flowers and birds; peaceful final composition for moral narration.

## Continuity / editing
Use consistent cottage door direction, interior layout, outfit colors, and wolf tail. Scene 6 must show rabbits inside and wolf outside. Scene 7 mother is outside. Avoid frightening teeth close-ups. Clip lengths may be 5–10 seconds; use multiple coverage shots per scene and assemble to target timing.

## Shot-level generation queue (audited 2026-11-29)

### Reviewed generated coverage
- Scene 1: `rabbit-opening-clip-001` — 6.04s family opening reference; approved as reference/partial coverage, not a finished scene.
- Scene 2: `rabbit-scene2-hug-001` — 6.04s mother/children hug, partial coverage.
- Scene 2: `rabbit-scene2-departure-001` — 6.04s mother leaves and children wave, partial coverage.
- Scene 3: `rabbit-scene3-wolf-arrival-001` — 10.04s wolf approaches the woodland cottage, partial coverage. The cottage differs somewhat from the earlier family shots; reuse a cottage frame as an additional reference if the UI supports it.
- Wolf character reference: `wolf-character-reference-001` — approved visual reference in VideoExpress; original reference image is not separately stored in this repository.

All four clips are 1920x1080, 16:9, 24fps. No full scene is complete yet.

### Next clip — Wolf knocks (10 seconds)
Use the approved wolf reference. If a second reference slot is available, use a still captured from the final seconds of `rabbit-scene3-wolf-arrival-001` (or the clip itself only if VideoExpress accepts video references). This anchors the knock to the exact cottage and door immediately preceding it.

Cinematic 3D animated children's story. The same blue-violet furry wolf wearing his brown floppy hat and green clothes stands outside the rabbits' cozy wooden cottage. He raises his paw and knocks on the wooden door three times. He pauses, listens carefully, tilts his head, and gives a mischievous smile. He leans toward the door as if preparing to speak. Colorful flowers, warm daylight, soft shadows, expressive cartoon animation, gentle suspense, family-friendly polished storybook movie quality. Medium shot focused on the wolf and cottage door. Preserve the wolf's exact appearance, clothing, colors, and proportions from the reference image. Maintain the cottage exterior and door continuity. No frightening imagery, no text, no subtitles, no extra characters.


**10-second action timing and continuity lock (2026-12-01)**
- **0.0–1.5s — Match-in:** Begin on the same exterior, door position, screen direction, and Wolf placement as the final frame of `rabbit-scene3-wolf-arrival-001`. The door is fully closed.
- **1.5–5.5s — Three knocks:** The Wolf raises one paw and makes exactly three clearly visible contacts with the same door panel, approximately at 2.0s, 3.3s, and 4.6s. Leave a short readable gap between contacts; do not turn them into a rapid blur or add a fourth tap.
- **5.5–7.5s — Listen:** He lowers his paw, pauses, tilts one ear toward the closed door, and waits for a response.
- **7.5–10.0s — Reaction:** A restrained mischievous smile forms; hold the same geography through the final frame so the next shot can cut inside to the rabbits reacting to the third knock.
- **Camera/axis:** One stable medium exterior angle or a very gentle push-in. Do not cross the 180-degree line, reverse the door side, change the path/flowers, or move the door hinge/handle. Keep the Wolf and door in consistent screen positions.
- **Audio handoff:** Do not depend on generated speech. Add exactly three wooden knock sound effects in the edit, synchronized to the visible contacts; carry the third knock across the cut into the rabbits' interior reaction if useful.
- **Reject the clip if:** fewer or more than three visible knocks; paw misses the door; door opens; Wolf design/clothes/tail drift; cottage/door geography changes; an extra character or text appears; or the clip is not actually 10 seconds / 1920×1080 / 16:9 when inspected.
- **Review status:** This is a generation specification only. The clip remains ungenerated and Scene 3 remains partial until the user supplies the MP4 and it passes frame/metadata review.

### Generation order — do not skip beats
1. Wolf knocks (pending; prompt shared).
2. Rabbits hear the knock (pending; prompt shared).
3. Wolf imitation (pending; prompt shared).
4. Rabbits refuse (pending; prompt shared). Generate and review each in order to preserve cause-and-effect.

## After the knock — Rabbits hear it (10 seconds)
Use a still captured from the approved Rabbit-family opening clip as the Rabbit-group image reference (or the clip itself only if VideoExpress accepts video references); no separate Rabbit still is currently registered. Inside the cozy cottage, the three white rabbit siblings hear three knocks from the closed front door. They stop what they are doing, turn their ears toward the door, exchange surprised and cautious looks, and move close together. The rabbit in red-orange steps slightly forward; yellow looks worried; green raises a paw to signal quiet. Medium interior shot, warm cottage lighting, gentle suspense, family-friendly animation. Preserve the exact three rabbit designs and red-orange, yellow, green outfits. The door stays closed; no wolf visible; no text or subtitles.

## Wolf imitation — exterior (10 seconds)
Use the approved Wolf reference and a still from the final seconds of `rabbit-scene3-wolf-arrival-001` as the immediate location anchor (or the clip itself if video references are supported). Outside the closed cottage door, the blue-violet wolf in the brown floppy hat and green clothes tries to imitate a sweet motherly voice. He straightens up, clears his throat, puts on an exaggerated gentle smile, and calls toward the door as if he is Mother Rabbit. His fake sweetness slips into a sly impatient expression as he waits. Medium shot; same door and path; playful suspense, not scary. Keep exact character continuity. No text, no subtitles, no other characters visible.

## Rabbit refusal — interior (10 seconds)
Use a still captured from the approved Rabbit-family opening clip as the Rabbit-group image reference (or the clip itself only if VideoExpress accepts video references); no separate Rabbit still is currently registered. The three little white rabbits hear the wolf's rough, growly voice through the closed door. They exchange knowing looks, shake their heads, whisper that it does not sound like their mother, and hold the door shut together. One rabbit points toward the door while another gently signals the others to stay back. Medium interior shot, warm lighting, gentle suspense, teamwork, family-friendly. Keep exact outfits (red-orange, yellow, green), no door opening, no wolf visible, no text/subtitles.

**Assembly reminder:** Each 10-second clip is coverage, not a full scene. Add narration/audio separately in the edit and use cutaways/reaction shots to reach the storyboard timing without stretching or looping visibly.


### Review gate
A clip is not a completed scene. Keep every newly generated 5–10 second shot in pending review until the user uploads it and its metadata/frames are inspected. Mark a scene complete only after approved coverage is assembled to its target duration and reviewed in sequence with narration. As of the 2026-11-29 audit, no uploaded clips are registered for the knock, rabbit-reaction, wolf-imitation, or rabbit-refusal queue. The next user action remains generating the 10-second Wolf-knocking shot.


### Wolf-knock shot — execution and review gate (2026-11-27)

**VideoExpress UI setup**
- Create a video clip (not a still image); set manual duration to 10 seconds.
- Image Type: 3D; Consistent Character: ON; use `wolf-character-reference-001`.
- If a second reference slot is available, use a still from the final seconds of `rabbit-scene3-wolf-arrival-001` (or the clip itself if VideoExpress accepts video references). This anchors the knock to the cottage the Wolf has just approached. The arrival cottage differs somewhat from earlier family shots; do not switch to a different cottage mid-Scene 3. Keep the earlier-versus-arrival cottage mismatch flagged for later review.
- Target 1920×1080, 16:9 and 24 fps where the editor exposes those controls. Record the actual exported metadata rather than assuming the requested settings were honored.
- Keep Public Gallery OFF. Do not add generated dialogue as a dependency; narration and sound are handled in editing.

**Accept the uploaded clip only if**
1. The wolf remains blue-violet, with the same brown floppy hat, green outfit, face, muzzle, proportions and tail as the approved reference.
2. The same rabbit cottage exterior and wooden front door are recognizable; door position/orientation and flower-path geography do not jump to a new location.
3. The wolf visibly raises a paw and makes three distinct knocks on the closed door, then pauses/listens and gives a restrained mischievous expression.
4. No rabbits, extra characters, open door, frightening close-up, graphic action, text, subtitles, logo or watermark appear.
5. The clip is technically inspectable: no severe flicker, warped paws/door, abrupt camera teleport, or character redesign; verify duration/resolution/frame rate from the uploaded file.

If the cottage cannot be matched with a second reference, keep the prompt's cottage description conservative and flag the mismatch for review rather than approving location continuity. The shot remains **partial Scene 3 coverage**, even if approved; do not mark Scene 3 complete from this clip alone.


## Scene 2 pickup — explicit safety instruction (8–10 seconds; required before final assembly)

This is a missing visual coverage beat, not a replacement for the existing hug or departure clips. Generate it after the active Scene 3 knock/reaction sequence and before final assembly.

**VideoExpress prompt**

Cinematic family-friendly 3D storybook animation inside the same cozy wooden rabbit cottage. Mother Rabbit, the same adult white rabbit in her blue puff-sleeve dress and cream apron, crouches to the children's eye level beside the closed front door. She gently points to the door and clearly explains that the three little white rabbits must stay safely inside and must never open the door to anyone while she is away. The three siblings in their exact red-orange, yellow and green outfits listen carefully and each nods. Mother gives them a reassuring smile before the shot ends. Medium interior shot, warm morning light, soft fluffy fur, expressive eyes, calm protective mood, polished animated-film quality. Preserve the approved character designs, outfit colors, cottage interior and door geography. The door remains closed; no wolf or extra character appears. No generated text, subtitles, logos or watermark.

**Reference and review**
- Use the approved Rabbit-family opening clip as the source continuity reference; if VideoExpress requires a still image, capture/export a frame from that clip. Keep the mother blue dress/cream apron and sibling outfit colors unchanged. Do not assume a separate Rabbit still is already registered.
- Accept only if the mother visibly communicates the stay-inside / do-not-open-to-strangers rule and all three children visibly listen.
- Keep as partial Scene 2 coverage. Do not mark Scene 2 complete until its coverage is assembled to 30 seconds and reviewed with narration.


### 2026-11-29 next-shot handoff
No new Rabbit MP4 or still reference has been received and registered since the 2026-11-28 inventory. The next user-generated shot remains the 10-second Wolf knocking at the closed cottage door. Use the approved Wolf reference and, if VideoExpress supports a second reference, the established cottage exterior still. Inspect the uploaded MP4's actual duration, resolution, frame rate, character design, three visible knocks, and door/location continuity before approval. Even if accepted, this is partial Scene 3 coverage only.


### 2026-11-30 continuity handoff
The immediate Scene 3 location anchor for the Wolf-knocking shot is the final seconds of the existing Wolf-arrival clip, not an unrelated cottage image. The earlier cottage mismatch remains a QA warning for later correction. For Rabbit reaction shots, the opening family asset is a video reference; capture a still only if the VideoExpress UI requires an image reference. No new clip or Rabbit still was registered in this audit.


## Adjacent-clip handoff contract (mandatory from 2026-12-02)

Apply this to **every** generated Rabbit clip, not only the next Wolf shot. A generic request for a “smooth transition” is not a handoff.

1. Review and approve clip N before chaining it. Extract its **actual final frame**; do not use a guessed frame or an unapproved take.
2. Upload that exact still as the start image for clip N+1 when VideoExpress supports it. If the UI only supports a video reference, use the previous clip only if that reference mode is actually available. Do not silently substitute a different frame or unrelated character image.
3. Every prompt must include the exact labels **INCOMING FIRST FRAME** and **OUTGOING FINAL FRAME**. The INCOMING FIRST FRAME is the exact opening frame taken from the approved previous clip's actual final frame; the OUTGOING FINAL FRAME describes the composition deliberately created for the next clip. Preserve character identity, exact pose, screen position, facing/screen direction, scale, camera angle/framing, lighting, cottage/door geography, prop placement and motion direction.
4. For a deliberate location change, begin clip N+1 on the exact outgoing frame and hold it unchanged for **0.3–0.5 seconds**, then use an explicit **HARD CUT** inside the new clip. The first frame still matches; the cut is an authored story transition, not an accidental jump.
5. If VideoExpress cannot honour the exact start frame, stop and flag the limitation; do not approve a continuity handoff based on prompt wording alone.
6. Capture and register each approved clip's final-frame still before generating the next linked clip. Keep the still pending review until it is actually supplied and checked.

### Next clip — Scene 3 Wolf knocks (10 seconds; copy-ready structured prompt)

[CLIP ID]
RABBIT-S03-WOLF-KNOCK-01

[REFERENCE USE]
Use the approved `wolf-character-reference-001` in the character-reference slot. Use the **actual final frame** extracted from `rabbit-scene3-wolf-arrival-001` as the exact opening/start image if the UI supports it. The opening frame must not be restaged: preserve the Wolf's real position and pose, the cottage/door geometry, camera axis, screen direction, lighting and visible props. Do not use the Rabbit-family opening video as the Wolf's location reference.

[IDENTITY / CONTINUITY]
The same blue-violet furry Wolf, long expressive muzzle, large eyes, pointed ears, fluffy tail, brown floppy hat and green outfit. No changes to face, fur colour, hat, clothing, body scale or tail. Keep the same cottage exterior and the same closed wooden door from the incoming frame.

[SCENE]
Continue at the exact woodland-cottage exterior shown in the incoming frame. The Wolf remains on the same side of the door; flowers, path, door hinges, handle and background stay fixed.

[ACTION 0.0–1.5s]
Hold the exact incoming frame and continue the existing approach motion naturally. Door stays fully closed.

[ACTION 1.5–5.5s]
The Wolf raises one paw and makes exactly three distinct, clearly visible contacts with the same door panel, approximately at 2.0s, 3.3s and 4.6s. Keep a readable pause between each contact; no extra tap.

[ACTION 5.5–7.5s]
He lowers the paw, pauses and tilts one ear toward the closed door, listening.

[ACTION 7.5–10.0s]
A restrained mischievous smile forms. End on a stable, readable exterior composition with the Wolf beside the same closed door; hold the final pose so the next clip can reuse the actual final frame.

[CAMERA]
One locked medium exterior angle, or the same very gentle push-in already established by the arrival clip. Do not cross the 180-degree line, reverse the door side, change lens/framing abruptly or teleport the camera. State and preserve the exact final composition.

[LIGHT AND IMAGE]
Match the incoming frame's time of day, light direction, colour temperature, shadows, depth of field and family-friendly polished 3D storybook look.

[PRODUCTION SOUND 0.0–10.0s]
Do not rely on generated speech. Add exactly three wooden knock effects in the edit, synchronized to the three visible paw contacts. Let the third knock's short resonance carry into the next clip if useful.

[NEGATIVES]
No fourth knock, missed contact, opening door, changed Wolf design, changed cottage, reversed camera axis, extra character, frightening close-up, graphic action, text, subtitles, logo or watermark. Reject if actual duration/resolution/aspect ratio do not match the requested export settings.

**Outgoing-frame target:** use the generated take's real final frame as the next clip's exact incoming frame. Do not create or register a substitute still in advance. The knock remains partial Scene 3 coverage even if approved.

### Following clip — rabbits hear the knock (10 seconds; handoff specification)

[REFERENCE USE]
Use the actual final frame extracted from the approved Wolf-knock clip as the exact opening/start image. Hold that frame unchanged for 0.3–0.5 seconds. Then make an explicit HARD CUT to the cottage interior. Use a Rabbit-group still captured from `rabbit-opening-clip-001` only after it has actually been extracted and registered; that opening asset is a video, not an existing still.

[IDENTITY / CONTINUITY]
Exactly the same three small white Rabbit siblings: red-orange outfit, yellow outfit, green outfit. Preserve each approved face, proportions, ears and outfit; do not swap or duplicate siblings. No Mother Rabbit in this shot.

[SCENE]
After the match-in hold, cut inside the same cottage. The front door remains closed in its established interior position. Keep the room layout, door orientation, warm morning light and camera axis consistent with the approved interior reference.

[ACTION 0.0–0.5s]
Exact unchanged final frame of the Wolf-knock clip; carry the third knock's resonance.

[ACTION 0.5–2.0s]
HARD CUT to a medium interior view of all three rabbits. They stop what they are doing and turn their ears toward the closed door.

[ACTION 2.0–8.0s]
They exchange cautious looks and move close together. Their expressions show surprise changing to careful attention; no one approaches or opens the door.

[ACTION 8.0–10.0s]
End on a steady group composition with all three rabbits looking toward the closed door, ears alert. Hold the final pose and capture its actual final frame for the next clip.

[CAMERA]
Use one locked medium interior composition after the cut. Preserve the established door side and screen direction; no camera-axis reversal or unmotivated reframing.

[LIGHT AND IMAGE]
Warm, soft cottage morning light; same polished 3D storybook style and fur detail as the approved Rabbit clips.

[PRODUCTION SOUND 0.0–10.0s]
Carry the third knock briefly over the match-in, then let the room tone settle. Add/align knock effects in editing; no generated dialogue is required.

[NEGATIVES]
No fourth rabbit, no Mother Rabbit, no Wolf inside, no open door, no changed outfits/faces, no duplicate limbs, no text, subtitles, logo or watermark.

**Review rule:** do not generate the linked Rabbit-reaction shot until the Wolf-knock clip has been supplied, inspected, approved and its actual final frame extracted. Scene 3 remains partial until all planned coverage is assembled and reviewed.


### 2026-12-24 — Five-second account fallback for the Wolf knock

Use this only if the signed-in editor offers a maximum of five seconds and the user has approved generation. The existing 10-second prompt remains the preferred single-shot specification if the UI actually supports it. Do not purchase an upgrade.

**Clip A — first two knocks (5 seconds)**
- [REFERENCE USE] Approved `wolf-character-reference-001`; exact final frame of `rabbit-scene3-wolf-arrival-001` as incoming first frame if supported.
- [IDENTITY / CONTINUITY] Same blue-violet Wolf, brown floppy hat, green outfit, same fluffy tail, same closed cottage door, same screen side and camera axis.
- [ACTION 0.0–0.5s] Match and hold the incoming frame.
- [ACTION 0.5–4.5s] Wolf makes exactly two clearly visible paw-to-door contacts, separated by a readable pause. No third contact in this clip.
- [ACTION 4.5–5.0s] End with the paw lifted and poised near the same door panel, in a stable composition that can continue naturally.
- [CAMERA] Locked medium exterior shot; no axis crossing, reframing, door movement or location change.
- [SOUND] Do not rely on generated audio; add exactly two knock effects in editing, synchronized to the visible contacts.
- [NEGATIVES] No extra/missed contacts, no door opening, no changed Wolf/cottage, no extra character, no text or watermark.
- [OUTGOING FINAL FRAME] Actual generated final frame with Wolf paw poised for the third knock. Extract only after review.

**Clip B — third knock and reaction (5 seconds)**
- [REFERENCE USE] Use the actual approved Clip A final frame as the exact incoming first frame; hold it for 0.3–0.5s if supported.
- [IDENTITY / CONTINUITY] Repeat Clip A's Wolf, clothing, fur, cottage, door panel, camera and lighting descriptions word-for-word.
- [ACTION 0.0–0.5s] Exact match-in to Clip A's outgoing frame.
- [ACTION 0.5–1.5s] Make exactly one final visible paw-to-door contact, then lower the paw. This is knock number three, not a new set of knocks.
- [ACTION 1.5–3.0s] Wolf pauses and listens with one ear angled toward the closed door.
- [ACTION 3.0–5.0s] A restrained mischievous smile forms; end on a stable exterior composition for the next handoff.
- [CAMERA] Same locked medium exterior angle; no axis crossing or sudden push-in.
- [SOUND] Add exactly one third knock effect at the visible contact; allow its resonance to decay naturally.
- [NEGATIVES] No fourth knock, no missing third contact, no changed identity/location, no door opening, no extra characters, no text or watermark.
- [OUTGOING FINAL FRAME] Actual approved Clip B final frame; extract and register only after review.

**Acceptance:** Across both clips, count exactly three visible contacts total (2 + 1), with three corresponding edited knock effects. Check metadata on each exported MP4. If exact first/last-frame controls are absent, do not claim a frame-perfect handoff; record that limitation and stop before any credit-consuming generation unless the user approves an alternate workflow.


## Five-second Basic-plan fallback — 2027-01-02

The existing dedicated Wolf-knock specification is a 10-second single-clip plan. The current official VideoExpress Help Center describes Basic clips as up to 5 seconds and All-Access clips as up to 10 seconds; the user's account tier has not been verified. Do not assume the 10-second prompt fits the account.

If the signed-in UI exposes a 5-second maximum, use two independently reviewable clips rather than shortening the three-knock action into an unreadable burst:

- **Clip A (5s):** exact incoming frame from the reviewed final frame of `rabbit-scene3-wolf-arrival-001` if first-frame reference is available; show exactly two deliberate paw-to-door contacts, then finish with the paw clearly raised and held before the third contact. Keep the door closed and camera axis fixed.
- **Clip B (5s):** use Clip A's actual approved final frame as the exact first frame if supported; show exactly one third paw-to-door contact, lower the paw, listen, then give the restrained mischievous smile. Do not add any extra knock.
- Keep Wolf identity unchanged: blue-violet fur, brown floppy hat, green outfit and fluffy tail. Preserve the same cottage door, hinge/handle side, daylight, camera angle and screen direction.
- If first/last-frame controls are absent, do not claim a frame-locked handoff. Use the closest available approved reference and mark the handoff as a continuity risk for review.
- Treat both outputs as **partial Scene 3 coverage** until the user supplies the actual exported files and they pass metadata, action-count and frame-continuity review.

This is a prompt/shot-planning fallback only. No image or video was generated during this update.
