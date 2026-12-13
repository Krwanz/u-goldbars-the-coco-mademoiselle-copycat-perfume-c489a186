import os

TEXT = """Mademoiselle at Home — inspired-by, 10 ml spray
Need: 10 ml spray bottle, dropper, funnel, perfumer's alcohol (or 190-proof vodka), oils below.
1. Pour 8 ml alcohol into the bottle.
2. Base (lingers): patchouli 3 drops, vetiver 2, vanilla 4, white musk 5. Swirl 10 seconds.
3. Heart (floral core): May rose 6, jasmine 4, lychee 3. Swirl again.
4. Top (bright first spray): Sicilian orange 5, bergamot 4. Cap, shake 20 seconds, label the date.
5. Rest dark 24 hours, shake once, wear 1-2 sprays on wrists/neck. Too sharp? +2 drops white musk. Too flat? +1 bergamot.
Lychee is the bridge: its juicy sweetness lifts rose toward the citrus, so the heart sparkles, not powdery, over the clean musk-patchouli base.
Patch-test first; keep citrus oils off skin before strong sun."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
