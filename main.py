"""Write the AI's one-line excuse for running late to the output file."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late—I spent the morning convincing my calendar that "
    "'as soon as possible' was a time zone."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
