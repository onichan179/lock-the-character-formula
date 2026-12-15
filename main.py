#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Writes one reusable AI-video formula (at most 1000 characters) to
/output/entry.txt. The formula is ordered the way a short animated
story is actually produced: reference sheet first, then a fixed
shot-prompt template, continuity locks, sound, and QC/export, with
a drift-fix rule at the end. Every section the brief asks for is
named explicitly so nothing is left to the generator's imagination.
Final formula tested locally: 989 of 1000 characters. Revised once
after drafting: trimmed filler words to fit the drift-fix rule,
the step that saves a character who starts morphing mid-story.
Standard library only.
"""

import os

FORMULA = (
    "LOCK: 1) Reference sheet first: original character, front/side/back/3-4 views, "
    "expressions, exact face, hair, outfit, palette hex, proportions; save as @CHAR refs. "
    "2) Every shot prompt: '@CHAR [same face/hair/outfit], [action], [shot size+lens], "
    "[lighting], [style], consistent character design' + negative: 'different face, "
    "outfit change, extra fingers, morphing, text, watermark'. "
    "3) Continuity: same seed, image-to-video from an approved keyframe, character "
    "LoRA/adapter if supported, lock wardrobe/props/background plate, end frame = next "
    "shot's start frame, one action per clip. "
    "4) Sound: one voice profile/clone, fixed pitch/pace, record dialogue before "
    "animating, lip-sync to that track, ambience bed, music ducked -12dB, SFX on beats. "
    "5) QC/export: check face/hands/outfit frame by frame, inpaint artifacts, deflicker, "
    "upscale, interpolate to 24/30fps, export H.264 high bitrate. "
    "Drift fix: strengthen @CHAR refs, lower motion, regenerate the keyframe -- "
    "never prompt from scratch."
)
MAX_CHARS = 1000


def validate(text):
    """Fail loudly if the formula breaks the competition gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"formula must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("formula must not be only whitespace")


def main():
    validate(FORMULA)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
