from pathlib import Path

SETUP = "My AI assistant set 12 reminders to drink water,"
PUNCHLINE = "then summarized my dehydration as 'a bold hydration strategy with room to grow.'"
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return " ".join((SETUP, PUNCHLINE))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
