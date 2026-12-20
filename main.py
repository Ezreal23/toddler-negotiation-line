"""Write a toddler's one-line bedtime negotiation to /output/entry.txt."""

from pathlib import Path

LINE = "Deal: my eyes will sleep, but my ears need one more story first."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
