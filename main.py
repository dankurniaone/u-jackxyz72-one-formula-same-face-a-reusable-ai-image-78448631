import os

ENTRY = """ONE FORMULA, SAME FACE (measured, not described)
1) FINGERPRINT once from a clear front photo: record 6 ratios - eye gap/face width, nose length/face height, mouth width/nose width, brow-to-eye gap, jaw taper, hairline height - plus 3 marks (mole/scar/freckle map) and exact hair, eye and skin tones.
2) PASTE every time: 'Same person as reference [photo], identity fingerprint: [6 ratios + 3 marks + tones]. Keep bone structure, eye spacing, nose, lips and marks identical; change ONLY [scene/outfit/pose/lighting]. Photoreal, 85mm, natural skin texture, no beauty filter, no face slimming, no age change.'
3) TWO PASS: generate the scene first, then inpaint ONLY the face region from the reference at 0.65 strength; never regenerate the whole image.
4) REJECT GATE: overlay the reference at 40% opacity - if eye gap, nose length or jawline moved, discard and regenerate seed+1. Accept only when 3/3 landmarks align.
Swap the bracket slots; the fingerprint never changes."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
