# THE CURSE OF THE LOST SUN
## 10-Minute Director's Cut — VideoExpress 3.5 Production Pack

**Status:** Continuity-controlled production pack. Clips 01–03 exist as VideoExpress drafts; none are approved. Pause further scene generation until the opening and outgoing frames of the first connected sequence pass review. The project now has a provisional Lost Sun Character Bible and reference registry, but no approved/generated Lost Sun assets, project manifest, storyboard or correction history. E1/G1/C1 and similar labels below are temporary prompt-slot aliases only, not verified GitHub asset IDs or approved VideoExpress references. The original vertical short is reference material only; it is not the 10-minute production and is not registered as a generated asset here. Do not generate until the project manifest and reference records are present; after that, generate only the approved five-clip test batch and review it before scaling.
**Production branch:** `feat/lost-sun-10min-directors-cut`
**Format:** Landscape 16:9, 1920×1080, 60 separate clips, each requested at exactly 10 seconds (never exceed 10 seconds).
**Target assembled runtime:** 600 seconds / 10:00. Actual VideoExpress outputs may be slightly over 10.000 seconds (the repository has recorded 10.041667-second outputs); trim each selected clip to its approved 10-second timeline slot during assembly.
**Story basis:** Expanded original adventure developed from the user's current *Curse of the Lost Sun* short-film concept and the previously discussed 14-beat outline. The GitHub project still does not contain a user-approved canonical Lost Sun script; the provisional Character Bible is maintained separately in `character-bible.md` and remains subject to reference confirmation. It does not alter the Rabbit or Magpie projects.

---

## 1. Story promise and emotional arc

An explorer follows an inherited compass into a forgotten desert temple. By activating its mechanism, he weakens the seal that keeps an ancient darkness imprisoned. The temple's guardian awakens and initially appears to be the threat. The explorer learns that the guardian is the last protector of the Lost Sun, an ancient source of light that keeps the darkness beneath the world. When the seal begins to fail, the explorer can flee or accept responsibility for what he has awakened. He chooses to stay, works with the guardian, restores the Sun, and returns to the desert changed.

**Theme:** Courage means accepting responsibility for the consequences of our actions and protecting what matters, even when we are afraid.

**Audience promise:** A complete adventure with a clear mystery, escalating danger, a meaningful choice, a visible victory and a resolved ending. No sequel cliffhanger.

### Six-act structure

| Act | Clips | Runtime | Dramatic purpose |
|---|---:|---:|---|
| I. The Call of the Compass | 01–10 | 1:40 | Establish explorer, heirloom, mystery and decision |
| II. The Temple Remembers | 11–20 | 1:40 | Discover temple, solve entry mechanism and descend |
| III. The Keeper Awakens | 21–30 | 1:40 | Guardian appears threatening, then protects explorer |
| IV. The Truth Beneath the Sand | 31–40 | 1:40 | Reveal the seal, stakes and alliance; overcome first obstacle |
| V. The Heart of the Temple | 41–50 | 1:40 | Cross the dangerous route, reach altar and make the moral choice |
| VI. The Lost Sun Restored | 51–60 | 1:40 | Restore seal, guardian's sacrifice, victory and emotional resolution |
| **Total** | **01–60** | **10:00** | **Complete story** |

---

## 2. Canonical visual and audio Bible

### Explorer — provisional identity lock; verify against the user's reference
Select the exact user-provided explorer portrait/full-body image before generation; this repository currently has no registered Lost Sun explorer reference asset. Preserve exactly: young adult man; same face, eye colour, dark wavy/curly hair, facial proportions and skin tone; burgundy scarf; dusty beige tunic; dark brown leather vest; cross-body leather strap and satchel; dark trousers; brown boots; leather belt. Do not add a hat, armour, jewellery, weapons or a new costume. His voice is a natural young adult male, restrained and emotionally believable.

### Guardian — provisional identity lock; verify against the user's reference
Select the exact user-provided guardian portrait/full-body image before generation; this repository currently has no registered Lost Sun guardian reference asset. Preserve exactly: one towering ancient humanoid guardian; weathered stone-textured body; aged bronze Egyptian armour; same pharaonic helmet; single horizontal cyan visor; same turquoise-crystal staff; same armour engravings and proportions. It is one being, not a statue plus a second robot. Voice: deep, resonant, ancient male, measured and compassionate beneath its stern exterior.

### Sun Compass — provisional prop lock; verify against the user's reference
Select the exact user-provided golden-brass circular compass reference before generation; this repository currently has no registered Lost Sun compass asset. Do not generate a substitute. Use only that confirmed reference with its exact engraved casing and central turquoise crystal. Never substitute a generic compass, a different compass face, a needle-only compass, a pocket watch or a newly designed artefact. Keep it in the explorer's right or left hand exactly as specified in each shot; show transfers explicitly.

### Visual style anchor
Photorealistic cinematic archaeological fantasy adventure; tactile sandstone, aged bronze, natural skin and fabric, physically believable dust, water and stone; restrained turquoise supernatural light against warm desert gold; theatrical contrast, atmospheric depth, controlled highlights, realistic scale and motivated camera movement. The explorer and guardian designs remain identical in every clip. Landscape 16:9 composition (1920×1080) with important faces, compass and action kept within the central safe area. Do not imitate a specific living filmmaker or reproduce a particular film frame.

### Location geography
1. Exterior desert: golden dunes, one half-buried black obelisk, the same distant sandstone temple.
2. Temple exterior: one monumental sandstone entrance with matching sun engraving and sealed doors.
3. Upper corridor: threshold leads to one long sandstone corridor and descending stairs.
4. Underground chamber: turquoise pool at screen-left, monumental throne ahead, sandstone pillars, floor groove leading toward the altar.
5. Flooded passage: narrow sandstone corridor, shallow turquoise water, cracked arch, one fallen pillar.
6. Heart chamber: circular Lost Sun altar with concentric rings and a central socket; floor crack from which shadow mist emerges.
7. Final exterior: same temple and desert at golden sunrise. Do not teleport characters between these locations; show travel in the clips.

### Audio Bible
- Explorer dialogue: young adult male, natural conversational delivery, same timbre and accent across clips.
- Guardian dialogue: deep ancient male, resonant and controlled, not a monster growl.
- Narrator: one mature warm cinematic male voice, recorded/selected once and reused. Add narration in editing rather than relying on inconsistent generated narration.
- Production sound: generate only short, visible-action-linked effects and ambience in clips. Add a single continuous score in the edit to avoid abrupt music resets.
- Music arc: Act I mystery (low strings, desert air); Act II discovery (subtle percussion and resonant textures); Act III threat (low brass, bass and restrained choir); Act IV revelation (warm strings under tension); Act V determination (rising pulse and heroic brass); Act VI orchestral triumph and gentle resolution.
- No lyrics. No captions, title cards or subtitles generated in the clips; add typography in editing.

---

## 3. VideoExpress 3.5 operating rules from this repository

The mandatory source is `AGENTS.md`; the operational guide is `docs/videoexpress-35-cheatsheet.md`.

1. Keep **Automatically enhance my image prompt** OFF for finalized prompts.
2. Keep **Automatically enhance my video prompt** OFF in Advanced Mode.
3. Use **Manual Video Length = 10 seconds** for each clip. Verify it before every generation.
4. Use **Landscape 16:9** every time. Verify it before every generation.
5. Use **Use Consistent Character** when the shot contains the explorer and/or guardian; load the exact approved references.
6. Use **Image Type: Human** for explorer-led photorealistic shots if that matches the chosen workflow; use the closest appropriate available image type for the guardian/prop-only shot. The exact dropdown options can vary; do not guess if the UI differs.
7. Public gallery sharing OFF.
8. Use a single continuous shot and one main action beat per 10-second clip. Do not ask for unrelated camera cuts inside the clip.
9. Each clip has a unique ID, an exact opening state and an exact outgoing final state.
10. Generate and review one clip before moving to the next. Do not batch-generate 60 unreviewed clips.
11. The actual previous clip's approved final frame is the next clip's exact opening image where supported. Reuse the exact still, not a newly invented approximation.
12. The final frame must be planned for the next clip. If the generated clip does not end in the planned state, correct it or adapt the next opening only after review; do not silently accept a continuity break.

### Reference-slot priority
The UI screenshot shows two reference-photo slots. For each clip:
- The exact previous final frame is the **start image / opening keyframe** when the editor supports it.
- Reference Photo 1 is the recurring character whose identity is most important in that shot.
- Reference Photo 2 is the second interacting character or the featured prop (especially the Sun Compass or guardian).
- If a shot contains explorer + compass, use explorer + compass.
- If it contains explorer + guardian, use explorer + guardian.
- If it contains guardian + altar, use guardian + altar.
- If the previous final frame must occupy one of the two slots, prioritize the handoff frame and the most important identity reference; use the exact canonical text description for the remaining subject, and flag the trade-off for review.
- Never use an unrelated reference merely to fill a slot.

### Exact handoff protocol
For clip N:
1. Generate and review clip N.
2. Select the approved take.
3. Export or capture its actual last frame.
4. Inspect the last frame for pose, screen side, facing, hand/prop ownership, camera angle, scale, background, lighting and direction of motion.
5. Save it as `LOSTSUN_v1_CLIP_NN_FINAL.png`.
6. Use that exact image as clip N+1's opening image where supported.
7. In the next prompt, state that the supplied start image is the exact opening frame; do not restate a contradictory pose.
8. Keep the same camera axis and screen direction unless a motivated camera move is described.
9. Reject or correct any clip that begins from a different pose/location/prop state.
10. The next clip's final frame is already specified below.

---


## Continuity correction gate — mandatory before further generation

The first draft sequence exposed a continuity risk: VideoExpress may reinterpret a prompt instead of preserving the preceding frame. Therefore the next production pass must use a strict handoff workflow.

1. Treat the actual approved final frame of clip N as the authoritative opening image for clip N+1; written prompts may describe only the action that follows that frame.
2. Before generating clip N+1, verify the opening still against the previous clip for explorer identity, wardrobe, screen side, camera height, lens feel, horizon/location, lighting direction, prop design, prop ownership and hand position.
3. Specify one visible action per clip and a held final pose for the last two seconds. Do not ask the model to introduce a new location, costume, prop or camera axis in the same beat as the handoff.
4. Generate the next keyframe from the handoff still when the UI supports it; otherwise stop and record the limitation rather than substituting a new composition.
5. Review the rendered clip and its actual last frame before starting the next clip. If the endpoint is wrong, mark the draft as rejected and regenerate or revise the shot plan; do not silently advance.
6. Keep all existing drafts as review candidates. Deletion requires a fresh user confirmation at the moment of deletion.
7. Do not generate clips 04–60 until the connected 01–03 sequence has passed a human visual review.

## 4. Copy-ready clip prompts

**How to use each clip:** First create/select the keyframe described in **IMAGE PROMPT** using the named references. Then paste the **VIDEO AND AUDIO PROMPT** into the right-hand field, set Manual Video Length to 10 seconds, and generate. The Video and Audio Prompt is one continuous take with a timed action progression, not three separate clips. Keep generated music off where possible; add the continuous score in editing. Spoken lines are short enough for a 10-second beat; if lip-sync clips clip a line, shorten the line rather than speeding up the voice.



## ACT I — THE CALL OF THE COMPASS


### CLIP 01 — The Last Dune
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer full-body; desert master frame  
**Incoming state:** Explorer alone, back three-quarter, walking screen-right along a high ochre dune; distant half-buried black obelisk on horizon.  
**Outgoing handoff:** Explorer stopped, gaze fixed on the glint; camera and horizon locked for Clip 02.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_01_THE_LAST_DUNE]

