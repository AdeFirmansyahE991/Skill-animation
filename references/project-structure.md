# Project structure

Animation Nusantara Omni uses a first-party core with optional, clearly marked
starter adapters:

```text
animation-nusantara-omni/
├── SKILL.md                         # first-party routing and production rules
├── agents/                          # host metadata
├── assets/
│   ├── icon.svg                     # first-party icon
│   ├── studio-templates/            # public Nusantara template names
│   ├── upstream/bang-motion/        # preserved upstream asset boundary
│   └── gallery/                     # style cards and per-style packs
├── references/
│   ├── styles.md                    # first-party style catalog
│   ├── studio-guides/               # public names for motion guides
│   ├── upstream/bang-motion/        # upstream reference boundary
│   └── ...
├── scripts/
│   ├── rencana.py                   # first-party production planner
│   ├── build_style_gallery.py       # first-party gallery generator
│   ├── studio-tools/                # public names for helper tools
│   └── upstream/bang-motion/        # upstream helper boundary
└── licenses/third-party/            # notices that must travel with copies
```

## Combining with the user's version

Use the first-party `SKILL.md`, planner, schemas, style catalog, gallery, and QA
rules as the default. Pull in a starter only for the matching mode. This keeps the
workflow universal while preserving practical browser rigs for openers, explainers,
character stages, maps, and talking heads.

## Naming and licensing

The public names use the `nusantara-` prefix so projects can reference a consistent
local namespace. Renaming a file does not remove upstream copyright. Copied MIT
files keep their source headers and the MIT notice in `licenses/third-party/`.
The safest universal distribution is therefore: first-party instructions + named
adapters + explicit notices, never a disguised rebrand that deletes attribution.
