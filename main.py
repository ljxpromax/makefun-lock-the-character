import os

PARTS = [
    "1) Lock sheet first: front/side/back turnaround + 6 expressions; "
    "anchors = face shape, hair silhouette, outfit, 3-color palette, "
    "proportions; reuse same seed + reference images every shot. ",
    "2) Shot prompt template: [anchor block verbatim] + action + camera "
    "(angle/lens/move) + lighting + style tags + negatives (no redesign, "
    "no extra fingers, no text). ",
    "3) Continuity: same wardrobe/props/background per scene; carry last "
    "frame as first-frame reference; change one variable per generation. ",
    "4) Voice: one voice profile (age, accent, pace), record dialogue "
    "before animating, lip-sync to audio, keep ambience/music -12dB "
    "under voice. ",
    "5) QC: check anchors frame-by-frame, fix flicker with interpolation, "
    "upscale last, export 1080x1920/24fps. "
    "Fix order: identity > motion > polish.",
]


def main():
    entry = "".join(PARTS)
    if not 1 <= len(entry) <= 1000:
        raise ValueError("entry must be 1 to 1000 characters")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    for anchor in ("Lock sheet", "anchor block verbatim", "lip-sync"):
        if anchor not in entry:
            raise ValueError(f"entry anchor missing: {anchor}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
