#!/usr/bin/env python3
"""One-line entry: the funniest excuse for missing a meeting.

Judge-first: one English sentence, exactly 20 words, something a
real employee could actually say to a boss. Writes the line to
entry.txt and line.txt next to this file and into $OUTPUT_DIR
when set, and prints it to stdout.
"""
import os

LINE = (
    "Sorry I missed it — I was in a meeting about why we have "
    "too many meetings, and it ran long."
)


def main():
    assert len(LINE.replace("—", " ").split()) <= 20
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "entry.txt"),
               os.path.join(here, "line.txt")]
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets.append(os.path.join(out_dir, "entry.txt"))
        targets.append(os.path.join(out_dir, "line.txt"))
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
