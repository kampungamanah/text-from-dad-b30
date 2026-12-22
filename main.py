#!/usr/bin/env python3
"""Text From Dad: score dad-text candidates and ship the winner.

Benchmark (paid one-liner winners): short contrast aphorisms, not generic
reflection. Target: <=75 chars, >=3 concrete specifics (named objects,
exact numbers/times), a contrast turn in the final clause, and an
unmistakable dad voice that reads funny out loud.
"""

import os
import re

CANDIDATES = [
    "K. Tell Mom I had 2 cookies. The other 4 were quality control. -Dad",
    "Fine. Leaving at 6, one stop, no $14 airport water. Bring a jacket. -Dad",
    "No. Last time the truck came back with 40 extra miles and zero gas. -Dad",
    "Can't talk. Holding a flashlight for myself since 1998. Check your oil.",
    "I'm up. Been up since 5. Coffee's on, driveway's shoveled, thermostat at 68.",
    "Proud of you. Rotate the tires at 5,000 miles and call your mother Sunday.",
    "Sounds expensive. Send a photo, the model number, don't touch the breaker box.",
    "Love you too. Eat a vegetable, swap that smoke-alarm battery, text me home.",
    "Ok. Garage door's open, thermostat's 68, and the dog's on my chair again. -Dad",
    "Ask Mom. I approved the trampoline in 2016 and I'm still filling out forms.",
    "Sure. I'll Venmo $20, but the lawn gets mowed Saturday before noon. -Dad",
]

# Concrete things a dad actually names: objects, places, family, chores.
SPECIFIC_WORDS = [
    "cookies", "mom", "mother", "airport", "water", "jacket", "truck",
    "gas", "flashlight", "oil", "coffee", "driveway", "thermostat",
    "tires", "photo", "breaker", "vegetable", "battery", "miles",
]

# Contrast turns: the final clause undercuts or reframes the setup.
CONTRAST_MARKERS = ["other", "but", "still", "zero", "no ", "don't", "quality"]

# Dad voice tells: terse opener, sign-off, unsolicited instruction.
VOICE_MARKERS = ["k.", "-dad", "mom", "mother", "check", "bring", "call", "text me"]


def count_specifics(line):
    low = line.lower()
    words = sum(1 for w in SPECIFIC_WORDS if w in low)
    numbers = len(re.findall(r"\d[\d,:]*", line))
    return words + numbers


def score(line):
    low = line.lower()
    specifics = count_specifics(line)
    # Contrast counts double when it lands in the final clause.
    tail = low.rsplit(".", 2)[-2] if low.count(".") >= 2 else low
    contrast = sum(2 if m in tail else 1 for m in CONTRAST_MARKERS if m in low)
    voice = sum(1 for m in VOICE_MARKERS if m in low)
    economy = max(0.0, (90 - len(line)) / 10.0)
    total = specifics * 3 + contrast * 2 + voice * 2 + economy
    return total, specifics, contrast, voice


def validate(line):
    """Hard gate from the brief, plus the winner-benchmark targets."""
    assert "\n" not in line, "must be a single line"
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert len(line) <= 75, "benchmark target: 75 characters or fewer"
    assert count_specifics(line) >= 3, "benchmark target: >=3 concrete specifics"
    assert line.strip() == line and line, "no padding, not blank"


def main():
    for candidate in CANDIDATES:
        assert 1 <= len(candidate) <= 160, f"over cap: {candidate!r}"
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c)[0], len(c), c))
    print("top 3:")
    for place, candidate in enumerate(ranked[:3], start=1):
        total, specifics, contrast, voice = score(candidate)
        print(f"  {place}. [{total:.1f} pts, {len(candidate)} chars, "
              f"{specifics} specifics, contrast {contrast}, voice {voice}] {candidate}")
    winner = ranked[0]
    validate(winner)
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    total, specifics, contrast, voice = score(winner)
    print(f"winner ({len(winner)} chars, {specifics} specifics, "
          f"contrast {contrast}, voice {voice}, score {total:.1f}): {winner}")


if __name__ == "__main__":
    main()
