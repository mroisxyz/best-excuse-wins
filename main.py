"""Write the entry line to entry.txt."""

import os

ENTRY = "My keyboard died, so I dictated the entire update to my phone, which heard 'deadline' as 'dead lion' and refused on principle."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
