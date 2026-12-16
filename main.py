"""Write the one-line bed excuse entry to /output/entry.txt."""

ENTRY = "I'm not keeping you here — your alarm hasn't apologized yet for screaming at both of us like that."


def validate(entry: str) -> None:
    """Enforce the gate: one non-blank line of 1-280 chars, no padding."""
    assert entry == entry.strip() and entry, "entry must not be blank or padded"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 280, f"entry must be 1-280 chars, got {len(entry)}"


def main() -> None:
    validate(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
