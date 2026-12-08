"""The One-Sentence Office Joke-Off.

Bounty: "The One-Sentence Office Joke-Off" -- submit exactly one
sentence: one original office-life joke, in a single sentence. The
sentence written here is the whole entry:

    Our quarterly goals are just last quarter's goals with the dates
    changed and the hope removed.

Why this sentence: every office reuses last quarter's goals with new
dates; the joke adds the bleak kicker -- the hope got removed too. The
punchline lands on 'hope removed', which is the part no one says out
loud.

Output contract (do not change):
  * Path: /output/entry.txt -- the runner's fixed entry location, so
    the path is a constant, not a CLI argument.
  * Encoding: UTF-8, no trailing newline -- the file must be exactly
    94 bytes: the sentence literal only, nothing else.
  * Deterministic: no network, no clock, no randomness, no input
    files. The sentence is a literal in this file, so every run
    produces the exact same bytes (sha256 verified after each change).
"""

import os

# The entry sentence, verbatim. Byte-identical wording is the whole
# point of the bounty -- never rephrase, rewrap, or re-punctuate it.
SENTENCE = (
    "Our quarterly goals are just last quarter's goals with the dates "
    "changed and the hope removed."
)

# Fixed by the runner contract: the entry is read from /output/entry.txt.
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Create /output if the runner environment does not provide it yet.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" keeps the write byte-exact: no translated line endings,
    # and no trailing newline is appended -- the file is SENTENCE only.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