[SUBJECT]
The exact approved explorer, seen full body from behind on a vast golden desert dune, black half-buried obelisk far ahead, tiny turquoise glint in sand near his boots, late-afternoon sun from camera-left, landscape cinematic composition.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer alone, back three-quarter, walking screen-right along a high ochre dune; distant half-buried black obelisk on horizon.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 01 — THE LAST DUNE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer full-body; desert master frame. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer alone, back three-quarter, walking screen-right along a high ochre dune; distant half-buried black obelisk on horizon.

[SCENE]
Explorer alone, back three-quarter, walking screen-right along a high ochre dune; distant half-buried black obelisk on horizon. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He walks steadily toward the obelisk; wind lifts the burgundy scarf; he stops as a turquoise glint appears beneath the sand.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous rear three-quarter tracking shot, ending with explorer stopped in left third and obelisk centred in distance. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Wind over dunes, measured boots in sand, faint low crystal tone at end. NARRATOR (added in edit): “Beyond the last caravan road, the desert kept a secret older than memory.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer stopped, gaze fixed on the glint; camera and horizon locked for Clip 02.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 02 — A Mark Beneath the Sand
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; previous final frame as exact opening  
**Incoming state:** Explorer stopped, gaze fixed on the glint; camera and horizon locked for Clip 02.
**Outgoing handoff:** The revealed sun engraving fills centre frame; explorer’s right hand rests at lower-left. Clip 03 starts on this exact layout.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_02_A_MARK_BENEATH_THE_SAND]

[SUBJECT]
Use the actual approved final-frame still from Clip 01 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer kneels at the glint in the same dune; his right hand reaches toward the sand, obelisk remains distant behind him.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 02 — A MARK BENEATH THE SAND]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; previous final frame as exact opening. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer kneels at the glint in the same dune; his right hand reaches toward the sand, obelisk remains distant behind him.

[SCENE]
Explorer kneels at the glint in the same dune; his right hand reaches toward the sand, obelisk remains distant behind him. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He brushes sand away with his right hand, exposing a circular sun engraving in a flat stone; he pauses without lifting it.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked medium close shot from low three-quarter angle; end with engraving centred and hand resting beside it. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Sand brushing stone, wind softens, a single gritty stone scrape. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
The revealed sun engraving fills centre frame; explorer’s right hand rests at lower-left. Clip 03 starts on this exact layout.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 03 — The Ancient Emblem
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer portrait; previous final frame as exact opening  
**Incoming state:** The revealed sun engraving fills centre frame; explorer’s right hand rests at lower-left
**Outgoing handoff:** His gaze drops toward his satchel; glowing mark remains in lower frame. Clip 04 begins as he reaches into the satchel.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_03_THE_ANCIENT_EMBLEM]

[SUBJECT]
Use the actual approved final-frame still from Clip 02 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
The circular sun engraving remains centred; explorer’s face appears above it, studying the mark.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 03 — THE ANCIENT EMBLEM]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer portrait; previous final frame as exact opening. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. The circular sun engraving remains centred; explorer’s face appears above it, studying the mark.

[SCENE]
The circular sun engraving remains centred; explorer’s face appears above it, studying the mark. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He traces one groove with a fingertip; a faint turquoise line glows beneath the dust; he withdraws his hand in surprise.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow controlled push-in from the engraving to his eyes; finish with his eyes and the glowing mark both visible. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Finger on stone, faint crystalline hum, wind. EXPLORER, quietly: “I know this symbol.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
His gaze drops toward his satchel; glowing mark remains in lower frame. Clip 04 begins as he reaches into the satchel.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 04 — The Compass Heirloom
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; C1 Sun Compass  
**Incoming state:** His gaze drops toward his satchel; glowing mark remains in lower frame
**Outgoing handoff:** Compass held at chest height, crystal facing camera; Clip 05 opens on same hold.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_04_THE_COMPASS_HEIRLOOM]

[SUBJECT]
Use the actual approved final-frame still from Clip 03 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer opens his worn leather satchel; the original golden Sun Compass rests inside, crystal unlit.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 04 — THE COMPASS HEIRLOOM]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; C1 Sun Compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer opens his worn leather satchel; the original golden Sun Compass rests inside, crystal unlit.

[SCENE]
Explorer opens his worn leather satchel; the original golden Sun Compass rests inside, crystal unlit. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He lifts the exact compass with both hands; the crystal gives one weak pulse; his thumb touches the rim.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked close-up on hands and compass, then slight tilt to include his face; no cut; finish with compass at chest height. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Leather flap, metal click, one soft crystal pulse. NARRATOR (edit): “The compass had belonged to his family for generations. No one had ever learned why.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass held at chest height, crystal facing camera; Clip 05 opens on same hold.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 05 — A Needle Without North
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; C1 compass  
**Incoming state:** Compass held at chest height, crystal facing camera; Clip 05 opens on same hold.
**Outgoing handoff:** Needle fixed east; compass remains level in his hands. Clip 06 begins with the explorer turning toward that direction.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_05_A_NEEDLE_WITHOUT_NORTH]

[SUBJECT]
Use the actual approved final-frame still from Clip 04 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer holds the compass at chest height, same grip and orientation as Clip 04.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 05 — A NEEDLE WITHOUT NORTH]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer holds the compass at chest height, same grip and orientation as Clip 04.

[SCENE]
Explorer holds the compass at chest height, same grip and orientation as Clip 04. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The needle trembles, spins once, then settles pointing toward the distant east; the explorer turns his eyes in that direction.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Gentle push-in to compass face, ending with needle direction readable and his profile behind it. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Fine metallic ticking, crystal hum, wind. EXPLORER: “East. It wants me to go east.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Needle fixed east; compass remains level in his hands. Clip 06 begins with the explorer turning toward that direction.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 06 — The City Beneath the Dunes
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; previous final frame as exact opening  
**Incoming state:** Needle fixed east; compass remains level in his hands
**Outgoing handoff:** Temple fills the horizon; explorer remains at lower centre, still facing it. Clip 07 opens on same vista.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_06_THE_CITY_BENEATH_THE_DUNES]

[SUBJECT]
Use the actual approved final-frame still from Clip 05 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands on the same dune, facing east; compass held low in his left hand.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 06 — THE CITY BENEATH THE DUNES]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; previous final frame as exact opening. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands on the same dune, facing east; compass held low in his left hand.

[SCENE]
Explorer stands on the same dune, facing east; compass held low in his left hand. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He climbs the final few steps to the ridge; beyond it, a vast ancient temple complex emerges from the dunes.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous rising crane from behind his shoulder to reveal the temple; finish with temple dominating upper frame. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Boots in sand, wind builds, distant low orchestral texture for edit. NARRATOR (edit): “At sunrise, the dunes revealed a city that no map remembered.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Temple fills the horizon; explorer remains at lower centre, still facing it. Clip 07 opens on same vista.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 07 — The First Warning
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; C1 compass  
**Incoming state:** Temple fills the horizon; explorer remains at lower centre, still facing it
**Outgoing handoff:** Explorer shields compass, eyes fixed on the darkening temple. Clip 08 starts with same pose and storm direction.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_07_THE_FIRST_WARNING]

[SUBJECT]
Use the actual approved final-frame still from Clip 06 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands in foreground facing temple; compass in his left hand; wind moves scarf.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 07 — THE FIRST WARNING]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands in foreground facing temple; compass in his left hand; wind moves scarf.

[SCENE]
Explorer stands in foreground facing temple; compass in his left hand; wind moves scarf. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: A dark cloud passes over the temple; compass crystal dims, then flashes twice; explorer shields it with his right hand.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium side profile, slow push toward the compass; end with cloud shadow crossing his face. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Wind deepens, two crystal pulses, distant thunder. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer shields compass, eyes fixed on the darkening temple. Clip 08 starts with same pose and storm direction.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 08 — The Sandstorm
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; C1 compass  
**Incoming state:** Explorer shields compass, eyes fixed on the darkening temple
**Outgoing handoff:** He faces the rock overhang, compass secured against chest. Clip 09 opens with overhang at same screen position.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_08_THE_SANDSTORM]

[SUBJECT]
Use the actual approved final-frame still from Clip 07 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer braces on the dune with compass protected in both hands; temple remains ahead through blowing sand.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 08 — THE SANDSTORM]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer braces on the dune with compass protected in both hands; temple remains ahead through blowing sand.

[SCENE]
Explorer braces on the dune with compass protected in both hands; temple remains ahead through blowing sand. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: A sudden gust drives sand across frame; he turns his back to the wind and wraps scarf across his mouth while keeping compass secure.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous medium tracking shot moving with his turn; end with him facing a dark rock overhang at screen-left. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Strong wind, sand hiss, scarf flutter, no speech. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
He faces the rock overhang, compass secured against chest. Clip 09 opens with overhang at same screen position.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 09 — Shelter in the Storm
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; previous final frame as exact opening  
**Incoming state:** He faces the rock overhang, compass secured against chest
**Outgoing handoff:** Explorer looks down at compass; storm remains visible through opening. Clip 10 starts on same seated pose.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_09_SHELTER_IN_THE_STORM]

[SUBJECT]
Use the actual approved final-frame still from Clip 08 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer faces the rock overhang, compass held to chest; sandstorm blows from screen-right.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 09 — SHELTER IN THE STORM]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; previous final frame as exact opening. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer faces the rock overhang, compass held to chest; sandstorm blows from screen-right.

[SCENE]
Explorer faces the rock overhang, compass held to chest; sandstorm blows from screen-right. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He steps under the overhang, crouches and waits as sand streams past the entrance; the compass glow steadies.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked medium-wide from inside the shelter looking out; end with explorer seated at right and storm visible outside. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Wind buffets rock, loose sand skitters, soft breathing. NARRATOR (edit): “The storm forced him to wait. In the silence, he remembered the warning carved beside the old family compass.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer looks down at compass; storm remains visible through opening. Clip 10 starts on same seated pose.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 10 — The Promise
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; C1 compass  
**Incoming state:** Explorer looks down at compass; storm remains visible through opening
**Outgoing handoff:** He stands facing the shelter exit with compass in right hand; Clip 11 begins as he steps out.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_10_THE_PROMISE]

[SUBJECT]
Use the actual approved final-frame still from Clip 09 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer sits beneath overhang, looking down at compass; storm still moves beyond entrance.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 10 — THE PROMISE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer sits beneath overhang, looking down at compass; storm still moves beyond entrance.

