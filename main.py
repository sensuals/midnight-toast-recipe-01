import os

# One slice of brioche plus exactly four numbered pantry staples.
ENTRY = (
    "Midnight Brown-Butter Cookie Toast. One thick slice of brioche. "
    "Pantry staples (4): 1) 1 tbsp butter, 2) 2 tsp brown sugar, "
    "3) 1 tbsp dark chocolate chips, 4) a pinch of flaky salt. "
    "Toast the brioche golden, crisp at the edges, soft inside; "
    "rest 20 seconds. Melt the butter in a pan on low heat until "
    "foaming and nutty, stir in the sugar, and bubble 1 minute "
    "until amber and toffee-scented. Spoon edge to edge over the "
    "toast, scatter the chips and salt at once, and rest 1 minute. "
    "Eat at once: glassy brown-butter shell crackles, chocolate "
    "runs molten, brioche stays pillowy, salt sparks last."
)


def main():
    if not 1 <= len(ENTRY) <= 600 or not ENTRY.strip():
        raise ValueError("entry must be 1-600 characters and not only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
