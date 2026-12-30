"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

The rider was left waving at the kerb, so the bus itself has to
explain: one sentence, told from behind the windscreen, with the
mirror, the pulled cord and the schedule it was chasing.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I saw you waving, but my mirror was full of a cyclist, "
    "someone had just pulled my cord for the next corner, and my "
    "schedule swore that if I stopped for every hopeful face I "
    "would never make the depot by lunch."
)
MAX_CHARS = 280
# The three pleas only the bus could make, in the order it makes them.
BUS_CUES = ("mirror", "cord", "schedule")


def check(entry: str) -> None:
    """Reject anything that is not one clean sentence from the bus.

    The contest asks for exactly one sentence, so the program is
    strict: a single trimmed line, 1-280 characters, one full stop
    at the very end, all three bus cues present, and the bus
    speaking for itself from the first words.
    """
    if "\n" in entry or "\r" in entry or "\t" in entry or entry != entry.strip():
        raise ValueError("one clean line only")
    # A stray "!" or "?" would smuggle in a second sentence's punch,
    # so the single full stop must be the only sentence terminator.
    if "!" in entry or "?" in entry:
        raise ValueError("one sentence only")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry out of range")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("one sentence only")
    for cue in BUS_CUES:
        if cue not in entry:
            raise ValueError(f"missing bus cue: {cue}")
    # The pleas must arrive in order: mirror, then cord, then schedule.
    if [entry.index(cue) for cue in BUS_CUES] != sorted(
        entry.index(cue) for cue in BUS_CUES
    ):
        raise ValueError("bus cues out of order")
    if "  " in entry:
        raise ValueError("no double spaces")
    if not entry.startswith("Sorry, I "):
        raise ValueError("the bus itself must speak")


def main() -> None:
    check(ENTRY)
    for target in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
