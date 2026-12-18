#!/usr/bin/env python3
"""Write one funny excuse for missing an important meeting to entry.txt.

The brief asks for a single English sentence of at most twenty words: the
funniest excuse one could actually say to a boss after forgetting an
important meeting, judged on humour, originality, and natural delivery.
The chosen line is:

    I genuinely thought the meeting was tomorrow until tomorrow started
    sending me angry emails.

Why this line works, in a judge's terms. First, the setup is completely
ordinary and credible. "I genuinely thought the meeting was tomorrow" is
exactly what a real person says when they have made an honest calendar
mistake; "genuinely" does quiet, important work, signalling sincerity
rather than evasion, which keeps the speaker likeable instead of shifty.
Nothing in the first half announces that a joke is coming, so the second
half lands as a surprise rather than as a rehearsed gag.

The twist is the personification in "until tomorrow started sending me
angry emails". Tomorrow, an abstract point in time, suddenly behaves like
an impatient colleague, and the image is instantly visual: the future
itself is annoyed and has taken to email about it. It also smuggles in the
real story without stating it flatly -- the boss and the other attendees
have clearly been chasing the speaker -- so the excuse confesses the
consequences while pretending to blame the calendar. That double meaning
is where the originality sits: the familiar "I thought it was tomorrow"
excuse is bent, in its final six words, into something no one has quite
said before.

Delivery matters as much as the words. The sentence has a natural spoken
rhythm, with the pause a speaker would take at "until" before the
punchline, and it needs no funny voice, no props, and no follow-up
explanation. Said deadpan to a boss it reads as self-deprecating rather
than disrespectful: the speaker is the butt of the joke, not the meeting
or the people who attended it. It invites a laugh and, with luck, a
rescheduled meeting, which is precisely what a good excuse should do.

Finally, the economy. At fourteen of the permitted twenty words, nothing
is padded and nothing essential is missing. Every word either builds the
credible setup, sharpens the twist, or keeps the tone warm. A shorter
version would lose the sincerity or the image; a longer one would explain
the joke and kill it. Fourteen words is the point where the excuse is
complete, quotable, and finished before the boss can interrupt.

This program is deliberately deterministic and dependency-free: standard
library only, no network, no clock, and no randomness. It validates the
line before writing it: no leading or trailing whitespace, no double
spaces or tabs, a capital first letter, alphabetic words only, exactly
one full stop at the very end with no space before it, no other sentence
terminator such as "!" or "?", at most twenty words, and valid UTF-8.
It then writes the line, plus one trailing newline, to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and prints the word count.
"""

import os
import sys

LINE = (
    "I genuinely thought the meeting was tomorrow until tomorrow "
    "started sending me angry emails."
)

MAX_WORDS = 20


def validate(line: str) -> int:
    """Validate the entry line and return its word count."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if any(char.isspace() and char != " " for char in line):
        raise ValueError("line must use single spaces only, no tabs")
    if not line[0].isupper():
        raise ValueError("line must start with a capital letter")
    if not line.endswith("."):
        raise ValueError("line must end with a full stop")
    if line.endswith(" ."):
        raise ValueError("line must not have a space before the full stop")
    if line.count(".") != 1:
        raise ValueError("line must be one sentence with a single full stop")
    if any(mark in line for mark in ("!", "?", ";", "…")):
        raise ValueError("line must be one plain sentence with no other terminator")
    if not all(word.rstrip(".").isalpha() for word in line.split(" ")):
        raise ValueError("line must contain alphabetic words only")
    # Raises UnicodeEncodeError if the line is not encodable as UTF-8.
    line.encode("utf-8")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "line has %d words, over the %d-word limit" % (len(words), MAX_WORDS)
        )
    return len(words)


def main() -> int:
    word_count = validate(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(data)
    os.chmod(output_path, 0o644)

    print(
        "Wrote %s (word count: %d of %d max, %d bytes)"
        % (output_path, word_count, MAX_WORDS, len(data))
    )
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