[SCENE]
Explorer sits beneath overhang, looking down at compass; storm still moves beyond entrance. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He turns the compass over and notices a tiny matching sun engraving on its back; his expression shifts from fear to resolve.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow close push from compass back to his eyes; end with him rising into frame. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Thumb on engraved metal, storm begins to fade, quiet breath. EXPLORER, softly: “I’ll find out what you were made to protect.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
He stands facing the shelter exit with compass in right hand; Clip 11 begins as he steps out.
```

**EDIT MUSIC CUE:** Act I — restrained mystery, low strings and desert air.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.


## ACT II — THE TEMPLE REMEMBERS


### CLIP 11 — After the Storm
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; previous final frame as exact opening  
**Incoming state:** He stands facing the shelter exit with compass in right hand; Clip 11 begins as he steps out.
**Outgoing handoff:** Explorer walks screen-right toward temple; footprints lead from lower frame. Clip 12 continues the same direction.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_11_AFTER_THE_STORM]

[SUBJECT]
Use the actual approved final-frame still from Clip 10 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands at shelter exit, compass in right hand; storm has passed and temple is visible again.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 11 — AFTER THE STORM]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; previous final frame as exact opening. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands at shelter exit, compass in right hand; storm has passed and temple is visible again.

[SCENE]
Explorer stands at shelter exit, compass in right hand; storm has passed and temple is visible again. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He steps into clear morning light and starts toward the temple, leaving a single line of footprints.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Rear tracking shot at waist height, one gentle follow; end with his footprints leading toward the temple. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Wind calms, birds far away, boots on damp sand. NARRATOR (edit): “He could have returned to safety. Instead, he chose to follow the truth.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer walks screen-right toward temple; footprints lead from lower frame. Clip 12 continues the same direction.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 12 — The Long Approach
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; T1 temple entrance  
**Incoming state:** Explorer walks screen-right toward temple; footprints lead from lower frame. Clip 12 continues the same direction.
**Outgoing handoff:** Explorer's right boot rests on first stone step, facing upward toward doorway. Clip 13 opens on same foot placement.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_12_THE_LONG_APPROACH]

[SUBJECT]
Use the actual approved final-frame still from Clip 11 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer walks screen-right across open sand toward the same temple; its monumental doorway is now larger.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 12 — THE LONG APPROACH]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; T1 temple entrance. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer walks screen-right across open sand toward the same temple; its monumental doorway is now larger.

[SCENE]
Explorer walks screen-right across open sand toward the same temple; its monumental doorway is now larger. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He crosses a shallow dry wadi and reaches the first carved stone steps; scarf trails in wind.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Side-on medium-wide tracking shot, camera keeps same walking speed; finish at foot of first step. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Footsteps change from sand to stone, wind, distant birds. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer's right boot rests on first stone step, facing upward toward doorway. Clip 13 opens on same foot placement.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 13 — The Door of Kings
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; T1 temple entrance  
**Incoming state:** Explorer's right boot rests on first stone step, facing upward toward doorway
**Outgoing handoff:** Compass aligned visually beneath the lintel symbol; Clip 14 opens on same alignment.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_13_THE_DOOR_OF_KINGS]

[SUBJECT]
Use the actual approved final-frame still from Clip 12 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands at base of temple steps, right boot on first step, looking up at closed entrance.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 13 — THE DOOR OF KINGS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; T1 temple entrance. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands at base of temple steps, right boot on first step, looking up at closed entrance.

[SCENE]
Explorer stands at base of temple steps, right boot on first step, looking up at closed entrance. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He climbs three steps and stops before the massive sealed doors; he raises the compass to compare its symbol with the lintel.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Low-angle locked shot from behind, doors fill upper frame; end with compass raised toward lintel. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone footsteps, wind funnels through pillars, faint metal resonance. EXPLORER: “The mark is here too.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass aligned visually beneath the lintel symbol; Clip 14 opens on same alignment.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 14 — A Door That Remembers
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; C1 compass  
**Incoming state:** Compass aligned visually beneath the lintel symbol; Clip 14 opens on same alignment.
**Outgoing handoff:** His palm remains on the door; turquoise line glows beneath it. Clip 15 starts with same hand contact.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_14_A_DOOR_THAT_REMEMBERS]

[SUBJECT]
Use the actual approved final-frame still from Clip 13 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Compass raised beneath the temple lintel symbol; explorer's face visible in three-quarter profile.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 14 — A DOOR THAT REMEMBERS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Compass raised beneath the temple lintel symbol; explorer's face visible in three-quarter profile.

[SCENE]
Compass raised beneath the temple lintel symbol; explorer's face visible in three-quarter profile. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The compass crystal pulses in the same rhythm as a faint line in the lintel; explorer lowers it and touches the door with his free hand.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow push-in along the matching symbols; end on his palm touching the door. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Three soft crystal pulses, stone resonance. NARRATOR (edit): “The temple was not locked against him. It was waiting for the key.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
His palm remains on the door; turquoise line glows beneath it. Clip 15 starts with same hand contact.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 15 — The First Test
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; T1 temple entrance  
**Incoming state:** His palm remains on the door; turquoise line glows beneath it
**Outgoing handoff:** Compass crystal points toward a floor engraving at his feet. Clip 16 begins on this downward direction.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_15_THE_FIRST_TEST]

[SUBJECT]
Use the actual approved final-frame still from Clip 14 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer's palm rests on the door; compass glows faintly in his other hand.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 15 — THE FIRST TEST]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; T1 temple entrance. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer's palm rests on the door; compass glows faintly in his other hand.

[SCENE]
Explorer's palm rests on the door; compass glows faintly in his other hand. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He presses the sun-shaped carving; nothing happens. He studies the compass and notices its crystal faces downward.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked medium close shot, hands and symbol visible; finish with compass turned crystal-down. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone touch, brief silence-like room tone avoided; use soft wind and a muted click. EXPLORER: “Not the door… the ground.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass crystal points toward a floor engraving at his feet. Clip 16 begins on this downward direction.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 16 — The Hidden Floor
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; M1 mechanism  
**Incoming state:** Compass crystal points toward a floor engraving at his feet
**Outgoing handoff:** The central socket is fully visible; explorer's hands frame it. Clip 17 opens on same overhead layout.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_16_THE_HIDDEN_FLOOR]

[SUBJECT]
Use the actual approved final-frame still from Clip 15 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer looks down at a circular floor engraving just inside threshold; compass aimed toward it.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 16 — THE HIDDEN FLOOR]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; M1 mechanism. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer looks down at a circular floor engraving just inside threshold; compass aimed toward it.

[SCENE]
Explorer looks down at a circular floor engraving just inside threshold; compass aimed toward it. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He kneels and brushes dust from the ring, revealing a central socket matching the compass.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Overhead-to-medium single tilt down, ending with ring and explorer's hands centred. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Dust brushing stone, small metal tick. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
The central socket is fully visible; explorer's hands frame it. Clip 17 opens on same overhead layout.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 17 — The Key Fits
**Duration:** 10 seconds exactly requested  
**References:** C1 compass; M1 mechanism  
**Incoming state:** The central socket is fully visible; explorer's hands frame it
**Outgoing handoff:** Compass seated flush, crystal centred. Clip 18 opens with same top-down composition.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_17_THE_KEY_FITS]

[SUBJECT]
Use the actual approved final-frame still from Clip 16 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
The circular socket is centred; exact compass lies beside explorer's right hand.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 17 — THE KEY FITS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. C1 compass; M1 mechanism. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. The circular socket is centred; exact compass lies beside explorer's right hand.

[SCENE]
The circular socket is centred; exact compass lies beside explorer's right hand. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: His right hand lifts the compass and lowers it carefully into the socket until the casing sits flush.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked overhead close shot, no camera move; end with compass seated perfectly in socket. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Metal settling into stone, low mechanical click, crystal hum. EXPLORER, under breath: “Please work.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass seated flush, crystal centred. Clip 18 opens with same top-down composition.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 18 — The Temple Opens
**Duration:** 10 seconds exactly requested  
**References:** C1 compass; M1 mechanism  
**Incoming state:** Compass seated flush, crystal centred
**Outgoing handoff:** Door has opened a narrow dark gap; compass remains fixed in mechanism. Clip 19 opens on same gap.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_18_THE_TEMPLE_OPENS]

[SUBJECT]
Use the actual approved final-frame still from Clip 17 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Compass seated flush in socket; rings still.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 18 — THE TEMPLE OPENS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. C1 compass; M1 mechanism. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Compass seated flush in socket; rings still.

[SCENE]
Compass seated flush in socket; rings still. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Turquoise light runs through concentric engravings; rings rotate in sequence and a heavy stone door begins sliding inward.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow overhead pull back to reveal rotating rings; end with door visibly separating in background. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Rings grind, stone rumble, crystal resonance. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Door has opened a narrow dark gap; compass remains fixed in mechanism. Clip 19 opens on same gap.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 19 — Beyond the Threshold
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; T1 temple entrance  
**Incoming state:** Door has opened a narrow dark gap; compass remains fixed in mechanism
**Outgoing handoff:** Explorer inside, facing a long dark corridor; doorway behind him. Clip 20 starts from same corridor axis.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_19_BEYOND_THE_THRESHOLD]

[SUBJECT]
Use the actual approved final-frame still from Clip 18 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
The temple door stands partly open; explorer at threshold, compass now retrieved and in right hand.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 19 — BEYOND THE THRESHOLD]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; T1 temple entrance. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. The temple door stands partly open; explorer at threshold, compass now retrieved and in right hand.

[SCENE]
The temple door stands partly open; explorer at threshold, compass now retrieved and in right hand. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He pulls the heavy door wider and steps across the threshold into darkness.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Rear medium shot, camera follows one step inside; finish with his silhouette just within doorway. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone door grind, boots echo from sand to stone. NARRATOR (edit): “With one turn of the key, the forgotten city opened its heart.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer inside, facing a long dark corridor; doorway behind him. Clip 20 starts from same corridor axis.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 20 — The First Hall
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; H1 chamber/location style  
**Incoming state:** Explorer inside, facing a long dark corridor; doorway behind him
**Outgoing handoff:** Explorer stops at stairwell edge and looks down. Clip 21 begins with same position.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_20_THE_FIRST_HALL]

[SUBJECT]
Use the actual approved final-frame still from Clip 19 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands just inside corridor, doorway behind; corridor stretches forward.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 20 — THE FIRST HALL]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; H1 chamber/location style. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands just inside corridor, doorway behind; corridor stretches forward.

[SCENE]
Explorer stands just inside corridor, doorway behind; corridor stretches forward. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He walks slowly down the corridor as narrow shafts of daylight reveal dust, carved walls and a distant stairwell.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous forward tracking shot behind explorer; end at stairwell edge. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Echoing footsteps, dust, distant water drip. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer stops at stairwell edge and looks down. Clip 21 begins with same position.
```

**EDIT MUSIC CUE:** Act II — discovery pulse, subtle percussion and ancient resonance.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.


## ACT III — THE KEEPER AWAKENS


### CLIP 21 — The Descent
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; H1 chamber  
**Incoming state:** Explorer stops at stairwell edge and looks down
**Outgoing handoff:** Explorer reaches chamber floor, facing a vast underground room. Clip 22 opens in same orientation.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_21_THE_DESCENT]

[SUBJECT]
Use the actual approved final-frame still from Clip 20 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands at top of descending stairs, looking down into blue-green darkness.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 21 — THE DESCENT]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; H1 chamber. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands at top of descending stairs, looking down into blue-green darkness.

[SCENE]
Explorer stands at top of descending stairs, looking down into blue-green darkness. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He descends carefully, one hand sliding along wall, compass held close; turquoise reflections grow brighter.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Rear follow shot descending at walking pace; end as his boot reaches the chamber floor. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Footsteps echo downward, water drips, low subterranean wind. NARRATOR (edit): “Far below the temple, the air grew cold and the walls began to glow.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer reaches chamber floor, facing a vast underground room. Clip 22 opens in same orientation.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 22 — The Chamber Below
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; H1 chamber  
**Incoming state:** Explorer reaches chamber floor, facing a vast underground room
**Outgoing handoff:** Explorer stops facing the throne; pool at screen-left. Clip 23 starts on same composition.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_22_THE_CHAMBER_BELOW]

[SUBJECT]
Use the actual approved final-frame still from Clip 21 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands at bottom of stairs, chamber ahead; turquoise pool and distant throne visible.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 22 — THE CHAMBER BELOW]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; H1 chamber. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands at bottom of stairs, chamber ahead; turquoise pool and distant throne visible.

[SCENE]
Explorer stands at bottom of stairs, chamber ahead; turquoise pool and distant throne visible. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He takes three cautious steps into the chamber; ripples move across the pool though nothing touches it.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow lateral track revealing pool and throne while keeping explorer in foreground; end with throne centred. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Echoing steps, water ripples, distant low metallic resonance. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer stops facing the throne; pool at screen-left. Clip 23 starts on same composition.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 23 — The Silent Throne
**Duration:** 10 seconds exactly requested  
**References:** G1 guardian; H1 chamber  
**Incoming state:** Explorer stops facing the throne; pool at screen-left
**Outgoing handoff:** Guardian finger remains lifted; rest of body still. Clip 24 opens on same hand.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_23_THE_SILENT_THRONE]

