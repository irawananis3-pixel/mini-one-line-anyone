import os

# One line of advice for someone starting over.
# Three small actions a person can do today (pack, call, forgive),
# closing on the insight that the emotional weight is the heaviest one.
ENTRY = "Pack one box, make one call, forgive one mistake \u2014 the heaviest box is the one you forgive."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
