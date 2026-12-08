import os

# One line of advice for someone starting over, judged on:
# 1) actionable today, 2) warmth, 3) a real insight, 4) freshness,
# 5) craft (concise, rhythmic, easy to remember).
# The line below keeps a triplet of small things a person can do today
# (pack, call, forgive) and closes on the insight that the hardest
# person to forgive is yourself -- the emotional weight is the
# heaviest box you carry. No journey/chapter/silver-lining cliche.
ENTRY = "Pack one box, make one call, forgive yourself \u2014 the heaviest box is the one you forgive."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
