import os

ENTRY = """ANCHOR (paste verbatim, never edit): "Mara, 34, heart-shaped face, left brow 3mm higher, 6mm mole below right ear, chipped front-left incisor, copper bob cut at jaw, green eyes, faint scar through left eyebrow."
DELTA (change only this): [scene, outfit, pose, light].
FORMULA: [ANCHOR] + [DELTA] + "same person, photorealistic, 85mm, neutral color" + NEGATIVE: "different person, younger, beauty filter, symmetrical face, new mole, longer hair".
RULES: 1) Generate the first portrait alone, approve it, then reuse it as the reference image every time; text alone drifts. 2) Never rewrite ANCHOR from memory, copy it. 3) One DELTA change per image; if the face moves, revert the last change. 4) Keep seed, model and aspect ratio fixed; log them beside each output. 5) Reject any output missing the mole, scar or chipped tooth. Those three marks are the identity test, not overall vibe."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry {len(ENTRY)} chars, gate is 1-1000")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
