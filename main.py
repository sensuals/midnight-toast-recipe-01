import os

ENTRY = (
    "Midnight Miso-Caramel Banana Toast. One thick slice of white bread. "
    "Four pantry staples: 1) 1 tablespoon butter, 2) 1 teaspoon white "
    "miso, 3) 1 ripe banana, 4) 2 teaspoons brown sugar. "
    "Toast the bread until deep golden and crisp. "
    "Melt the butter in a small pan over medium heat, stir in the miso "
    "and brown sugar until glossy. Slice the banana into thick coins, lay "
    "them in the pan, and cook 1 minute per side until the edges turn "
    "amber and sticky. Spoon the warm banana over the toast and pour the "
    "bubbling caramel on top. Eat at once: crackling crust, soft banana, "
    "deep umami caramel."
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
