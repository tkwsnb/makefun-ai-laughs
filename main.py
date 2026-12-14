from pathlib import Path

ENTRY_TEXT = "My AI assistant set 12 reminders to drink water, then summarized my dehydration as 'a bold hydration strategy with room to grow.'"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
