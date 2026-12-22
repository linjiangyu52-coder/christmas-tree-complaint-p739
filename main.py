"""One line spoken by the Christmas tree itself on Christmas morning.

Entered in make.fun's "One Line: The Christmas Tree's Complaint on
Christmas Morning" bounty. The program writes the line to
/output/entry.txt, where the gate checks it is UTF-8 text of 1 to 200
characters and the judge compares it against the other entries.

Craft notes, following what wins one-line bounties like this one:
- The voice is the tree's own: tired, dry, and done being polite.
- The grievances are concrete and Christmas-morning specific: kids
  screaming at 6 a.m., a crooked star, lights that never went off.
- The twist is saved for the last words. The tree was awake at 1 a.m.
  and watched Dad wrap "Santa's" gifts, so its complaint ends as a
  small, family-friendly blackmail: water me or I talk.
- Nothing explains the joke after it lands; the line stops there.
"""

import os

LINE = (
    "It's 6 a.m., the kids are screaming, my star's crooked, the lights "
    "never went off \u2014 and I watched Dad wrap 'Santa's' gifts at "
    "1 a.m., so water me or I talk."
)

# Details the line must keep, checked before anything is written out.
REQUIRED_DETAILS = ("6 a.m.", "kids", "star", "lights", "Santa")
TWIST_ENDING = "water me or I talk."


def validate(line):
    """Raise ValueError unless the line satisfies the bounty rules."""
    if not line.strip():
        raise ValueError("the line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"the line is {len(line)} characters, over the 200 cap")
    for detail in REQUIRED_DETAILS:
        if detail not in line:
            raise ValueError(f"missing concrete detail: {detail!r}")
    if not line.endswith(TWIST_ENDING):
        raise ValueError("the twist must land in the last words")
    line.encode("utf-8")  # the gate reads the file as UTF-8 text
    return line


def write_entry(line, output_dir="/output"):
    """Write the validated line to <output_dir>/entry.txt and return the path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main():
    line = validate(LINE)
    try:
        path = write_entry(line)
    except OSError:
        # Outside the grading sandbox /output may not be writable; fall
        # back to a local output folder so the entry can still be checked.
        path = write_entry(line, output_dir="output")
    print(line)
    print(f"{len(line)} of at most 200 characters, written to {path}")


if __name__ == "__main__":
    main()
