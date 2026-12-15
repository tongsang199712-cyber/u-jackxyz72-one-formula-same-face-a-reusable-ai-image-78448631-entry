import os

ANCHOR = "oval face, eyes 1-width apart, flat brows, straight nose, full lips, left mole, pore skin, low hairline bob"

TEXT = "\n".join([
    f"Mira Chen, 28 FACE: {ANCHOR}.",
    "STYLE+LIGHT: matte gouache, grain; #F2E8D5 #C96F4A #2E4A5A #1A1A1E; key camera-left 45°, rim back-right, 3:1, 5200K, medium contrast.",
    "PROMPT=FACE+STYLE+LIGHT+[SCENE=studio][POSE=stand][WARDROBE=rust][CAMERA=50mm]. Neg: new face, extra fingers, plastic skin.",
    f"1 Cafe, Mira: {ANCHOR}; seated rust.",
    f"2 Rain, Mira: {ANCHOR}; umbrella teal coat, 3/4.",
    f"3 Library, Mira: {ANCHOR}; reaching book, cream.",
    "QC PASS/FAIL each, FAIL=reject: eye shape; 5-finger hands; likeness drift; light direction; palette creep; texture noise.",
    "SWAP: name+FACE change; STYLE+LIGHT, slots, Neg, QC never.",
])

# Gate: UTF-8 text of 1 to 1000 characters, not only white space.
assert 1 <= len(TEXT) <= 1000, f"gate: {len(TEXT)} chars"
assert TEXT.strip(), "gate: blank"
TEXT.encode("utf-8")

# Coverage: face lock repeated verbatim in the definition and all 3 scenes.
assert TEXT.count(ANCHOR) == 4, "anchor must appear 4 times verbatim"
for needle in [
    "Mira Chen", "oval face", "1-width apart", "flat brows", "straight nose",
    "full lips", "left mole", "pore skin", "low hairline",
    "matte gouache", "#F2E8D5", "#C96F4A", "#2E4A5A", "#1A1A1E",
    "key camera-left", "rim back-right", "3:1", "5200K", "medium contrast",
    "[SCENE=studio]", "[POSE=stand]", "[WARDROBE=rust]", "[CAMERA=50mm]",
    "Neg:", "1 Cafe", "2 Rain", "3 Library",
    "QC", "PASS/FAIL", "FAIL=reject", "eye shape", "5-finger hands",
    "likeness drift", "light direction", "palette creep", "texture noise",
    "SWAP",
]:
    assert needle in TEXT, f"missing: {needle}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"wrote /output/entry.txt: {len(TEXT)} chars")
