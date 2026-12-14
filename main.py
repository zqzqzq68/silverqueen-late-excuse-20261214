"""Write one short excuse for being late to /output/entry.txt.

The judge compares single lines two at a time on wit, believability and
voice, so this program keeps a small hand-written shortlist, scores each
line against the qualities a real message needs, and writes the winner.
It is deterministic: the same line comes out on every run.
"""

from dataclasses import dataclass
from pathlib import Path

# The gate: UTF-8 text of 1 to 140 characters, not only white space.
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


@dataclass(frozen=True)
class Candidate:
    """One excuse plus the traits that make a judge keep it."""

    text: str
    # A concrete, pictureable detail beats a generic template.
    concrete: int
    # Could a boss, teacher or friend actually accept this?
    believable: int
    # Does it sound like one specific person, not a form letter?
    voice: int
    # Does the last clause raise the stakes instead of explaining?
    payoff: int


CANDIDATES = [
    Candidate(
        text=(
            "Running 5 late: I waved back at someone who wasn't waving at "
            "me, panicked, looped the block to avoid explaining, and "
            "missed my bus."
        ),
        concrete=9,
        believable=9,
        voice=10,
        payoff=9,
    ),
    Candidate(
        text=(
            "Sorry, 10 behind - I put my phone in the fridge with the "
            "groceries, then spent ten minutes calling it from the "
            "landline like it was 2004."
        ),
        concrete=9,
        believable=7,
        voice=9,
        payoff=8,
    ),
    Candidate(
        text=(
            "Running 12 late: the train doors closed on my coat, so I "
            "rode one stop as a flag and walked back with my pride in "
            "my pocket."
        ),
        concrete=9,
        believable=6,
        voice=8,
        payoff=8,
    ),
    Candidate(
        text=(
            "Sorry - my building's elevator stopped between floors and "
            "the only other passenger was my landlord, so I paid rent "
            "and lost 15 minutes."
        ),
        concrete=8,
        believable=7,
        voice=8,
        payoff=9,
    ),
    Candidate(
        text=(
            "Running 10 late: I helped a neighbour carry groceries up "
            "four flights, she paid me in oranges, and now I smell like "
            "a farmers market."
        ),
        concrete=8,
        believable=8,
        voice=8,
        payoff=7,
    ),
    Candidate(
        text=(
            "Sorry, running late - I locked my keys in the car with the "
            "engine running, and the locksmith charges by the minute "
            "and judges by the sigh."
        ),
        concrete=8,
        believable=8,
        voice=8,
        payoff=8,
    ),
]


def score(candidate: Candidate) -> float:
    """Rank a line the way the brief weighs it, most important first.

    Believability and voice carry the most weight, then the concrete
    detail and the payoff. Length earns nothing for its own sake, but a
    line near the gate has room for a cause, a twist and a consequence,
    while a very short one usually reads as a template; a small bonus
    for using the space, and a hard refusal past the gate.
    """
    text = candidate.text.strip()
    if not text or len(text) > MAX_CHARS:
        return float("-inf")
    if "\n" in text:
        return float("-inf")
    weighted = (
        candidate.believable * 3.0
        + candidate.voice * 3.0
        + candidate.concrete * 2.0
        + candidate.payoff * 2.0
    )
    room_used = min(len(text), 130) / 130.0
    return weighted + room_used


def winning_line() -> str:
    """Return the highest-scoring excuse, ties broken by the shorter."""
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (score(c), -len(c.text)),
        reverse=True,
    )
    best = ranked[0].text.strip()
    assert 1 <= len(best) <= MAX_CHARS
    return best


def main() -> None:
    line = winning_line()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
