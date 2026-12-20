"""Write a toddler's one-line bedtime negotiation to /output/entry.txt."""

from pathlib import Path

LINE = (
    "One more story, then I close my eyes. "
    "If I open them, one more story again, okay?"
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
