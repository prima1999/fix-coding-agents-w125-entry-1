#!/usr/bin/env -S python3
"""Write a single system-prompt sentence that fixes coding agents.

The line targets three failure modes at once, in pasteable form:
a hallucinated API, a broken verification loop, and work left
unconfirmed with nobody saying so. It is written to the path
the bounty grades, /output/entry.txt, with no trailing newline, so
the file holds exactly the sentence and nothing else.
"""

from pathlib import Path  # standard library only, no third-party imports

SENTENCE = (
    "Verify every API call against the installed library's real docs before "
    "using it, run the tests before saying done, and list anything you "
    "could not confirm."
)  # the entry sentence, 155 characters long

OUTPUT_PATH = Path("/output") / "entry.txt"


def main() -> None:  # entry point
    """Create the output folder when needed, then write the sentence."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)  # never deletes /output
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")  # exact bytes, no newline


if __name__ == "__main__":  # run as a script
    main()  # write the entry
