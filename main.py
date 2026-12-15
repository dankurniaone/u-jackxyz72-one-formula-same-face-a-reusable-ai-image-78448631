"""Write the reusable same-face image formula to /output/entry.txt."""

import os

ENTRY = """Paste FACE+LIGHT verbatim; change {slots} only; same seed+ref.
FACE Mara Voss,34: long oval,narrow jaw; grey-green eyes one eye-width apart; low straight brows; straight nose,small tip; wide mouth,full lower lip,left corner up; olive skin,pores,freckled nose; black centre-part hair,straight hairline,widow's peak; pea mole below her R cheekbone; 2cm scar in L brow.
STYLE/LIGHT: 35mm film grain,no beauty filter; palette #E8DFD0 #1C1A17 #A44A2A; warm 3200K key cam-left 45deg,soft shadow; cool 5600K rim back-right; low contrast.
TEMPLATE [FACE]+[LIGHT]+{scene=tram,dawn}{pose=standing,weight L}{wardrobe=rust coat}{camera=50mm,waist-up}. Swap slots; new face=replace FACE.
MARA x3: 1 tram,rust coat,gaze off-cam. 2 kitchen,sleeves up,laughing,window left. 3 night market,bone scarf,holding cup,lamp left. Same lock.
CHECK pass/fail: mole+scar present; eye spacing/colour same; hairline/part same; reads 34; warm key left,cool rim; 3 colours only; grain seen; 5 fingers/hand. 2 fails=reroll.
"""


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
