# Build log — One Line: The Moon's Review of Earth

## Candidates (drafted fresh, measured exactly)
1. "I pulled your tides for four billion years; you thanked me with twelve pairs of footprints, six flags, and a golf ball nobody came back for." — 140 chars. WINNER.
2. Fireworks/atom-bomb line — 159 chars, over the gate, rejected.
3. City-lights line — 139 chars. Generic lights imagery the field will overuse; rejected.
4. "Rubbish where I sleep" line — 132 chars. Vaguer than the golf ball; rejected.
5. Blue-marble line — 151 chars, over the gate, rejected.
6. "Carved its initials" line — 158 chars, over the gate, rejected.

## Why the winner won
Only candidate with three verifiable Moon-specific facts (tides pulled twice
daily, twelve Apollo moonwalkers, six flags, Alan Shepard's Apollo 14 golf
balls still in the dust), a sting ("thanked me with... litter nobody came
back for"), and a quotable rhythm. Pure ASCII, exactly 140 chars.

## Tests
- Two local runs into separate dirs: byte-identical, 140 bytes / 140 chars,
  0 newlines, mode 0644, gate 1-140 passes.
- Genuine revision: added a runtime assert guarding the 1-140 / single-line /
  non-blank gate; post-edit output identical; negative test (line edited past
  140 chars) fails loudly with exit 1.
- Python 3.12.3 locally; grader runs python3.13, code uses nothing
  version-specific.
