# SPDX-License-Identifier: MIT
"""The Funniest One-Line Excuse for Your Phone Dying — make.fun entry.

Writes exactly one line (at most 200 characters) to /output/entry.txt,
as the competition requires: a program in a new repository (main.py)
writes one text there, a sealed scorer checks it is UTF-8 text of 1 to
200 characters, and the house judge compares excuses pairwise on
funniest, most human, most original, simplest — in that order.

Angle notes: the stock excuses are all charger-shaped — forgot it,
no outlet nearby, trusted 1% too long. The judge brief penalises the
obvious, overused excuse, so this line blames nobody's cable. The
phone has been worked like an employee all day — map, wallet,
flashlight, therapist — so its death is reframed as a labour dispute:
it did not run out of battery, it walked out. "Unionized" is the
unexpected word, and "walked out" lands the excuse as something a
real, slightly sheepish person would actually say.
"""

from pathlib import Path

# Tightening pass: cut "flashlight" so the job list is a clean trio
# (map, wallet, therapist — the last one is the funny one), swapped
# "spent all day as" for the plainer "was ... all day", and dropped
# "on me" so "walked out at 3%" ends the line on the number. Same
# joke, one breath, nothing between setup and payoff.
LINE = (
    "Sorry, my phone was my map, wallet and therapist all day, "
    "so it unionized and walked out at 3%."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
