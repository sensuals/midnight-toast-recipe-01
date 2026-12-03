import os

# One slice of brioche plus exactly four numbered pantry staples.
# Cookie-crust technique: butter-sugar paste fried onto the bread.
ENTRY = (
    "Midnight Cookie-Crust Toast. One thick slice of brioche. "
    "Pantry staples (4): 1) 1 tbsp soft butter, 2) 2 tsp brown sugar, "
    "3) 1 tbsp dark chocolate chips, 4) a pinch of flaky salt. "
    "Mash butter and sugar into a thick paste; spread edge to edge. "
    "Fry paste-side down in a dry pan on low heat for 2 minutes, "
    "pressing gently, until deep amber and nutty; if it smells "
    "smoky, lift the pan 10 seconds. Flip 20 seconds, scatter chips "
    "and salt on the hot crust, rest 1 minute. Four minutes, one "
    "pan: the shell shatters, chips melt into dark pockets, "
    "brioche stays pillowy, salt sparks last."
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
