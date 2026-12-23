import os

LINE = (
    "Steam a soft plain bun; smash 45g beef thin on a ripping-hot griddle, "
    "salt it, drape American cheese till it slumps, add pickles, diced onion, "
    "ketchup, mustard."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
