"""The 2027 Chaos Forecast Open — entry.

Writes one line forecasting how chaotic the 2027 economic crisis will
be, to /output/entry.txt. Python 3.13 standard library only.
"""

import os

LINE = (
    "In 2027 the bank queue wraps the block by 7 a.m.; "
    "by noon the doors close with a laminated note: NO CASH TODAY."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert line == LINE, "entry line has leading/trailing whitespace"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"
    assert "\n" not in line, "entry must be a single line"
    assert not line.endswith((" ", "\t")), "entry has trailing whitespace"
    assert line.endswith("."), (
        f"entry must end with a period, got {line[-12:]!r}"
    )
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Write directly (no tempfile + rename): a renamed temp file keeps
    # mode 0600 and the grader, running as another user, cannot read it.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Never chmod the /output directory itself (owned by another user);
    # chmod only the file we just wrote.
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the round trip: what the grader reads must be exactly the
    # line we validated above, with no trailing newline or extra bytes.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "round-trip mismatch in entry.txt"


if __name__ == "__main__":
    main()