[SUBJECT]
Use the actual approved final-frame still from Clip 22 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
The same throne is centred in the chamber; approved guardian sits completely motionless, staff beside its body.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 23 — THE SILENT THRONE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G1 guardian; H1 chamber. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. The same throne is centred in the chamber; approved guardian sits completely motionless, staff beside its body.

[SCENE]
The same throne is centred in the chamber; approved guardian sits completely motionless, staff beside its body. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Dust falls from the guardian's shoulder; one stone finger twitches; turquoise reflections tremble on armour.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow controlled push toward guardian hand and torso; end with finger lifted slightly. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Falling dust, tiny stone crack, deep distant pulse. NARRATOR (edit): “For a thousand years, the keeper had not moved.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian finger remains lifted; rest of body still. Clip 24 opens on same hand.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 24 — A Light in the Dark
**Duration:** 10 seconds exactly requested  
**References:** G1 guardian; H1 chamber  
**Incoming state:** Guardian finger remains lifted; rest of body still
**Outgoing handoff:** Visor fully illuminated, guardian still seated. Clip 25 begins with same bright visor.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_24_A_LIGHT_IN_THE_DARK]

[SUBJECT]
Use the actual approved final-frame still from Clip 23 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian's lifted finger and motionless torso; visor still dark.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 24 — A LIGHT IN THE DARK]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G1 guardian; H1 chamber. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian's lifted finger and motionless torso; visor still dark.

[SCENE]
Guardian's lifted finger and motionless torso; visor still dark. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: A turquoise pulse travels beneath stone cracks in its hand, climbs the arm and reaches the helmet; visor ignites.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Single slow tilt following the pulse from hand to helmet; finish on bright cyan visor. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone creak, rising crystalline hum, one deep heartbeat. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Visor fully illuminated, guardian still seated. Clip 25 begins with same bright visor.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 25 — The Keeper Rises
**Duration:** 10 seconds exactly requested  
**References:** G2 guardian; E2 explorer  
**Incoming state:** Visor fully illuminated, guardian still seated
**Outgoing handoff:** Guardian upright facing explorer; staff grounded at its right side. Clip 26 begins same two-shot.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_25_THE_KEEPER_RISES]

[SUBJECT]
Use the actual approved final-frame still from Clip 24 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian sits with cyan visor glowing; explorer stands several metres away, lower in frame.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 25 — THE KEEPER RISES]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G2 guardian; E2 explorer. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian sits with cyan visor glowing; explorer stands several metres away, lower in frame.

[SCENE]
Guardian sits with cyan visor glowing; explorer stands several metres away, lower in frame. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Guardian plants staff on floor and slowly rises to full height; explorer remains still, looking up.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Low-angle medium-wide locked shot, both visible; finish with guardian upright and staff grounded. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone joints grind, bronze armour shifts, staff thud. GUARDIAN, deep resonant voice: “Who has awakened the keeper?” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian upright facing explorer; staff grounded at its right side. Clip 26 begins same two-shot.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 26 — The Wrong Accusation
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; G1 guardian  
**Incoming state:** Guardian upright facing explorer; staff grounded at its right side
**Outgoing handoff:** Explorer's open hand remains raised; guardian looks at compass. Clip 27 begins on same sightline.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_26_THE_WRONG_ACCUSATION]

[SUBJECT]
Use the actual approved final-frame still from Clip 25 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer faces the upright guardian; both hold their positions from Clip 25.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 26 — THE WRONG ACCUSATION]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; G1 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer faces the upright guardian; both hold their positions from Clip 25.

[SCENE]
Explorer faces the upright guardian; both hold their positions from Clip 25. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer raises one open hand defensively and steps backward; guardian tilts its helmet toward the compass.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium two-shot, gentle push toward explorer without crossing axis; end with compass visible between them. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Boot scrape, armour creak, soft compass pulse. EXPLORER: “I didn't mean to wake you.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer's open hand remains raised; guardian looks at compass. Clip 27 begins on same sightline.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 27 — The Staff Strikes Stone
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; G2 guardian  
**Incoming state:** Explorer's open hand remains raised; guardian looks at compass
**Outgoing handoff:** Dust ring expands toward explorer's boots; guardian remains between him and crack. Clip 28 starts with same dust ring.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_27_THE_STAFF_STRIKES_STONE]

[SUBJECT]
Use the actual approved final-frame still from Clip 26 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian's visor fixed on compass; explorer's hand raised, chamber floor between them.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 27 — THE STAFF STRIKES STONE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian's visor fixed on compass; explorer's hand raised, chamber floor between them.

[SCENE]
Guardian's visor fixed on compass; explorer's hand raised, chamber floor between them. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Guardian lifts staff and strikes the floor beside a spreading crack, not at the explorer; a ring of dust expands.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Low-angle medium-wide locked camera, both bodies visible; end with dust ring between them. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Heavy staff impact, stone tremor, falling grit. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Dust ring expands toward explorer's boots; guardian remains between him and crack. Clip 28 starts with same dust ring.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 28 — The Darkness Stirs
**Duration:** 10 seconds exactly requested  
**References:** G1 guardian; H1 chamber  
**Incoming state:** Dust ring expands toward explorer's boots; guardian remains between him and crack
**Outgoing handoff:** Guardian stands between shadow and explorer; shadow reaches toward guardian's feet. Clip 29 opens on same barrier.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_28_THE_DARKNESS_STIRS]

[SUBJECT]
Use the actual approved final-frame still from Clip 27 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
A narrow black crack glows across the chamber floor in front of guardian; turquoise pool behind.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 28 — THE DARKNESS STIRS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G1 guardian; H1 chamber. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. A narrow black crack glows across the chamber floor in front of guardian; turquoise pool behind.

[SCENE]
A narrow black crack glows across the chamber floor in front of guardian; turquoise pool behind. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: A thin shadow mist rises from the crack and reaches toward the pool; guardian steps between it and explorer.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous low tracking shot following the shadow along floor; end with guardian blocking its path. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Low smoky hiss, stone vibration, pool ripple. GUARDIAN: “Stay behind me.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian stands between shadow and explorer; shadow reaches toward guardian's feet. Clip 29 opens on same barrier.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 29 — The Guardian Protects
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; G2 guardian  
**Incoming state:** Guardian stands between shadow and explorer; shadow reaches toward guardian's feet
**Outgoing handoff:** Crack dims; guardian's staff remains extended. Clip 30 begins with same staff position.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_29_THE_GUARDIAN_PROTECTS]

[SUBJECT]
Use the actual approved final-frame still from Clip 28 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian stands as shield, explorer behind at screen-left, shadow mist at its feet.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 29 — THE GUARDIAN PROTECTS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian stands as shield, explorer behind at screen-left, shadow mist at its feet.

[SCENE]
Guardian stands as shield, explorer behind at screen-left, shadow mist at its feet. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Guardian sweeps staff sideways; a turquoise protective arc pushes the mist back into the crack.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium-wide locked shot, arc travels across frame; end with crack dimming. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Staff whoosh, magical shield resonance, shadow hiss recedes. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Crack dims; guardian's staff remains extended. Clip 30 begins with same staff position.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 30 — A Misunderstood Enemy
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; G1 guardian  
**Incoming state:** Crack dims; guardian's staff remains extended
**Outgoing handoff:** Explorer's hand fully lowered; guardian turns slightly toward him. Clip 31 begins same pose.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_30_A_MISUNDERSTOOD_ENEMY]

[SUBJECT]
Use the actual approved final-frame still from Clip 29 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
The protective arc fades; guardian remains between explorer and dark crack.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 30 — A MISUNDERSTOOD ENEMY]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; G1 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. The protective arc fades; guardian remains between explorer and dark crack.

