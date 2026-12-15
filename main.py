import os

# Face anchor: pasted verbatim in the definition and in all three scenes,
# so the same face is specified word-for-word in every render.
ANCHOR = "oval face, wide-set almond hazel eyes, low brows, narrow bumped nose, full lower lip, pore skin, jet bob, left-brow scar"

TEXT = "\n".join([
    f"Mara Voss,32 FACE: {ANCHOR}.",
    "STYLE+LIGHT: 35mm, fine grain; #E8DCC8 #B5522E #1F4A4A #14181C; 3200K key camera-left 45°, cool rim right, 3:1.",
    "PROMPT=FACE+STYLE+LIGHT+[SCENE=studio][POSE=stand][WARDROBE=rust knit][CAMERA=50mm]. NEG: new face, extra fingers, plastic.",
    f"1 Market: {ANCHOR}; teal coat.",
    f"2 Rain: {ANCHOR}; rust scarf, 85mm.",
    f"3 Studio: {ANCHOR}; seated, hands folded.",
    "QC PASS/FAIL=re-roll: eye shape+spacing; scar present; nose/mouth same; 5-finger hands; key left; palette hex only; grain not plastic.",
    "REUSE: swap FACE only; rest verbatim.",
])

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters, not only white space.
assert 1 <= len(TEXT) <= 1000, f"gate: {len(TEXT)} chars"
assert TEXT.strip(), "gate: blank"
TEXT.encode("utf-8")

# Lock checks: face anchor verbatim 4 times; style/light pinned; slots, scenes, checklist present.
assert TEXT.count(ANCHOR) == 4, "anchor must appear 4 times verbatim"
for needle in [
    "Mara Voss", "oval face", "wide-set almond hazel eyes", "low brows",
    "narrow bumped nose", "full lower lip", "pore skin", "jet bob", "left-brow scar",
    "35mm", "fine grain", "#E8DCC8", "#B5522E", "#1F4A4A", "#14181C",
    "3200K", "key camera-left", "cool rim right", "3:1",
    "[SCENE=studio]", "[POSE=stand]", "[WARDROBE=rust knit]", "[CAMERA=50mm]",
    "NEG:", "1 Market", "2 Rain", "3 Studio",
    "QC PASS/FAIL", "FAIL=re-roll", "eye shape+spacing", "scar present",
    "5-finger hands", "key left", "palette hex only", "REUSE",
]:
    assert needle in TEXT, f"missing: {needle}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
print(f"\n[wrote /output/entry.txt: {len(TEXT)} chars]")
