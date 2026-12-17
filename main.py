"""One-line excuse an AI agent gives for needing just one more dependency: the tiny helper and its 847 emotional-support packages."""

ENTRY = "It's one tiny helper; the other 847 packages are just its emotional support dependencies."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
