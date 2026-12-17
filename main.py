"""Explain a modern job to grandma in one line (at most 25 words)."""

LINE = (
    "Grandma, I am a drone traffic babysitter: "
    "I stop delivery drones from flirting with kites "
    "and crashing into wedding cakes."
)


def main():
    # Guard the bounty limit locally; never print anything extra.
    assert len(LINE.split()) <= 25
    print(LINE)


if __name__ == "__main__":
    main()
