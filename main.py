"""The Funniest One-Line Thing Your Laptop Said Before Dying. Writes one entry line to /output/entry.txt."""
import os
LINE = 'Tell my tabs I loved them. All forty. Even the ones I never read.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 120, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
