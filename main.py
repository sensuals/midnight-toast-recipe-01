import os

ENTRY = (
    "Midnight Chocolate-Coffee Banana Toast. One thick slice of white "
    "bread. Four pantry staples: 1) 2 tablespoons chocolate-hazelnut "
    "spread, 2) 1 ripe banana, 3) 1/4 teaspoon instant coffee, 4) a "
    "pinch of flaky salt. Toast the bread until golden and crisp. "
    "Spread the chocolate-hazelnut thick while hot so it turns "
    "glossy. Slice the banana into coins, lay them in overlapping "
    "rows, and press gently. Dust the coffee over the top and finish "
    "with the flaky salt. Eat at once: crackling toast, molten "
    "chocolate, sweet banana, and a dark coffee edge that deepens "
    "the chocolate."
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
