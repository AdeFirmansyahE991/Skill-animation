# Quality gates

Run the relevant gates before hand-off and record pass, fail, or not run. Do not
replace inspection with confidence.

## Anti-slide / anti-PPT gate

- Is there a subject or world that persists through the video?
- Does the camera move because the story needs an establish, follow, reveal, detail,
  reaction, or settle?
- Does each scene contain an action or state change, not just new text?
- Is text short enough to read and integrated into the world?
- Are transitions motivated by an object, camera, map, UI interaction, or rhythm?
- Is the background alive through subtle layers, texture, light, parallax, or camera
  travel without competing with the subject?
- Is the special effect limited to one or two moments?

If a browser project is three or more independent `section` cards that only toggle
opacity, redesign it as one timeline/world. A living cartoon stage is allowed to
cut between stages only when each stage contains meaningful acting, props, and
camera behavior.

## Acting and continuity gate

- Each important action has a start pose, trigger, contact/weight shift, and end pose.
- Gaze follows the speaker, object, or reveal.
- Hands and props make contact; objects are not teleported without a visual reason.
- Recurring characters keep silhouette, palette, wardrobe, and proportions.
- Scale, eyeline, entrance, exit, and object handoff remain consistent.

## Audio and captions gate

- Voice is audible above music and SFX; music ducking is intentional.
- SFX starts on the visible cause, not after it.
- Supplied audio was measured; captions match measured speech.
- Captions are legible at phone size, have safe margins, and do not cover faces or
  critical labels.
- AI voice, music, and third-party assets have the required disclosure and credit.

## Render gate

- The requested route actually ran.
- The output exists at the reported path.
- `ffprobe` or an equivalent check confirms duration, fps, dimensions, codec, and
  audio presence.
- Opening hook, middle frame, final frame, and a transition frame were inspected.
- No missing assets, blank frames, bad paths, clipped text, accidental crops, or
  unreviewed watermarks remain.

## Browser determinism gate

Use timeline time or frame number for animation. Do not read system time, accumulate
position per frame, or use unseeded randomness. Scrubbing to the same time must show
the same state and frame export must be repeatable.
