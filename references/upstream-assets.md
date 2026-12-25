# Upstream starter assets

This skill includes a clearly separated, MIT-licensed Bang Motion starter pack at:

```text
assets/upstream/bang-motion/
references/upstream/bang-motion/
scripts/upstream/bang-motion/
```

The upstream files are practical starting points, not the visual identity of every
project. Read the relevant reference before editing a starter and keep its license
notice in redistributed copies.

For projects, prefer the renamed user-facing aliases in
`assets/studio-templates/`, `references/studio-guides/`, and `scripts/studio-tools/`.
The `upstream/bang-motion/` folders are retained as an auditable source boundary.

## Starter map

| Goal | Starter | Read first |
|---|---|---|
| Opener, promo, bumper, kinetic type | `assets/upstream/bang-motion/starter-opener.html` | `opener-konsep.md`, `techniques.md` |
| Continuous explainer world | `starter-explainer.html` | `explainer.md`, `anti-ppt.md` |
| Flat cartoon collage | `starter-explainer-kartun.html` | `explainer.md` |
| Visual journalism | `starter-explainer-jurnalisme.html` | `explainer.md`, source notes |
| White product catalog | `starter-explainer-katalog.html` | `explainer.md` |
| Vintage sketch | `starter-explainer-sketsa.html` | `explainer.md` |
| Character stage, SVG/GSAP | `starter-explainer-panggung.html` | `kartun-panggung.md`, `ae-native-adaptation.md` |
| Character stage, flexible raster | `starter-explainer-panggung-lentur.html` | `kartun-lentur.md` |
| Character stage, raster/DoF | `starter-explainer-panggung-raster.html` | `kartun-lentur.md` |
| Satellite map / globe | `starter-explainer-peta.html` | `peta-satelit.md` |
| Talking-head edit | `starter-talking-head.html` | `edit-talking-head.md` |

## Operating rules

1. Inspect the starter and its local dependencies before editing. Do not assume a
   starter is production-ready for the current topic.
2. Replace the demo story, palette, font, labels, and assets with the approved
   project style brief. A starter gives architecture, not permission to copy its
   look or demo composition.
3. Keep all local paths inside the project. The map starter needs generated texture
   data; the talking-head starter needs supplied media; raster stages may need the
   example body parts.
4. Use upstream helper scripts only when their dependencies exist. Record the exact
   command and any missing capability in `qa-report.md`.
5. Preserve deterministic timeline time, safe captions, motivated camera movement,
   and anti-PPT checks from this skill even when a starter contains convenience code.
6. For external fonts, CDN libraries, map imagery, or generated media, record the
   network, license, and attribution requirement. Do not claim offline support when
   a starter still loads a CDN.

## What is not bundled

The upstream repository's original Git history, full README, and external runtime
packages are not copied. Install or fetch dependencies only when the user approves
and the current project needs them. The upstream source commit used for this starter
pack is recorded in the project hand-off when it is used.
