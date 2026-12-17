"""Entry for make.fun: One Line: The Funniest Excuse for Being Late to Work.

Revision notes (thinking_revised):
- The original single gag ("my alarm snoozed me, and I respected its
  boundary") was cute but abstract: one joke, no escalation, and the
  punchline landed on a therapy-speak word rather than an image.
- This version keeps the role-reversal opener (the alarm snoozes the
  human, not the other way round) but escalates in threes, the classic
  joke structure: alarm, coffee, keys. Each beat is a concrete,
  visual, everyday betrayal, and the third beat ("witness protection")
  is the biggest and most absurd, so the line ends on its strongest
  image instead of trailing off.
- "Ghosted me" gives the coffee a dating-app personality, matching
  the alarm's agency, so all three objects conspire like people.
- Length stays well under the 140-character cap including the
  trailing newline, leaving the line punchy rather than padded.
"""

# Second revision: "are in witness protection" was static. "just entered
# witness protection" makes the keys' disappearance a fresh event that
# happened this morning, which is both funnier and a better excuse --
# it explains why the speaker could not simply leave earlier.
ENTRY = (
    "Sorry I'm late: my alarm snoozed me, my coffee ghosted me, "
    "and my keys just entered witness protection."
)
CAP = 140


def main() -> None:
    text = ENTRY + "\n"
    assert len(text) <= CAP, f"{len(text)} chars exceeds cap {CAP}"
    assert "\n" not in ENTRY, "entry must be a single line"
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
