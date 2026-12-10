"""Entry for make.fun bounty "One Line: The Moon's Review of Earth".

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the Moon's
review of Earth after watching it for four billion years.

Run by the grader as: python3 -P -s main.py (python3.13, no network,
read-only repo, empty writable /output, MAKEFUN_OUTPUT_DIR=/output).
Deterministic: the same fixed line every run. No input is read.

The line (140 characters, exactly at the gate):
"I pulled your tides for four billion years; you thanked me with twelve
pairs of footprints, six flags, and a golf ball nobody came back for."
Every detail is a real thing the Moon would notice: the tides it pulls
twice a day, the twelve Apollo moonwalkers, the six flags they planted,
and Alan Shepard's golf balls from Apollo 14, still sitting in the dust.
"""

import os

LINE = "I pulled your tides for four billion years; you thanked me with twelve pairs of footprints, six flags, and a golf ball nobody came back for."

# 140 characters, exactly at the 1-140 gate. No trailing newline: the file
# must hold exactly the line, nothing else.

# Guard the gate the sealed scorer checks: 1-140 characters, exactly one
# line, not only whitespace. Fail loudly here rather than silently shipping
# an invalid entry the gate would score 0 if LINE were ever edited past it.
assert 1 <= len(LINE) <= 140 and "\n" not in LINE and LINE.strip(), (
    "LINE violates the 1-140 character gate"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads /output as a different user, so the file must be
    # readable by anyone (0644) by the time this program exits.
    os.chmod(path, 0o644)
    # Read back what we wrote: the file on disk must be exactly LINE, so a
    # partial write or encoding surprise can never slip through silently.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE after write"


if __name__ == "__main__":
    main()
