#!/usr/bin/env python3
"""Produce the scene-locked AI animation formula for Milo the Orange Cat and the Rain Lantern."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

CHAR_CAP = 1000
OUTPUT_PATH = Path("/output/entry.txt")

SECTIONS = (
    "Milo the Orange Cat and the Rain Lantern",
    "MILO(verbatim): 25cm orange tabby cat, 1:2.2 head:body, short legs, notched L-ear, white bib/paws, amber eyes, teal scarf, matte 3D fur; brass lantern",
    "LOOK: .3m cat-eye, 35/50mm f/2, L-R axis, 5600K indigo rain/2700K amber, wet cobbles, Kodak 2383",
    "PROMPT: Key=[MILO]+[LOOK]+[BEAT]+[CAM] --ar 16:9 --seed 404 --s 100 --cref <M> --cw 95 --sref <L> --sw 85 --no extra-paws | I2V=[BEAT],[CAM]",
    "FLOW: 1)MJ v6.1: 3-view <M>, look <L> 2)S1-S4 start/end 3)Kling 1.6 Pro 1080p 24fps 5s CFG .5, end=next 4)Resolve 19: .5s J/L-cuts, -14LUFS",
    "SOUND(1-pass 20s): Suno v4 Dm 72BPM piano+cello -18dB; ElevenLabs SFX rain -20dB, 220Hz hum -28..-16dB; v2 VO(1 id, stab .7/sim .85, 110wpm hushed, -4dB duck)",
    "S1: [MILO] trots rainy street; 35mm track; hum -28, piano+VO",
    "S2: [MILO] finds dim lantern; 50mm push, 2700K spill; hum -22, VO",
    "S3: [MILO] carries lantern; 50mm dolly, amber rim; hum -18, cello+trill",
    "S4: [MILO] sits in lantern glow; 35mm pullback, gold rain; hum -16, VO",
)


def render_formula() -> str:
    """Join all sections into the final formula document."""
    return "\n".join(SECTIONS)


def check_formula(text: str) -> None:
    """Enforce competition gate constraints on the generated formula."""
    if not text or not text.strip():
        raise ValueError("Formula text is empty or whitespace-only.")
    if len(text) > CHAR_CAP:
        raise ValueError(f"Formula length {len(text)} exceeds {CHAR_CAP}-character cap.")
    if "\u2014" in text:
        raise ValueError("Formula must not use em dashes.")
    if len(text.encode("utf-8")) != len(text):
        raise ValueError("Formula must stay pure ASCII so byte and char counts match.")


def save_formula(path: Path, text: str) -> None:
    """Write UTF-8 text with world-readable permissions for the sandbox grader."""
    os.umask(0o022)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(path.parent, 0o755)
    except PermissionError:
        pass
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate the scene-locked Milo animation formula at /output/entry.txt."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=OUTPUT_PATH,
        help="Output file path (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Display character count and per-line breakdown instead of writing.",
    )
    args = parser.parse_args()

    formula = render_formula()
    if args.stats:
        raw = formula.encode("utf-8")
        print(f"chars={len(formula)} bytes={len(raw)} cap={CHAR_CAP}")
        for idx, line in enumerate(SECTIONS, 1):
            print(f"{idx:02d} ({len(line):3d}): {line}")
        return

    check_formula(formula)
    save_formula(args.out, formula)


if __name__ == "__main__":
    main()
