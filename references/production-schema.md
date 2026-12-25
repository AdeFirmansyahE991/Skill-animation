# Production contracts

These contracts keep story, visual timing, audio, captions, and render output on
the same project IDs. They are intentionally engine-neutral.

## project.json

```json
{
  "title": "Judul asli",
  "duration_s": 60,
  "fps": 30,
  "resolution": {"width": 1080, "height": 1920},
  "ratio": "9:16",
  "language": "id-ID",
  "style": "original cutout/paper theatre",
  "engine": "browser|code|ade|hyperframes|manual",
  "output": "output/final.mp4",
  "factual_mode": false,
  "status": "draft"
}
```

## character_bible.json

Each character must have an immutable `id`, role, silhouette, palette, clothing,
proportions, expressions, pose library, props, movement speed, relationships, and
continuity rules. Add `negative_prompts` for generated media and `source_notes` for
user-supplied or licensed assets.

## storyboard.json

```json
{
  "duration_s": 60,
  "fps": 30,
  "shots": [{
    "id": "s001",
    "start_s": 0,
    "end_s": 5,
    "voice_text": "Kalimat yang benar-benar terdengar",
    "story_purpose": "hook",
    "character_ids": ["guide-01"],
    "visual_action": "Tokoh membuka peta, menoleh, lalu menunjuk",
    "composition": "medium shot, safe center",
    "camera_motion": "push-in 8%, target peta, ease-out, hold 0.5s",
    "layers": ["background", "map", "guide", "caption"],
    "background": "illustrated village",
    "props": ["map-01"],
    "caption": "Tahukah kamu?",
    "sfx": ["paper-unfold"],
    "music_duck": 0.35,
    "transition": "object-wipe",
    "assets": [],
    "source_notes": [],
    "review_note": "Check hand-to-map contact and caption safe area"
  }]
}
```

## SRT and timing

Use sequential counters and `HH:MM:SS,mmm --> HH:MM:SS,mmm`. Captions must not
exceed safe margins, collide with essential action, or run longer than the audio
they represent. When audio changes, regenerate timing from measured audio rather
than trusting a target duration.

## Validation invariants

- `shots` sorted by `start_s`.
- No gaps or overlaps beyond one frame.
- First shot starts at 0 and final `end_s == duration_s` within one frame.
- Every `character_id` resolves in the character bible.
- All asset paths are relative and stay within the project.
- Every factual claim has a source note or an explicit `unverified` label.
- Captions, voice, action, SFX, music ducking, and transitions use the same shot IDs.
- `project.json` matches the measured output dimensions, fps, duration, and audio track.
