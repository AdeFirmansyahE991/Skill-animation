#!/usr/bin/env python3
"""Create an editable, engine-neutral animation production plan."""
from __future__ import annotations

import argparse
import re
from pathlib import Path


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "animation-plan"


def build(topic: str, kind: str, seconds: int, shots: int, platforms: list[str], style: str, ratio: str, language: str) -> str:
    rows = []
    for index in range(1, shots + 1):
        rows.append(
            f"| S{index:03} | [start–end] | [voice line] | [story purpose] | "
            "[subject + visible action + expression] | [camera target/path/scale/ease/hold] | "
            "[set + props + continuity] | [caption/SFX/music duck] | [source/rights/review] |"
        )
    return f"""# Animation Nusantara Omni — Production Plan

**STATUS: DRAFT — MENUNGGU REVIEW**  
Revision: 1  
Topic: {topic}  
Format: {kind}  
Language: {language}  
Target duration: {seconds} seconds  
Ratio: {ratio} · 30 fps  
Platforms: {', '.join(platforms)}  
Style candidate/choice: {style}  
Engine: choose after preflight

> Edit this file before generation or render. If the user explicitly requested
> immediate production, the plan can be completed and used in the same task.

## 1. Creative brief

- Audience and viewing context:
- Purpose / promise:
- Emotional adjectives (3):
- Opening visual question, surprise, or action:
- Hook A / Hook B / Hook C:
- Selected hook and reason:
- Platform constraints and safe areas:
- Duration after measured audio:

## 2. Style brief

- Three candidate directions:
- Chosen visual direction and reason:
- Palette, source hex values, and derived accents:
- Surface/line, geometry, lighting, and depth:
- Character proportions and set density:
- Motion language and signature movement:
- Camera language and transition vocabulary:
- Typography, caption size, and safe margins:
- Audio attitude and exclusions:

## 3. Story and factual integrity

- One-sentence premise:
- Story beats / pattern interrupts:
- Payoff or answer:
- CTA (optional, natural, no viral promise):
- Claims that require sources:
- Sources, publisher, date, section, confidence:
- Legend / reconstruction / opinion / uncertainty labels:

## 4. Cast, world, and rights

- Character IDs and continuity rules:
- Locations and world anchors:
- Props, handoffs, entrances, exits:
- User-owned assets and permissions:
- Generated or third-party assets and license notes:

## 5. Shot plan

Fill every row before render. Add or remove rows when the story changes; do not use
a fixed shot count as a quality target.

| ID | Time | Voice/audio | Story purpose | Visible action + acting | Camera | World/props | Caption/SFX/music | Source/rights/review |
|---|---|---|---|---|---|---|---|---|
{chr(10).join(rows)}

## 6. Technical route

- Tools detected and versions:
- Route: browser / code-film / ADE / HyperFrames / other / manual:
- Project files and source paths:
- Audio source and measured duration:
- Render command actually used:
- Output path:

## 7. Quality checklist

- [ ] Every spoken idea has a visible answer.
- [ ] Character IDs, props, eyelines, contacts, and entrances are continuous.
- [ ] Camera moves have a reason, target, easing, and reading hold.
- [ ] The result is not a set of fade-only slides.
- [ ] Captions are readable in the selected ratio and do not cover the subject.
- [ ] Sources and rights are recorded; uncertain claims are labeled.
- [ ] Audio, SFX, captions, and cuts use the same timeline.
- [ ] The actual output was previewed and metadata was checked, or the gap is stated.

## 8. Review and approval

- User revision notes:
- Status: `awaiting_user_review`
- Approval to render: `not yet`
- QA report link:
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic")
    parser.add_argument("--format", choices=["cerita", "edukasi", "tutorial", "sejarah", "promo", "short"], default="edukasi")
    parser.add_argument("--seconds", type=int, default=60)
    parser.add_argument("--shots", type=int, default=12)
    parser.add_argument("--platform", action="append", dest="platforms")
    parser.add_argument("--style", default="pilih setelah style brief")
    parser.add_argument("--ratio", choices=["9:16", "16:9", "1:1"], default="9:16")
    parser.add_argument("--language", default="id-ID")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if not 3 <= args.seconds <= 3600:
        parser.error("--seconds harus antara 3 dan 3600")
    if not 1 <= args.shots <= 240:
        parser.error("--shots harus antara 1 dan 240")
    out = args.out or Path("animation-nusantara-plans") / f"{slug(args.topic)}.plan.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(args.topic, args.format, args.seconds, args.shots, args.platforms or ["YouTube", "Reels"], args.style, args.ratio, args.language), encoding="utf-8")
    print(f"Rencana lokal: {out.resolve()}")
    print("Status DRAFT; belum ada klaim audio atau video dibuat.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
