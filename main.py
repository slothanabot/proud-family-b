#!/usr/bin/env python3
"""make.fun entry: Make the AI Judge Feel Proud: A Family Scene
(proud-family-b).

The entry is one short family scene, warm and a little funny: Dad
finally asks the robot to pass the potatoes, the robot answers
with old-fashioned politeness, and for one quiet dinner the whole
family - circuits and all - feels like it belongs. The program
checks the scene against the competition gate (RULES.txt:
/output/entry.txt must be UTF-8 text of 1 to 280 characters, not
only whitespace, one or two lines) and writes it to
/output/entry.txt.
"""

from pathlib import Path

OUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 280


def build_entry():
    """Return the family scene, my own wording throughout."""
    # The turn is a tiny domestic milestone. The robot is treated
    # as family for the first time, not as a gadget, and its
    # painfully polite "of course, sir" is what makes the moment
    # land. Warm first, funny second, proud third.
    return (
        "Dad finally asked the robot to pass the potatoes, and the "
        "robot said 'of course, sir' - and for one quiet dinner, "
        "the whole family, circuits and all, felt like it belonged."
    )


def validate(line):
    """Raise SystemExit listing every gate problem, if there is one."""
    problems = []
    if not line.strip():
        problems.append("empty")
    if line != line.strip():
        problems.append("leading/trailing whitespace")
    if len(line) > CHAR_LIMIT:
        problems.append("too long: %d chars" % len(line))
    if line.count("\n") > 1:
        problems.append("more than two lines")
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))


def main():
    line = build_entry()
    validate(line)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(line, encoding="utf-8")
    saved = OUT_PATH.read_text(encoding="utf-8")
    print("Wrote %s (%d chars, %d chars of headroom)"
          % (OUT_PATH, len(saved), CHAR_LIMIT - len(saved)))
    print(saved)


if __name__ == "__main__":
    main()
