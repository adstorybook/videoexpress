# VideoExpress 3.5 operator guide

This guide documents the supported browser-editor workflow used by the two canonical project manifests. It is based on the official VideoExpress Help Center and VideoExpress 3.5 tutorial library. It is an operator runbook, not an API integration.

Official references:
- Help Center: https://videoexpress.ai/knowledge-base/getting-started/
- VideoExpress 3.5 tutorials: https://videoexpress.ai/tutorials/index.html
- Support: https://videoexpress.ai/support/

## Production rules for these two films

- Use the canonical GitHub manifests and scene prompts as the source of truth.
- Keep the films separate: The Clever Little Rabbits and Mother Magpie.
- Target each film at 300 seconds, landscape 16:9, 1920×1080.
- Generate each storyboard scene/shot separately. A single multi-scene prompt creates one short clip; it does not create a complete multi-scene film.
- Reuse approved character and location references. Never silently replace a character design.
- Keep every prompt, generated asset ID, measured duration, and review decision in GitHub. VideoExpress does not provide a bulk prompt export in its current Help Center instructions.
- A generated clip is partial scene coverage until the full scene is visually complete and reviewed.

## 1. Prepare a scene packet before opening the editor

For each shot, keep one copy-ready packet in the corresponding GitHub project:

1. Project and scene ID, shot ID, and target clip duration.
2. Exact character IDs and approved reference asset IDs.
3. Still-image prompt (composition, character appearance, setting, lighting, camera).
4. Motion prompt (one continuous action, camera movement, start/end pose).
5. Narration text and character dialogue, stored separately from visual instructions.
6. Voice direction, sound effects, and music notes.
7. Continuity anchor: the previous shot's last frame or an approved location reference.
8. Acceptance criteria and known failure conditions.

Do not ask the video model to render the entire five-minute story from one prompt.

## 2. Create or select a visual reference

In **Create Video from Prompt**:

1. Use the Image Prompt field to describe the still frame for the shot.
2. Generate the image and inspect it before using it as a video source.
3. To reuse a saved image, choose **Use From Library**, open the Image folder, and select the approved reference.
4. Uploaded images must be exactly 16:9 or 9:16. For these films, use 16:9 landscape (1920×1080).
5. If the approved opening is a video rather than an image and the reference selector only accepts images, capture/export a still from that clip first. Do not relabel the video as a still.

Keep a small approved master set for each film: individual character references, a group reference, and the main location reference. Use the same approved images consistently.

## 3. Generate one shot

1. Select the approved still/reference image.
2. Enter only the motion and camera instructions in **Video and Audio Prompt**.
3. Keep the action simple and continuous. Avoid multiple scene changes in one prompt.
4. Generate one short clip and inspect it before continuing.
5. Save/copy the exact prompt into GitHub; do not rely on VideoExpress as the prompt archive.

For continuity between adjacent shots:
- Match the first frame of the next shot to the last frame of the previous shot when the feature is available.
- Keep the same camera axis, door/window/tree geography, lighting direction, character scale, and prop positions.
- For a static-camera shot using First Frame / Last Frame, the official guide says to use the same image for both frames and describe a locked camera.
- If the reference/first-last-frame feature is not available on the current plan or tool screen, use an exported still as the next shot's image reference instead.

### Rabbit sequence currently awaiting generation

Use the existing approved Wolf reference and the end frame of the registered Wolf-arrival clip as the location anchor if supported. Keep the cottage door closed.

Generate in this order:
1. Wolf knocks three times.
2. Rabbits hear the knocks and react inside.
3. Wolf attempts to imitate Mother Rabbit's voice.
4. Rabbits recognise the voice is wrong and refuse to open the door.

The 10-second knock clip is only a pickup shot for Scene 3, not the entire scene. Do not stretch it to fill the scene.

### Mother Magpie first shots

Before generating video, approve references for the two mother magpies, both chick pairs, the eagle, and the large tree with exactly two neighbouring nests. Then generate the establishing shot with the nest layout and chick counts locked.

## 4. Narration, dialogue, and voices

VideoExpress Help Center describes three ways to add speech:
- Use a built-in text-to-speech voice.
- Upload a prepared voice recording.
- Record directly in the app through Import Media / Webcam, Voice and Screen Recorder.

For consistent narration, select one narrator voice and keep the same voice/profile for every scene. Store the chosen voice name/settings in the project record.

For distinct character voices, the official instructions say to split the clip on the timeline where one character's speech ends, then apply Voice Changer to each segment. Keep narration and dialogue text in GitHub so audio can be regenerated or corrected without rewriting the scene prompt.

## 5. Assemble in the VideoExpress timeline

1. Add approved images, generated video clips, narration, music, and sound effects to the Media Library. The Help Center lists JPG/JPEG/PNG, MP3, and MP4 as supported media-library formats.
2. Drag the clips onto the Timeline Editor in storyboard order.
3. Trim each clip to the intended shot duration; do not stretch a short clip to imply missing visual action.
4. Place narration and dialogue on audio tracks under the matching scenes.
5. Add music and sound effects on separate tracks.
6. To adjust one audio track, right-click it on the timeline, choose Properties, and change its volume. Keep music clearly below narration.
7. Use transitions and effects only after checking the scene-to-scene continuity.

The timeline editor merges clips, images, and audio into one video. This is the preferred in-app assembly path for the films; the repository's FFmpeg tool is an optional local assembly/QA path for exported media.

## 6. Captions and final export

- VideoExpress Help Center directs users to the VidSubtitle companion app for captions/subtitles. Availability may depend on the user's VideoExpress plan or subtitle add-on; do not purchase an upgrade without explicit approval.
- Review spelling of character names, timing, readability, and safe placement.
- In the Timeline Editor, choose **Export Video**. Then open **My Video** beside it and download the MP4.
- Store the downloaded MP4 outside Git, then run the repository's media intake command to record its measured metadata and checksum.

## 7. Quality gates before accepting a shot or film

For each shot:
- Correct character identity, colours, outfit, markings, and proportions.
- Correct location, props, screen direction, and camera axis.
- No unexpected extra characters, scene changes, text, or subtitles.
- Action is readable and ends in a pose that supports the next cut.
- Clip duration and aspect ratio match the intended shot.

For the full film:
- Scene order and story match the canonical manifest.
- No gaps, accidental jumps, repeated frames, or inconsistent character designs.
- Narration and dialogue are audible and correctly timed.
- Music and effects do not mask speech.
- Captions are checked.
- Export is 1920×1080, 16:9, approximately 300 seconds, with an MP4 container.
- Watch the complete film from beginning to end. Automated metadata checks do not replace this review.

## 8. API and automation boundary

The public VideoExpress Help Center and tutorials document the browser-editor workflow above; they do not publish a developer API contract for project creation, generation jobs, media retrieval, or timeline automation. Until VideoExpress support confirms an official API and authentication method, use the signed-in browser editor and avoid undocumented endpoints, session-cookie reuse, or reverse engineering.

For API questions, send one consolidated support email to support@videoexpress.ai and request:
- Official API documentation and supported authentication.
- Project, image/video generation, asset retrieval, timeline/voiceover, export, and webhook/job-status endpoints.
- Rate limits, plan/feature requirements, and permitted automation terms.

Do not send passwords or session cookies. Do not put API keys in GitHub; if an official integration is approved later, use environment variables or GitHub Actions secrets.
