# Mode selection and fallback

Choose the route from the user's deliverable, existing project, required fidelity,
and available tools. A style is a visual language; an engine is the production
route. They must be recorded independently.

| Need | Preferred route | Required hand-off | Fallback |
|---|---|---|---|
| Promo, opener, bumper, kinetic type | Browser HTML/CSS/SVG/Canvas | `index.html`, style brief, preview notes | static storyboard + motion spec |
| Explainer with original characters | Code timeline or HyperFrames | script, character bible, storyboard, captions, project | manual prompts + shot plan |
| ADE/Indramayu cast and village comedy | ADE JSON + local renderer | screenplay JSON, checker output, stills, MP4 | validated JSON + render instructions |
| Code-film in named painterly/data style | Lemo-style treatment + code | treatment, assets list, build source, render report | treatment + scene prompts |
| Stickman/cartoon acting | layered 2D stage | rig plan, body mechanics, SFX map | pose sheet + storyboard |
| History/geography/map | visual journalism or globe/map route | sources, claims map, route/pin review | fact-tagged storyboard |
| Talking head | measured audio + transcript/timeline | edit plan, caption map, source labels | caption + b-roll hand-off |
| After Effects deliverable | JSX/keyframe bridge if actually available | editable script/keyframes + preview | HTML/timeline source |
| No generator or no renderer | manual production | prompts, assets, assembly notes, QA gaps | plan only |

## Decision order

1. Inspect the current project and user assets. Do not assume a referenced engine is
   installed.
2. Check `node`, `npm`, `python`, `ffmpeg`, `ffprobe`, browser/Chromium, and any
   route-specific command. Report missing tools; do not fabricate success.
3. Prefer a local, editable, deterministic route when it can tell the story.
4. Use model generation only when the matching tool is connected, the user asked for
   it, and credit/cost/rights are clear.
5. Use a mixed route when generated or supplied media needs an editable timeline.
6. If an external dependency cannot be verified, downgrade to manual hand-off and
   state the exact missing capability.

## Route notes

### Browser motion

The deliverable should open without a build step when practical. Use one world and
one timeline clock. `?debug=1` may expose a scrubber for review; it should not be
part of the clean presentation. Keep animation deterministic and avoid a collection
of independently autoplaying clips.

### ADE 3D

Use the supplied ADE schema only for the ADE route: fixed cast IDs, supported
locations, supported actions/expressions, objects, camera choices, music, pauses,
and duration. Run the route's checker before rendering; inspect representative stills
for occlusion, overlap, and text over faces. Keep “Suara AI” and the required voice
and three.js attribution visible where applicable.

### Code-film

Write a treatment before selecting the style or downloading a demo. Keep project
files in the user's project directory, use absolute library paths only when the
library requires them, and do not treat a demo as a production asset. If the style
needs an image generator, ask for or detect the user's available generator rather
than promising one.

### HyperFrames or other render engines

Use the current public CLI and generated project template. Check `--help` and
inspect generated files before editing. Do not invent internal APIs or claim a
render before the output exists and metadata is inspected.

### Manual hand-off

Give the user an executable package: style brief, treatment, script, character
sheet, beat map, storyboard, prompt per shot, asset list, caption file or timing,
audio plan, assembly order, and a list of unverified or missing steps.