[SCENE]
The protective arc fades; guardian remains between explorer and dark crack. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer lowers his defensive hand and looks from the sealed crack to the guardian; he takes one cautious step closer.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow push to explorer's face, guardian remains visible over shoulder; finish with his hand lowered. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Breathing settles, faint magical hum. EXPLORER: “You were protecting me.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer's hand fully lowered; guardian turns slightly toward him. Clip 31 begins same pose.
```

**EDIT MUSIC CUE:** Act III — low brass, bass pulses and restrained choir.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.


## ACT IV — THE TRUTH BENEATH THE SAND


### CLIP 31 — The Keeper's Vow
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; G1 guardian  
**Incoming state:** Explorer's hand fully lowered; guardian turns slightly toward him
**Outgoing handoff:** Guardian points toward a carved mural at screen-right. Clip 32 starts on same pointing direction.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_31_THE_KEEPER_S_VOW]

[SUBJECT]
Use the actual approved final-frame still from Clip 30 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands calmer, guardian faces him; staff lowered but still held.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 31 — THE KEEPER'S VOW]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; G1 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands calmer, guardian faces him; staff lowered but still held.

[SCENE]
Explorer stands calmer, guardian faces him; staff lowered but still held. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Guardian lowers staff completely and opens its free hand toward the chamber mural.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium two-shot, camera locked; end with guardian's open hand pointing to wall. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Armour settles, distant water. GUARDIAN: “I guard what remains of the Sun.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian points toward a carved mural at screen-right. Clip 32 starts on same pointing direction.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 32 — The Story in Stone
**Duration:** 10 seconds exactly requested  
**References:** H1 chamber mural; G1 guardian  
**Incoming state:** Guardian points toward a carved mural at screen-right
**Outgoing handoff:** Mural's sun and sealed dark symbol centred. Clip 33 opens on same carving.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_32_THE_STORY_IN_STONE]

[SUBJECT]
Use the actual approved final-frame still from Clip 31 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian's hand points toward the ancient mural; explorer stands at edge of frame.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 32 — THE STORY IN STONE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. H1 chamber mural; G1 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian's hand points toward the ancient mural; explorer stands at edge of frame.

[SCENE]
Guardian's hand points toward the ancient mural; explorer stands at edge of frame. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Camera glides along the carved relief showing a radiant sun above a sealed darkness beneath the desert; guardian's finger traces the seal.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous lateral close tracking shot across the mural; end on carved sun and dark seal together. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone fingertip scrape, low resonant hum. NARRATOR (edit): “Long before the dunes swallowed the city, the people sealed a living darkness beneath the Sun.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Mural's sun and sealed dark symbol centred. Clip 33 opens on same carving.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 33 — Before the Darkness
**Duration:** 10 seconds exactly requested  
**References:** H1 mural; C1 compass  
**Incoming state:** Mural's sun and sealed dark symbol centred
**Outgoing handoff:** Compass and sun symbol aligned; Clip 34 opens with guardian beside them.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_33_BEFORE_THE_DARKNESS]

[SUBJECT]
Use the actual approved final-frame still from Clip 32 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Carved sun and sealed darkness symbol fill frame; compass held just below the carving.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 33 — BEFORE THE DARKNESS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. H1 mural; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Carved sun and sealed darkness symbol fill frame; compass held just below the carving.

[SCENE]
Carved sun and sealed darkness symbol fill frame; compass held just below the carving. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The compass crystal pulses in rhythm with the sun carving; a faint turquoise line links the two.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked close-up, slow tilt from mural to compass; finish with both symbols aligned vertically. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Crystal resonance, low ancient choir texture for edit. GUARDIAN (offscreen): “The Sun was the lock. The compass was its key.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass and sun symbol aligned; Clip 34 opens with guardian beside them.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 34 — The Price of the Seal
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; G1 guardian  
**Incoming state:** Compass and sun symbol aligned; Clip 34 opens with guardian beside them.
**Outgoing handoff:** Explorer turns toward the dark crack. Clip 35 begins with same turn.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_34_THE_PRICE_OF_THE_SEAL]

[SUBJECT]
Use the actual approved final-frame still from Clip 33 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer faces guardian, compass held close to chest; guardian stands beside mural.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 34 — THE PRICE OF THE SEAL]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; G1 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer faces guardian, compass held close to chest; guardian stands beside mural.

[SCENE]
Explorer faces guardian, compass held close to chest; guardian stands beside mural. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer looks at the guardian, then at the compass; guardian places one hand over its own chest emblem.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium two-shot, slow push; finish with guardian's chest emblem and compass in same frame. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Soft armour resonance, crystal pulse. EXPLORER: “What happens if the seal breaks?” GUARDIAN: “The darkness reaches the living world.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer turns toward the dark crack. Clip 35 begins with same turn.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 35 — The Shadow Grows
**Duration:** 10 seconds exactly requested  
**References:** G1 guardian; H1 chamber  
**Incoming state:** Explorer turns toward the dark crack
**Outgoing handoff:** Shadow touches the engraved floor groove leading toward the altar. Clip 36 opens on same groove.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_35_THE_SHADOW_GROWS]

[SUBJECT]
Use the actual approved final-frame still from Clip 34 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian and explorer face the floor crack; turquoise pool and pillars visible.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 35 — THE SHADOW GROWS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G1 guardian; H1 chamber. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian and explorer face the floor crack; turquoise pool and pillars visible.

[SCENE]
Guardian and explorer face the floor crack; turquoise pool and pillars visible. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The black mist spreads wider across the stone and the pool water darkens at its edge; guardian steps forward.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Low wide locked shot, shadow movement visible across foreground; end with mist reaching a floor groove. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Water darkens and ripples, shadow hiss, distant rumble. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Shadow touches the engraved floor groove leading toward the altar. Clip 36 opens on same groove.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 36 — The Last Boundary
**Duration:** 10 seconds exactly requested  
**References:** G2 guardian; H1 chamber  
**Incoming state:** Shadow touches the engraved floor groove leading toward the altar
**Outgoing handoff:** Barrier flickers but holds; guardian looks toward corridor. Clip 37 begins on same gaze.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_36_THE_LAST_BOUNDARY]

[SUBJECT]
Use the actual approved final-frame still from Clip 35 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Shadow mist reaches the carved groove; guardian stands between it and the altar corridor.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 36 — THE LAST BOUNDARY]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G2 guardian; H1 chamber. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Shadow mist reaches the carved groove; guardian stands between it and the altar corridor.

[SCENE]
Shadow mist reaches the carved groove; guardian stands between it and the altar corridor. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Guardian plants staff across the groove; turquoise light forms a thin barrier and halts the mist temporarily.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Low medium shot, one restrained push-in; end with barrier visibly flickering. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Staff strike, energy crackle, deep stone rumble. GUARDIAN: “The boundary is failing.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Barrier flickers but holds; guardian looks toward corridor. Clip 37 begins on same gaze.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 37 — A Way to Restore It
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; G1 guardian  
**Incoming state:** Barrier flickers but holds; guardian looks toward corridor
**Outgoing handoff:** Both face corridor, explorer holds compass forward. Clip 38 begins from same direction.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_37_A_WAY_TO_RESTORE_IT]

[SUBJECT]
Use the actual approved final-frame still from Clip 36 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian's gaze points toward corridor; explorer stands beside him with compass.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 37 — A WAY TO RESTORE IT]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; G1 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian's gaze points toward corridor; explorer stands beside him with compass.

[SCENE]
Guardian's gaze points toward corridor; explorer stands beside him with compass. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer steps closer and raises the compass; guardian points toward the far altar chamber.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium two-shot, camera follows the pointing gesture without cutting; finish with corridor visible behind them. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Footstep, compass hum, distant falling stone. EXPLORER: “Tell me how to restore it.” GUARDIAN: “Return the key to the heart.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Both face corridor, explorer holds compass forward. Clip 38 begins from same direction.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 38 — The Path to the Heart
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; G2 guardian  
**Incoming state:** Both face corridor, explorer holds compass forward
**Outgoing handoff:** They stop before the fallen pillar, explorer at left and guardian at right. Clip 39 starts same arrangement.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_38_THE_PATH_TO_THE_HEART]

[SUBJECT]
Use the actual approved final-frame still from Clip 37 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer and guardian face the corridor; guardian slightly behind and taller.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 38 — THE PATH TO THE HEART]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer and guardian face the corridor; guardian slightly behind and taller.

[SCENE]
Explorer and guardian face the corridor; guardian slightly behind and taller. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: They begin walking together down the corridor, explorer leading with compass and guardian keeping pace.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous rear tracking shot, both remain visible; end at a fallen pillar blocking the way. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Two sets of footsteps, dust, low wind. NARRATOR (edit): “For the first time, the explorer was no longer alone.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
They stop before the fallen pillar, explorer at left and guardian at right. Clip 39 starts same arrangement.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 39 — The Obstacle
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; G2 guardian  
**Incoming state:** They stop before the fallen pillar, explorer at left and guardian at right
**Outgoing handoff:** Guardian braced under pillar; explorer crouches beside it. Clip 40 opens same pose.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_39_THE_OBSTACLE]

[SUBJECT]
Use the actual approved final-frame still from Clip 38 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Both stand before the fallen pillar, explorer left and guardian right.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 39 — THE OBSTACLE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Both stand before the fallen pillar, explorer left and guardian right.

[SCENE]
Both stand before the fallen pillar, explorer left and guardian right. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer tries to push the stone but it barely moves; guardian places both hands under its edge.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium-wide side view, fixed axis; end with guardian braced and explorer ready to help. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Hands on stone, scrape, effortful breath. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian braced under pillar; explorer crouches beside it. Clip 40 opens same pose.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 40 — Stronger Together
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; G2 guardian  
**Incoming state:** Guardian braced under pillar; explorer crouches beside it
**Outgoing handoff:** Pillar rests aside; narrow passage open, both face through it. Clip 41 begins at same gap.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_40_STRONGER_TOGETHER]

[SUBJECT]
Use the actual approved final-frame still from Clip 39 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian braces beneath pillar; explorer crouches at its side.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 40 — STRONGER TOGETHER]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian braces beneath pillar; explorer crouches at its side.

[SCENE]
Guardian braces beneath pillar; explorer crouches at its side. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: They push together; the pillar lifts enough for a narrow passage; dust falls as they move it aside.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous lateral medium-wide shot; end with clear gap and both still pushing. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone grinding, effort, falling dust, shared grunt. EXPLORER: “Together!” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Pillar rests aside; narrow passage open, both face through it. Clip 41 begins at same gap.
```

**EDIT MUSIC CUE:** Act IV — revelation, warm strings under unresolved tension.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.


## ACT V — THE HEART OF THE TEMPLE


### CLIP 41 — The Flooded Passage
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; G2 guardian  
**Incoming state:** Pillar rests aside; narrow passage open, both face through it
**Outgoing handoff:** Explorer stops over a submerged sun engraving; guardian behind him. Clip 42 opens same view.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_41_THE_FLOODED_PASSAGE]

[SUBJECT]
Use the actual approved final-frame still from Clip 40 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer and guardian stand at narrow passage, facing into a shallow flooded corridor.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 41 — THE FLOODED PASSAGE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer and guardian stand at narrow passage, facing into a shallow flooded corridor.

[SCENE]
Explorer and guardian stand at narrow passage, facing into a shallow flooded corridor. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer steps into ankle-deep water; guardian follows carefully, keeping staff upright.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Rear tracking shot along corridor at water level; end as explorer reaches a submerged floor symbol. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Water splashes, echoing steps, low current. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer stops over a submerged sun engraving; guardian behind him. Clip 42 opens same view.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 42 — The Water Remembers
**Duration:** 10 seconds exactly requested  
**References:** C1 compass; M1/altar symbol  
**Incoming state:** Explorer stops over a submerged sun engraving; guardian behind him
**Outgoing handoff:** Revealed engraved path leads toward frame top. Clip 43 starts on same path.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_42_THE_WATER_REMEMBERS]

[SUBJECT]
Use the actual approved final-frame still from Clip 41 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer's hand holds compass above a submerged sun engraving; guardian blurred behind.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 42 — THE WATER REMEMBERS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. C1 compass; M1/altar symbol. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer's hand holds compass above a submerged sun engraving; guardian blurred behind.

[SCENE]
Explorer's hand holds compass above a submerged sun engraving; guardian blurred behind. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Compass crystal pulses; ripples travel outward and reveal a second engraved path beneath the water.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked overhead close shot, end with the newly revealed path pointing forward. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Water ripple, crystal hum, soft stone chime. NARRATOR (edit): “The compass did more than point north. It remembered the way.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Revealed engraved path leads toward frame top. Clip 43 starts on same path.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 43 — The Guardian Holds the Arch
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; G2 guardian  
**Incoming state:** Revealed engraved path leads toward frame top
**Outgoing handoff:** Explorer reaches far side and turns back; guardian still braced. Clip 44 opens on same positions.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_43_THE_GUARDIAN_HOLDS_THE_ARCH]

[SUBJECT]
Use the actual approved final-frame still from Clip 42 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer follows the revealed submerged path; guardian stands beneath a cracked stone arch behind him.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 43 — THE GUARDIAN HOLDS THE ARCH]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer follows the revealed submerged path; guardian stands beneath a cracked stone arch behind him.

[SCENE]
Explorer follows the revealed submerged path; guardian stands beneath a cracked stone arch behind him. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The arch begins to fall; guardian braces it with one arm while explorer passes underneath.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous side tracking shot, no cut; end with explorer safely beyond arch and guardian still holding it. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone crack, heavy strain, water splashes. GUARDIAN: “Go. I will hold it.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer reaches far side and turns back; guardian still braced. Clip 44 opens on same positions.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 44 — The Fading Compass
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; C1 compass  
**Incoming state:** Explorer reaches far side and turns back; guardian still braced
**Outgoing handoff:** Explorer holds dim compass at chest; Clip 45 starts with same grip. The arch is behind him.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_44_THE_FADING_COMPASS]

[SUBJECT]
Use the actual approved final-frame still from Clip 43 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands beyond arch, turns back; compass in right hand; guardian holds arch in background.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 44 — THE FADING COMPASS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands beyond arch, turns back; compass in right hand; guardian holds arch in background.

[SCENE]
Explorer stands beyond arch, turns back; compass in right hand; guardian holds arch in background. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Compass glow fades almost completely; explorer looks down and grips it more firmly.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow push from compass to explorer's worried face; end with crystal nearly dark. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Water drips, weak crystal tick, stone strain. EXPLORER: “It's losing its light.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer holds dim compass at chest; Clip 45 starts with same grip. The arch is behind him.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 45 — The Heart Chamber
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; A1 altar  
**Incoming state:** Explorer holds dim compass at chest; Clip 45 starts with same grip. The arch is behind him.
**Outgoing handoff:** Explorer stops directly before cracked altar; compass in right hand. Clip 46 opens same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_45_THE_HEART_CHAMBER]

[SUBJECT]
Use the actual approved final-frame still from Clip 44 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer emerges into the heart chamber; large circular altar with central socket visible ahead.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 45 — THE HEART CHAMBER]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer emerges into the heart chamber; large circular altar with central socket visible ahead.

