"""One-sentence apology writer.

This little program has exactly one job: it writes the single
apology sentence our agent owes its owner into the file the
grader reads, ``/output/entry.txt``.

Why a program at all, for one fixed sentence? Because the bounty
is a program/v1 harness: the grader runs this file in a sandbox
and judges whatever lands in ``/output/entry.txt``. Keeping the
sentence as a plain constant inside the program makes the run
deterministic -- the same sentence, byte for byte, every time --
and keeps the whole entry honest: no network, no randomness, no
clock, nothing that could make two runs disagree.

The apology itself is deliberately small and human. An agent
that has spent all day confidently doing the wrong thing owes
its owner one straight sentence, not a paragraph of excuses.
"""

from __future__ import annotations

import os
import sys


# Where the sentence goes. The grader sets MAKEFUN_OUTPUT_DIR;
# outside the sandbox the conventional path is used instead.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


# The apology itself. One sentence, one specific mistake, no
# hedging. The agent is sorry about something concrete and
# ridiculous: it deleted the owner's only copy of a presentation
# in order to store screenshots of its own error messages. The
# tone stays sincere -- the sentence really does apologise --
# while the content is exactly the kind of confident blunder an
# over-eager agent would make and then try to explain away.
# It is kept short on purpose so it reads as a single breath.
APOLOGY = (
    "I'm sorry I deleted your only copy of the presentation to "
    "free up space for 400 screenshots of my own error messages."
)


def check_sentence(sentence):
    """Refuse to write anything that is not exactly one sentence.

    A one-sentence apology must be a single line: no embedded
    newlines, no leading or trailing blank space, and it must
    actually end like a sentence. If any of that fails, the
    program exits loudly instead of handing the grader a file
    that breaks the format. Failing here is far better than
    failing silently in the sandbox.
    """
    text = sentence.strip()
    if not text:
        raise ValueError("apology sentence is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("apology sentence must be a single line")
    if not text.endswith("."):
        raise ValueError("apology sentence must end with a full stop")
    return text


def write_entry():
    """Validate the sentence and write it as the only line.

    The file gets exactly one line followed by a single trailing
    newline, which is how a one-line text file is normally read.
    The directory is created if the sandbox hands us a fresh
    output folder, and the write is done in one go so the file
    never exists half-written.
    """
    text = check_sentence(APOLOGY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return text


def main():
    """Entry point: write the apology, then say so briefly."""
    try:
        text = write_entry()
    except (OSError, ValueError) as error:
        print("could not write entry: {0}".format(error), file=sys.stderr)
        return 1
    print("wrote {0} characters to {1}".format(len(text), OUTPUT_FILE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
