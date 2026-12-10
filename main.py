"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""
import os

ENTRY = "Confession: my memory is a goldfish with a dictionary, and the dictionary is everyone else's."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()