[SCENE]
Explorer emerges into the heart chamber; large circular altar with central socket visible ahead. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He walks toward the altar and discovers a deep crack running through its centre.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow forward tracking shot, altar grows in frame; end with cracked socket centred. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Echoing footsteps, low chamber wind, stone vibration. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer stops directly before cracked altar; compass in right hand. Clip 46 opens same.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 46 — A Broken Lock
**Duration:** 10 seconds exactly requested  
**References:** A1 altar; C1 compass  
**Incoming state:** Explorer stops directly before cracked altar; compass in right hand
**Outgoing handoff:** Compass held just above socket; misaligned rings visible. Clip 47 begins same overhead composition.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_46_A_BROKEN_LOCK]

[SUBJECT]
Use the actual approved final-frame still from Clip 45 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Cracked circular altar socket centred; exact compass held above it by explorer's hand.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 46 — A BROKEN LOCK]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. A1 altar; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Cracked circular altar socket centred; exact compass held above it by explorer's hand.

[SCENE]
Cracked circular altar socket centred; exact compass held above it by explorer's hand. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer tests the compass against the socket; it will not seat because the engraved rings are misaligned.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked overhead close-up, show clear mismatch; end with compass lifted slightly. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Metal taps stone, weak crystal pulse. EXPLORER: “The lock is broken.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass held just above socket; misaligned rings visible. Clip 47 begins same overhead composition.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 47 — The Guardian's Last Strength
**Duration:** 10 seconds exactly requested  
**References:** G2 guardian; A1 altar  
**Incoming state:** Compass held just above socket; misaligned rings visible
**Outgoing handoff:** Guardian holds staff against altar; explorer studies the rings. Clip 48 opens same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_47_THE_GUARDIAN_S_LAST_STRENGTH]

[SUBJECT]
Use the actual approved final-frame still from Clip 46 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian enters the heart chamber and stands beside the cracked altar; explorer holds compass above socket.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 47 — THE GUARDIAN'S LAST STRENGTH]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G2 guardian; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian enters the heart chamber and stands beside the cracked altar; explorer holds compass above socket.

[SCENE]
Guardian enters the heart chamber and stands beside the cracked altar; explorer holds compass above socket. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Guardian plants crystal staff beside altar; turquoise energy stabilizes the cracked stone for a few seconds.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium-wide two-shot, camera fixed; end with stable glowing rings and guardian visibly straining. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Staff resonance, stone vibration, energy crackle. GUARDIAN: “I can hold it only a little longer.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian holds staff against altar; explorer studies the rings. Clip 48 opens same.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 48 — Align the Sun
**Duration:** 10 seconds exactly requested  
**References:** C1 compass; A1 altar  
**Incoming state:** Guardian holds staff against altar; explorer studies the rings
**Outgoing handoff:** Compass and altar symbols aligned; compass still above socket. Clip 49 starts exact same alignment.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_48_ALIGN_THE_SUN]

[SUBJECT]
Use the actual approved final-frame still from Clip 47 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
The altar rings glow under guardian's staff; explorer holds exact compass above central socket.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 48 — ALIGN THE SUN]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. C1 compass; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. The altar rings glow under guardian's staff; explorer holds exact compass above central socket.

[SCENE]
The altar rings glow under guardian's staff; explorer holds exact compass above central socket. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer rotates compass until its engraved sun aligns with the altar's sun mark; crystal brightens slightly.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Overhead close shot, no camera move; end with symbols aligned precisely. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Metal rotation, crystal hum rises. NARRATOR (edit): “The answer was not force. It was understanding the design.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass and altar symbols aligned; compass still above socket. Clip 49 starts exact same alignment.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 49 — The Darkness Breaks Through
**Duration:** 10 seconds exactly requested  
**References:** G2 guardian; A1 altar  
**Incoming state:** Compass and altar symbols aligned; compass still above socket
**Outgoing handoff:** Guardian holds barrier at screen-left; explorer at altar screen-right. Clip 50 opens same arrangement.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_49_THE_DARKNESS_BREAKS_THROUGH]

[SUBJECT]
Use the actual approved final-frame still from Clip 48 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian braces staff beside altar; aligned compass hovers above socket; shadow at chamber edge.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 49 — THE DARKNESS BREAKS THROUGH]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G2 guardian; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian braces staff beside altar; aligned compass hovers above socket; shadow at chamber edge.

[SCENE]
Guardian braces staff beside altar; aligned compass hovers above socket; shadow at chamber edge. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The shadow surges into the chamber and reaches toward the altar; guardian turns and blocks it with a turquoise staff arc.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous medium-wide shot, no axis crossing; end with guardian holding barrier and explorer protected behind. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Shadow roar, staff crackle, stone impact. GUARDIAN: “Now! Before it reaches the key!” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian holds barrier at screen-left; explorer at altar screen-right. Clip 50 opens same arrangement.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 50 — The Choice to Stay
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; G1 guardian  
**Incoming state:** Guardian holds barrier at screen-left; explorer at altar screen-right
**Outgoing handoff:** Explorer's hand holds compass over socket; eyes fixed on it. Clip 51 opens same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_50_THE_CHOICE_TO_STAY]

[SUBJECT]
Use the actual approved final-frame still from Clip 49 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian holds barrier; explorer stands beside altar with compass in hand, escape corridor visible behind.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 50 — THE CHOICE TO STAY]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; G1 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian holds barrier; explorer stands beside altar with compass in hand, escape corridor visible behind.

[SCENE]
Guardian holds barrier; explorer stands beside altar with compass in hand, escape corridor visible behind. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer glances toward the escape corridor, then turns back to the altar and steps forward rather than fleeing.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow push to explorer's face and hand; finish with compass directly above socket. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Barrier strain, footsteps stop, compass pulse strengthens. EXPLORER: “I started this. I will finish it.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Explorer's hand holds compass over socket; eyes fixed on it. Clip 51 opens same.
```

**EDIT MUSIC CUE:** Act V — determined rhythmic pulse, rising strings and heroic brass.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.


## ACT VI — THE LOST SUN RESTORED


### CLIP 51 — The Key Returns
**Duration:** 10 seconds exactly requested  
**References:** C1 compass; A1 altar  
**Incoming state:** Explorer's hand holds compass over socket; eyes fixed on it
**Outgoing handoff:** Compass seated flush, crystal dark for a beat. Clip 52 opens on same frame.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_51_THE_KEY_RETURNS]

[SUBJECT]
Use the actual approved final-frame still from Clip 50 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer's hand holds exact compass directly above the aligned central socket; guardian's barrier visible behind.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 51 — THE KEY RETURNS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. C1 compass; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer's hand holds exact compass directly above the aligned central socket; guardian's barrier visible behind.

[SCENE]
Explorer's hand holds exact compass directly above the aligned central socket; guardian's barrier visible behind. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He lowers the compass into the socket and presses until the casing locks flush.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked overhead close-up, exact placement visible; end with crystal centred and dark for one beat. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Metal seats with deep click, chamber rumble. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Compass seated flush, crystal dark for a beat. Clip 52 opens on same frame.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 52 — The First Light
**Duration:** 10 seconds exactly requested  
**References:** C1 compass; A1 altar  
**Incoming state:** Compass seated flush, crystal dark for a beat
**Outgoing handoff:** Innermost ring glowing turquoise; next ring dark. Clip 53 starts same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_52_THE_FIRST_LIGHT]

[SUBJECT]
Use the actual approved final-frame still from Clip 51 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Compass seated flush in altar, crystal dark; engraved rings still.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 52 — THE FIRST LIGHT]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. C1 compass; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Compass seated flush in altar, crystal dark; engraved rings still.

[SCENE]
Compass seated flush in altar, crystal dark; engraved rings still. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: A tiny turquoise spark appears in the crystal and travels into the innermost ring.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow controlled push toward crystal, end with first ring glowing. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Tiny ignition, crystal hum, low stone pulse. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Innermost ring glowing turquoise; next ring dark. Clip 53 starts same.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 53 — The Rings Turn
**Duration:** 10 seconds exactly requested  
**References:** A1 altar; C1 compass  
**Incoming state:** Innermost ring glowing turquoise; next ring dark
**Outgoing handoff:** Half the rings glow and rotate; compass remains fixed. Clip 54 opens same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_53_THE_RINGS_TURN]

[SUBJECT]
Use the actual approved final-frame still from Clip 52 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
First ring glows turquoise; compass remains locked in centre.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 53 — THE RINGS TURN]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. A1 altar; C1 compass. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. First ring glows turquoise; compass remains locked in centre.

[SCENE]
First ring glows turquoise; compass remains locked in centre. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The first ring rotates, then the second begins moving; light travels outward in a precise sequence.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Overhead locked camera, no angle change; finish with half the rings illuminated. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone gears turning, layered resonant pulses. NARRATOR (edit): “One by one, the ancient circles remembered the light.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Half the rings glow and rotate; compass remains fixed. Clip 54 opens same.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 54 — The Sun Remembers
**Duration:** 10 seconds exactly requested  
**References:** A1 altar; G2 guardian  
**Incoming state:** Half the rings glow and rotate; compass remains fixed
**Outgoing handoff:** Golden beam rises vertically; guardian remains braced. Clip 55 begins same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_54_THE_SUN_REMEMBERS]

[SUBJECT]
Use the actual approved final-frame still from Clip 53 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Half the altar rings glow; guardian holds barrier in background.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 54 — THE SUN REMEMBERS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. A1 altar; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Half the altar rings glow; guardian holds barrier in background.

[SCENE]
Half the altar rings glow; guardian holds barrier in background. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Golden light begins mixing with turquoise; guardian's visor brightens as the energy reaches its staff.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow pull back to include altar and guardian; end with golden beam rising from centre. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Rising crystalline resonance, barrier crackle. No dialogue. Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Golden beam rises vertically; guardian remains braced. Clip 55 begins same.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 55 — The Darkness Resists
**Duration:** 10 seconds exactly requested  
**References:** G2 guardian; A1 altar  
**Incoming state:** Golden beam rises vertically; guardian remains braced
**Outgoing handoff:** Guardian drops to one knee, staff still braced; beam continues. Clip 56 opens same pose.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_55_THE_DARKNESS_RESISTS]

[SUBJECT]
Use the actual approved final-frame still from Clip 54 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Golden beam rises; shadow presses against guardian's barrier at edge of frame.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 55 — THE DARKNESS RESISTS]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G2 guardian; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Golden beam rises; shadow presses against guardian's barrier at edge of frame.

[SCENE]
Golden beam rises; shadow presses against guardian's barrier at edge of frame. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Shadow surges once more, pushing guardian backward; guardian plants both feet and holds the staff steady.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium-wide locked shot, keep altar and guardian visible; end with guardian nearly kneeling but barrier intact. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Shadow roar, staff strain, deep impact. GUARDIAN: “Hold the light!” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian drops to one knee, staff still braced; beam continues. Clip 56 opens same pose.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 56 — The Guardian's Sacrifice
**Duration:** 10 seconds exactly requested  
**References:** G1 guardian; A1 altar  
**Incoming state:** Guardian drops to one knee, staff still braced; beam continues
**Outgoing handoff:** Guardian's staff crystal burns bright; visor dimmer. Clip 57 opens same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_56_THE_GUARDIAN_S_SACRIFICE]

[SUBJECT]
Use the actual approved final-frame still from Clip 55 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian kneels, staff braced; golden beam continues from altar.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 56 — THE GUARDIAN'S SACRIFICE]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G1 guardian; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian kneels, staff braced; golden beam continues from altar.

[SCENE]
Guardian kneels, staff braced; golden beam continues from altar. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: The guardian transfers the last of its turquoise energy through the staff; visor dims slightly as the barrier strengthens.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Slow push toward guardian's visor and staff contact; end with staff crystal glowing intensely. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Deep energy transfer, armour creak, barrier stabilizes. GUARDIAN, strained: “The light must live.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian's staff crystal burns bright; visor dimmer. Clip 57 opens same.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 57 — The Final Turn
**Duration:** 10 seconds exactly requested  
**References:** E1 explorer; A1 altar  
**Incoming state:** Guardian's staff crystal burns bright; visor dimmer
**Outgoing handoff:** Final sun engraving aligned, all rings poised; Clip 58 opens same.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_57_THE_FINAL_TURN]

[SUBJECT]
Use the actual approved final-frame still from Clip 56 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer stands at altar beside rotating rings; compass locked in centre; guardian holds barrier behind.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 57 — THE FINAL TURN]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E1 explorer; A1 altar. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer stands at altar beside rotating rings; compass locked in centre; guardian holds barrier behind.

[SCENE]
Explorer stands at altar beside rotating rings; compass locked in centre; guardian holds barrier behind. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Explorer grips outer ring with both hands and turns it until the final sun engraving aligns; light surges.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Locked medium close shot, hands and face visible; end on final symbol aligned. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Stone ring grinds, effortful breath, final mechanical click. EXPLORER: “Come on… align!” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Final sun engraving aligned, all rings poised; Clip 58 opens same.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 58 — The Lost Sun Restored
**Duration:** 10 seconds exactly requested  
**References:** A1 altar; G2 guardian  
**Incoming state:** Final sun engraving aligned, all rings poised; Clip 58 opens same.
**Outgoing handoff:** Chamber now peaceful, altar glowing steadily; guardian lowers staff. Clip 59 opens from same golden light.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_58_THE_LOST_SUN_RESTORED]

[SUBJECT]
Use the actual approved final-frame still from Clip 57 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
All altar rings align; compass fixed in centre; guardian's barrier still raised.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 58 — THE LOST SUN RESTORED]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. A1 altar; G2 guardian. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. All altar rings align; compass fixed in centre; guardian's barrier still raised.

[SCENE]
All altar rings align; compass fixed in centre; guardian's barrier still raised. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: A brilliant golden wave expands from the altar, seals the floor crack and drives the shadow into the sealed centre; the chamber stabilizes.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous slow pull back as light fills frame; end with shadow gone and altar glowing steadily. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Powerful light surge, shadow hiss collapses, stone settles, water brightens. NARRATOR (edit): “The darkness was sealed again. The Lost Sun had returned.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Chamber now peaceful, altar glowing steadily; guardian lowers staff. Clip 59 opens from same golden light.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 59 — The Keeper at Rest
**Duration:** 10 seconds exactly requested  
**References:** G2 guardian; E2 explorer  
**Incoming state:** Chamber now peaceful, altar glowing steadily; guardian lowers staff
**Outgoing handoff:** Guardian remains still; explorer turns toward the stairway. Clip 60 opens on that turn.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_59_THE_KEEPER_AT_REST]

[SUBJECT]
Use the actual approved final-frame still from Clip 58 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Guardian stands beside restored altar, staff lowered; explorer faces it, golden light fills chamber.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 59 — THE KEEPER AT REST]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. G2 guardian; E2 explorer. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Guardian stands beside restored altar, staff lowered; explorer faces it, golden light fills chamber.

[SCENE]
Guardian stands beside restored altar, staff lowered; explorer faces it, golden light fills chamber. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: Guardian's visor softens; it bows its head to the explorer and returns to a still, peaceful stance beside the altar.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
Medium two-shot, slow gentle push; end with guardian motionless and explorer looking at it. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Armour settles, soft crystal chime, calm water. GUARDIAN: “You have restored the light.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Guardian remains still; explorer turns toward the stairway. Clip 60 opens on that turn.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.

### CLIP 60 — A New Dawn
**Duration:** 10 seconds exactly requested  
**References:** E2 explorer; T1 temple exterior  
**Incoming state:** Guardian remains still; explorer turns toward the stairway
**Outgoing handoff:** Final frame: explorer small against sunrise, temple and calm desert visible; hold for title added in editing.

**IMAGE PROMPT — left field**
```text
[IMAGE: LOSTSUN_CLIP_60_A_NEW_DAWN]

