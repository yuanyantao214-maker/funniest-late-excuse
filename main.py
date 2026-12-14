"""Funniest late excuse entry for make.fun.

Leaving on time was never the problem. The keys had other
plans, and the couch cushions were happy to hide them for
one last reunion tour.
"""

import os

HIDING_SPOT = "couch cushions"
EXCUSE = (
    "I left on time, then my house keys staged a reunion "
    "tour with the couch cushions."
)
OUTPUT_NAME = "entry.txt"


def build_excuse():
    """Return the late excuse exactly as written."""
    return EXCUSE


def normalise_spaces(text):
    """Collapse repeated whitespace into single spaces."""
    return " ".join(text.split())


def check_excuse(line):
    """Reject an empty or multi-sentence excuse."""
    cleaned = normalise_spaces(line)
    if not cleaned:
        raise ValueError("no excuse was offered")
    if cleaned.count(".") != 1:
        raise ValueError("one sentence only, please")
    if HIDING_SPOT not in cleaned:
        raise ValueError("the cushions must take the blame")
    return cleaned


def output_folder():
    """Where the harness expects the entry file to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def save_excuse(line):
    """Write the checked excuse plus a trailing newline."""
    path = os.path.join(output_folder(), OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def excuse_length(line):
    """Characters in the finished excuse, for a sanity check."""
    return len(line)


def main():
    line = check_excuse(build_excuse())
    assert excuse_length(line) == 81
    save_excuse(line)
    print(line)


if __name__ == "__main__":
    main()
