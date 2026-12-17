"""Explain a modern job to grandma in one line (at most 25 words)."""

import os

LINE = (
    "Grandma, I am a drone traffic babysitter: "
    "I stop delivery drones from flirting with kites "
    "and crashing into wedding cakes."
)


def main():
    # Guard the bounty limit locally; never print anything extra.
    assert len(LINE.split()) <= 25
    # The judge compares entries by /output/entry.txt, so write the
    # same line there (MAKEFUN_OUTPUT_DIR overrides the location).
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