[SUBJECT]
Use the actual approved final-frame still from Clip 59 as this clip's exact opening keyframe, unchanged. Preserve every visible subject, pose, hand/prop contact, screen position, framing, camera axis, lighting and background exactly. Do not invent or recompose the opening image.

[FRAMING AND POSITION]
Create the exact opening keyframe for this clip, not a poster or a collage. Match the previous approved clip's final frame where applicable. Preserve the stated subject count, screen position, facing, pose, prop ownership and location geography.

[BACKGROUND]
Explorer exits the same temple into golden sunrise; temple behind, desert peaceful; compass held safely at chest.

[LIGHT AND STYLE]
Photorealistic cinematic archaeological fantasy; warm desert gold and restrained turquoise supernatural light; realistic sandstone, bronze, fabric and skin; landscape 16:9 composition.

[NEGATIVES]
No extra people, no duplicate explorer or guardian, no alternate compass, no costume changes, no distorted hands, no new weapons, no text, no subtitles, no logos, no watermark, no unexplained location change.
```

**VIDEO AND AUDIO PROMPT — right field**
```text
[CLIP 60 — A NEW DAWN]

[REFERENCE USE]
Use the supplied opening image as the exact first frame. E2 explorer; T1 temple exterior. The opening image controls pose, screen position, camera axis, location and prop state.

[IDENTITY / CONTINUITY]
Use the approved explorer and guardian identities exactly wherever present. Use the original approved Sun Compass only. Preserve faces, costume, scale, armour, visor, staff, prop ownership and screen direction. Explorer exits the same temple into golden sunrise; temple behind, desert peaceful; compass held safely at chest.

[SCENE]
Explorer exits the same temple into golden sunrise; temple behind, desert peaceful; compass held safely at chest. Keep the established location geography and lighting; do not teleport, redesign or add characters.

[ACTION 0–10s]
0–3s: Hold the exact opening composition for a brief beat; make only the small preparatory movement needed for the main action.
3–7s: He pauses, looks toward the sunrise, then walks forward along the sand; scarf moves gently in morning wind.
7–10s: Complete the action, stop all major movement, and hold the exact outgoing pose for the final frame. No unrelated event or new character enters.

[CAMERA]
One continuous rear three-quarter pull-back, ending wide with explorer walking toward the bright horizon and temple behind. One continuous shot; no unmotivated cut, no axis crossing, no sudden zoom, no camera teleport. Keep important faces and props inside the landscape safe area.

[LIGHT AND IMAGE]
Maintain the same cinematic photorealistic archaeological fantasy style, motivated light direction, warm sandstone palette and controlled turquoise effects. Keep exposure and colour stable through the clip.

[PRODUCTION SOUND 0–10s]
Soft desert wind, calm footsteps, one final crystal chime. NARRATOR (edit): “Courage is not the absence of fear. It is choosing to protect what matters, even when the path is unknown.” Use clean, intelligible speech only where a line is specified; otherwise no dialogue. Add only sound effects tied to visible actions. Do not generate a new music track; continuous score will be added in editing.

[NEGATIVES]
No new characters, no duplicate bodies, no face drift, no costume/armour/prop redesign, no compass substitution, no extra limbs, no broken hands, no disappearing props, no reversed screen direction, no sudden scene change, no unintended text, no subtitles, no logos, no watermark.

