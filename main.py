from pathlib import Path

ENTRY = (
    "I opened 47 tabs because each one was a Stack Overflow answer that contradicted "
    "the previous one, and the typo is now fixed in 46 of them."
)


def revised_entry() -> str:
    # Revision (pass 2, after kit check): one physical line, no stray spacing.
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1..200")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(revised_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
