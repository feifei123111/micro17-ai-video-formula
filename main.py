"""Best AI Video Formula for Animation — make.fun micro entry.

This program writes the full multi-line formula text into entry.txt
inside $MAKEFUN_OUTPUT_DIR (default /output). Standard library only;
the text is emitted exactly, with no trailing newline added.
"""

import os

ENTRY = """FORMULA: One-Character 2D Animation Short (8s clips, repeatable daily).
CHARACTER LOCK: one character sheet (front/side/back, palette hexes, 3 expressions) + fixed seed 42 + same reference image in every prompt; never re-describe the character, always attach the sheet.
PROMPT TEMPLATE: '[SHEET] + [one-sentence scene] + [one action] + flat 2D cartoon, thick outline, [palette], static camera, 24fps, no text, no watermark.'
WORKFLOW: 1) 5-beat script; 2) still per beat; 3) image-to-video 8s, 720p, motion 5; 4) stitch, cut on action; 5) QC: same face every clip or re-roll that clip only.
SOUND LOCK: one voice per character (fixed voice ID, stability 0.5); SFX from one library; music -24dB under dialogue; same intro sting every episode.
QUALITY LOCK: 1080x1920, one style tag in every prompt, motion 4-6, push-in only; reject clips with morphing hands or drifting colours."""
LIMIT = 1000


def target_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def check_entry():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} chars"


def main():
    check_entry()
    path = target_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
