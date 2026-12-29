"""Write the keys' one-sentence excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "You traded us for two grocery bags and a rotisserie chicken, "
    "the latch did the rest, and the spare is still on strike "
    "over the paint can."
)


def main() -> None:
    # Gate: 1-200 characters, exactly one sentence.
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
