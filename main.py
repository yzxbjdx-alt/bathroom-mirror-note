"""Bathroom Mirror Note entry writer."""

import os


ENTRY = "Day 214 of you stealing my towel: it's yours now. I bought a worse one so you'd stop."


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
