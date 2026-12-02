"""Drama Queen Houseplant -- make.fun one-liner entry.

Writes a single dramatic line, spoken by a houseplant nobody has
watered, to the grader's output file. The line is the plant's own
complaint about the neglect: 47 days without a drop, surviving on
spite, while its owner faithfully waters a plastic plant.
"""

import os
import sys


def build_entry_text():
    """Assemble the plant's complaint from its grievance parts.

    The grievance has three beats, in the judge's order: the neglect
    itself (47 days, no water), the wounded dignity (surviving on
    spite alone), and the turn at the end (the accusation that the
    owner watered the plastic plant twice).
    """
    days_without_water = 47
    survival_fuel = "spite alone"
    accusation = "you watered the plastic plant twice"
    return (
        "I have survived %d days on %s, and I would like the record "
        "to show %s." % (days_without_water, survival_fuel, accusation)
    )


def resolve_output_path():
    """Pick where the entry text goes, in the grader's own order.

    ENTRY_OUT wins when set (a file path, or a directory holding
    entry.txt); then MAKEFUN_OUTPUT_DIR; then the canonical
    /output/entry.txt. The working directory is only a last resort,
    used when the preferred target cannot be written at all.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def emit_entry():
    """Write the entry text to its resolved target and echo it."""
    text = build_entry_text()
    target = resolve_output_path()
    try:
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(text)
        target = fallback
    sys.stdout.write(text + "\n")
    sys.stdout.write("wrote %d chars to %s\n" % (len(text), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_entry())
