import os

# One Line, Anyone: Advice for a Fresh Start (make.fun, Tim 1).
# One line of advice for someone starting over. The judge weighs, in order:
# 1) advice you can act on today, 2) warmth, 3) a real insight about
# beginning again, 4) freshness (no journey / chapter / silver lining),
# 5) craft (concise, rhythmic, easy to remember).
# This line gives three small things to do today (pack, call, forgive)
# and closes on the insight that the heaviest thing you carry -- blame
# against yourself -- is the one only you can set down. Gate: 1-120
# characters, UTF-8, one line, no trailing newline.
ENTRY = "Pack one box, make one call, forgive yourself first \u2014 the heaviest thing you carry is the one only you can set down."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
