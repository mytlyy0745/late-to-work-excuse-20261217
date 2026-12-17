"""Entry for make.fun: One Line: The Funniest Excuse for Being Late to Work."""

ENTRY = "Sorry I'm late: my snooze button scheduled a meeting about punctuality, and it ran long."
CAP = 140


def main() -> None:
    text = ENTRY + "\n"
    assert len(text) <= CAP, f"{len(text)} chars exceeds cap {CAP}"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)
    print(f"({len(text)} chars including newline, cap {CAP})")


if __name__ == "__main__":
    main()