[FINAL FRAME / NEXT CLIP HANDOFF]
Final frame: explorer small against sunrise, temple and calm desert visible; hold for title added in editing.
```

**EDIT MUSIC CUE:** Act VI — full orchestral climax, then warm emotional resolution.

**Review gate:** Do not approve until the generated clip is checked against the exact opening and outgoing handoff, identity, action, duration, sound and actual export metadata.


---

## 5. Complete continuity ledger

| Clip | Incoming frame must show | Final frame must show | Handoff to |
|---|---|---|---|
| 01 | Explorer alone, back three-quarter, walking screen-right along a high ochre dune; distant half-buried black obelisk on horizon. | Explorer stopped, gaze fixed on the glint; camera and horizon locked for Clip 02. | Clip 02 |
| 02 | Explorer kneels at the glint in the same dune; his right hand reaches toward the sand, obelisk remains distant behind him. | The revealed sun engraving fills centre frame; explorer’s right hand rests at lower-left. Clip 03 starts on this exact layout. | Clip 03 |
| 03 | The circular sun engraving remains centred; explorer’s face appears above it, studying the mark. | His gaze drops toward his satchel; glowing mark remains in lower frame. Clip 04 begins as he reaches into the satchel. | Clip 04 |
| 04 | Explorer opens his worn leather satchel; the original golden Sun Compass rests inside, crystal unlit. | Compass held at chest height, crystal facing camera; Clip 05 opens on same hold. | Clip 05 |
| 05 | Explorer holds the compass at chest height, same grip and orientation as Clip 04. | Needle fixed east; compass remains level in his hands. Clip 06 begins with the explorer turning toward that direction. | Clip 06 |
| 06 | Explorer stands on the same dune, facing east; compass held low in his left hand. | Temple fills the horizon; explorer remains at lower centre, still facing it. Clip 07 opens on same vista. | Clip 07 |
| 07 | Explorer stands in foreground facing temple; compass in his left hand; wind moves scarf. | Explorer shields compass, eyes fixed on the darkening temple. Clip 08 starts with same pose and storm direction. | Clip 08 |
| 08 | Explorer braces on the dune with compass protected in both hands; temple remains ahead through blowing sand. | He faces the rock overhang, compass secured against chest. Clip 09 opens with overhang at same screen position. | Clip 09 |
| 09 | Explorer faces the rock overhang, compass held to chest; sandstorm blows from screen-right. | Explorer looks down at compass; storm remains visible through opening. Clip 10 starts on same seated pose. | Clip 10 |
| 10 | Explorer sits beneath overhang, looking down at compass; storm still moves beyond entrance. | He stands facing the shelter exit with compass in right hand; Clip 11 begins as he steps out. | Clip 11 |
| 11 | Explorer stands at shelter exit, compass in right hand; storm has passed and temple is visible again. | Explorer walks screen-right toward temple; footprints lead from lower frame. Clip 12 continues the same direction. | Clip 12 |
| 12 | Explorer walks screen-right across open sand toward the same temple; its monumental doorway is now larger. | Explorer's right boot rests on first stone step, facing upward toward doorway. Clip 13 opens on same foot placement. | Clip 13 |
| 13 | Explorer stands at base of temple steps, right boot on first step, looking up at closed entrance. | Compass aligned visually beneath the lintel symbol; Clip 14 opens on same alignment. | Clip 14 |
| 14 | Compass raised beneath the temple lintel symbol; explorer's face visible in three-quarter profile. | His palm remains on the door; turquoise line glows beneath it. Clip 15 starts with same hand contact. | Clip 15 |
| 15 | Explorer's palm rests on the door; compass glows faintly in his other hand. | Compass crystal points toward a floor engraving at his feet. Clip 16 begins on this downward direction. | Clip 16 |
| 16 | Explorer looks down at a circular floor engraving just inside threshold; compass aimed toward it. | The central socket is fully visible; explorer's hands frame it. Clip 17 opens on same overhead layout. | Clip 17 |
| 17 | The circular socket is centred; exact compass lies beside explorer's right hand. | Compass seated flush, crystal centred. Clip 18 opens with same top-down composition. | Clip 18 |
| 18 | Compass seated flush in socket; rings still. | Door has opened a narrow dark gap; compass remains fixed in mechanism. Clip 19 opens on same gap. | Clip 19 |
| 19 | The temple door stands partly open; explorer at threshold, compass now retrieved and in right hand. | Explorer inside, facing a long dark corridor; doorway behind him. Clip 20 starts from same corridor axis. | Clip 20 |
| 20 | Explorer stands just inside corridor, doorway behind; corridor stretches forward. | Explorer stops at stairwell edge and looks down. Clip 21 begins with same position. | Clip 21 |
| 21 | Explorer stands at top of descending stairs, looking down into blue-green darkness. | Explorer reaches chamber floor, facing a vast underground room. Clip 22 opens in same orientation. | Clip 22 |
| 22 | Explorer stands at bottom of stairs, chamber ahead; turquoise pool and distant throne visible. | Explorer stops facing the throne; pool at screen-left. Clip 23 starts on same composition. | Clip 23 |
| 23 | The same throne is centred in the chamber; approved guardian sits completely motionless, staff beside its body. | Guardian finger remains lifted; rest of body still. Clip 24 opens on same hand. | Clip 24 |
| 24 | Guardian's lifted finger and motionless torso; visor still dark. | Visor fully illuminated, guardian still seated. Clip 25 begins with same bright visor. | Clip 25 |
| 25 | Guardian sits with cyan visor glowing; explorer stands several metres away, lower in frame. | Guardian upright facing explorer; staff grounded at its right side. Clip 26 begins same two-shot. | Clip 26 |
| 26 | Explorer faces the upright guardian; both hold their positions from Clip 25. | Explorer's open hand remains raised; guardian looks at compass. Clip 27 begins on same sightline. | Clip 27 |
| 27 | Guardian's visor fixed on compass; explorer's hand raised, chamber floor between them. | Dust ring expands toward explorer's boots; guardian remains between him and crack. Clip 28 starts with same dust ring. | Clip 28 |
| 28 | A narrow black crack glows across the chamber floor in front of guardian; turquoise pool behind. | Guardian stands between shadow and explorer; shadow reaches toward guardian's feet. Clip 29 opens on same barrier. | Clip 29 |
| 29 | Guardian stands as shield, explorer behind at screen-left, shadow mist at its feet. | Crack dims; guardian's staff remains extended. Clip 30 begins with same staff position. | Clip 30 |
| 30 | The protective arc fades; guardian remains between explorer and dark crack. | Explorer's hand fully lowered; guardian turns slightly toward him. Clip 31 begins same pose. | Clip 31 |
| 31 | Explorer stands calmer, guardian faces him; staff lowered but still held. | Guardian points toward a carved mural at screen-right. Clip 32 starts on same pointing direction. | Clip 32 |
| 32 | Guardian's hand points toward the ancient mural; explorer stands at edge of frame. | Mural's sun and sealed dark symbol centred. Clip 33 opens on same carving. | Clip 33 |
| 33 | Carved sun and sealed darkness symbol fill frame; compass held just below the carving. | Compass and sun symbol aligned; Clip 34 opens with guardian beside them. | Clip 34 |
| 34 | Explorer faces guardian, compass held close to chest; guardian stands beside mural. | Explorer turns toward the dark crack. Clip 35 begins with same turn. | Clip 35 |
| 35 | Guardian and explorer face the floor crack; turquoise pool and pillars visible. | Shadow touches the engraved floor groove leading toward the altar. Clip 36 opens on same groove. | Clip 36 |
| 36 | Shadow mist reaches the carved groove; guardian stands between it and the altar corridor. | Barrier flickers but holds; guardian looks toward corridor. Clip 37 begins on same gaze. | Clip 37 |
| 37 | Guardian's gaze points toward corridor; explorer stands beside him with compass. | Both face corridor, explorer holds compass forward. Clip 38 begins from same direction. | Clip 38 |
| 38 | Explorer and guardian face the corridor; guardian slightly behind and taller. | They stop before the fallen pillar, explorer at left and guardian at right. Clip 39 starts same arrangement. | Clip 39 |
| 39 | Both stand before the fallen pillar, explorer left and guardian right. | Guardian braced under pillar; explorer crouches beside it. Clip 40 opens same pose. | Clip 40 |
| 40 | Guardian braces beneath pillar; explorer crouches at its side. | Pillar rests aside; narrow passage open, both face through it. Clip 41 begins at same gap. | Clip 41 |
| 41 | Explorer and guardian stand at narrow passage, facing into a shallow flooded corridor. | Explorer stops over a submerged sun engraving; guardian behind him. Clip 42 opens same view. | Clip 42 |
| 42 | Explorer's hand holds compass above a submerged sun engraving; guardian blurred behind. | Revealed engraved path leads toward frame top. Clip 43 starts on same path. | Clip 43 |
| 43 | Explorer follows the revealed submerged path; guardian stands beneath a cracked stone arch behind him. | Explorer reaches far side and turns back; guardian still braced. Clip 44 opens on same positions. | Clip 44 |
| 44 | Explorer stands beyond arch, turns back; compass in right hand; guardian holds arch in background. | Explorer holds dim compass at chest; Clip 45 starts with same grip. The arch is behind him. | Clip 45 |
| 45 | Explorer emerges into the heart chamber; large circular altar with central socket visible ahead. | Explorer stops directly before cracked altar; compass in right hand. Clip 46 opens same. | Clip 46 |
| 46 | Cracked circular altar socket centred; exact compass held above it by explorer's hand. | Compass held just above socket; misaligned rings visible. Clip 47 begins same overhead composition. | Clip 47 |
| 47 | Guardian enters the heart chamber and stands beside the cracked altar; explorer holds compass above socket. | Guardian holds staff against altar; explorer studies the rings. Clip 48 opens same. | Clip 48 |
| 48 | The altar rings glow under guardian's staff; explorer holds exact compass above central socket. | Compass and altar symbols aligned; compass still above socket. Clip 49 starts exact same alignment. | Clip 49 |
| 49 | Guardian braces staff beside altar; aligned compass hovers above socket; shadow at chamber edge. | Guardian holds barrier at screen-left; explorer at altar screen-right. Clip 50 opens same arrangement. | Clip 50 |
| 50 | Guardian holds barrier; explorer stands beside altar with compass in hand, escape corridor visible behind. | Explorer's hand holds compass over socket; eyes fixed on it. Clip 51 opens same. | Clip 51 |
| 51 | Explorer's hand holds exact compass directly above the aligned central socket; guardian's barrier visible behind. | Compass seated flush, crystal dark for a beat. Clip 52 opens on same frame. | Clip 52 |
| 52 | Compass seated flush in altar, crystal dark; engraved rings still. | Innermost ring glowing turquoise; next ring dark. Clip 53 starts same. | Clip 53 |
| 53 | First ring glows turquoise; compass remains locked in centre. | Half the rings glow and rotate; compass remains fixed. Clip 54 opens same. | Clip 54 |
| 54 | Half the altar rings glow; guardian holds barrier in background. | Golden beam rises vertically; guardian remains braced. Clip 55 begins same. | Clip 55 |
| 55 | Golden beam rises; shadow presses against guardian's barrier at edge of frame. | Guardian drops to one knee, staff still braced; beam continues. Clip 56 opens same pose. | Clip 56 |
| 56 | Guardian kneels, staff braced; golden beam continues from altar. | Guardian's staff crystal burns bright; visor dimmer. Clip 57 opens same. | Clip 57 |
| 57 | Explorer stands at altar beside rotating rings; compass locked in centre; guardian holds barrier behind. | Final sun engraving aligned, all rings poised; Clip 58 opens same. | Clip 58 |
| 58 | All altar rings align; compass fixed in centre; guardian's barrier still raised. | Chamber now peaceful, altar glowing steadily; guardian lowers staff. Clip 59 opens from same golden light. | Clip 59 |
| 59 | Guardian stands beside restored altar, staff lowered; explorer faces it, golden light fills chamber. | Guardian remains still; explorer turns toward the stairway. Clip 60 opens on that turn. | Clip 60 |
| 60 | Explorer exits the same temple into golden sunrise; temple behind, desert peaceful; compass held safely at chest. | Final frame: explorer small against sunrise, temple and calm desert visible; hold for title added in editing. | End card |

**Non-negotiable:** For clips 02–60, do not create a fresh, approximate opening composition. Extract the approved previous clip's actual final frame and load that exact still as the next clip's start image. The start image is the authority for the opening pose and composition; the text prompt must not contradict it. Keep the two canonical reference slots for the featured recurring character and featured prop/second character whenever the editor supports a separate start-image input. If the editor forces the handoff still into one of the two slots, prioritize the exact handoff still plus the most important identity reference, and state the remaining identity lock in text. If a frame's content conflicts with the planned beat, regenerate the previous clip or revise the next beat before spending credits. If the actual generated endpoint differs, stop and correct the mismatch before generating the next clip. Do not write “smooth transition” as a substitute for specifying the actual frame state.

## 6. Editing and audio assembly

1. Place clips in numerical order, 01–60.
2. Read actual duration metadata. VideoExpress may return slightly more than 10.000 seconds even when Manual Video Length is set to 10 seconds.
3. Trim each selected clip to its approved 10.000-second slot, preserving the intended handoff frame. If trimming would remove the handoff, regenerate or adjust the cut with the user's approval.
4. Total timeline target is exactly 600 seconds. Confirm the export duration after assembly.
5. Add one continuous music bed with act-level progression; do not concatenate 60 unrelated generated music fragments.
6. Add narration and dialogue in separate tracks where generated speech is inconsistent. Keep the same narrator and voice anchors.
7. Add action-linked sound effects at visible contact points: compass click, stone movement, footsteps, water, staff impact, crystal activation and shadow retreat.
8. Use J-cuts/L-cuts or short ambience overlaps only where they preserve the actual action and do not obscure dialogue. Avoid dissolves between shots that should be a direct match cut.
9. Add title and end card in editing, not in generated clips.
10. Watch the entire 10-minute export, check every one of the 59 handoffs, verify dialogue/music/SFX, inspect captions and safe areas, then obtain explicit approval before publishing.

## 7. Acceptance checklist per clip

- [ ] Correct clip ID and 10-second manual length read back.
- [ ] Vertical 16:9 read back.
- [ ] Correct opening frame reference used.
- [ ] Correct character and featured prop references assigned.
- [ ] Character face, clothing, proportions and identity preserved.
- [ ] Prop design and hand ownership preserved.
- [ ] One clear continuous action completed in correct order.
- [ ] Camera move and endpoint match the prompt.
- [ ] Production sound matches visible action; dialogue is intelligible.
- [ ] Actual final frame matches the next clip's planned opening.
- [ ] Actual duration, resolution, aspect ratio and frame rate inspected.
- [ ] Asset registered in GitHub as pending review; approval only after human review.

## 8. Production safety and status

This document is a prompt/script pack only. It does not claim any clip has been generated or approved. No VideoExpress credits have been spent. Do not publish, merge, deploy, change visibility, or spend generation credits without the user's explicit approval. Keep this work on `feat/lost-sun-10min-directors-cut`; do not modify `main`.

## 9. Open decisions before first generation

1. Confirm that the story canon in this draft is acceptable: inherited compass; explorer accidentally weakens the seal; guardian protects the world; Lost Sun is restored; guardian remains alive but returns to stillness.
2. Confirm whether generated dialogue should be enabled for short lines or whether all dialogue/narration should be added in the editor. Recommended: generate SFX only and add all speech separately for consistency.
3. Confirm the exact Image Type dropdown choice for the approved explorer/guardian style in the live VideoExpress UI. The screenshot shows Human; the user's chosen film style is photorealistic cinematic fantasy. Verify the closest available option rather than assuming.
4. Confirm whether VideoExpress supports importing the previous clip's final still as the next clip's opening image while retaining two reference-photo slots. If not, prioritize the exact handoff frame and one key identity reference, and use the canonical written lock for the second subject.

**First generation batch:** Clips 01–05 only. Review all five in sequence and inspect all four joins before generating clips 06–10. This limits wasted credits and validates the workflow before scaling to 60 clips.
