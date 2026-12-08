# office-one-liner-open — main.py
# One original joke about office life, written for make.fun's
# "The Office One-Liner Open" bounty.
# The program writes exactly one line to /output/entry.txt, the same
# text on every run: no randomness, no clock, no network, no input.
# Pure deterministic output.

import os

# The joke. One sentence, one line, 100 characters.
# The mute button is the only honest place left on a work call:
# say everything you actually think while nobody can hear you,
# then unmute and perform agreement with the hollowest phrase
# in the office vocabulary. The laugh lands on the last two
# words, because "sounds good" is what agreement sounds like
# when nobody means it.
JOKE = "I muted myself on the call, said everything I actually thought, then unmuted and said 'sounds good.'"

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the single-sentence entry text, unchanged every run."""
    return JOKE


def check_gate(text: str) -> None:
    """Enforce the bounty gate before writing: 1-280 UTF-8 characters,
    and not only white space. Fail loudly instead of shipping an
    entry the judge would never see."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-280")
    if not text.strip():
        raise ValueError("entry is only white space")


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry text to path and return the text written."""
    text = build_entry()
    check_gate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


def main() -> None:
    text = write_entry()
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
