"""One Sentence, One Unpopular Truth — make.fun entry.

The entry is a single sentence that states an uncomfortable truth about
work: people do not love their jobs, they love the life their paycheque
makes possible. This script writes that sentence to /output/entry.txt
exactly as it is, with no trailing newline, and guards every property
the competition gate checks.
"""

import os
import stat

ENTRY = "Nobody actually likes their job; they just like the version of themselves that can afford rent."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Basic shape guards: a real, single-line entry within the gate limits.
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline"
    assert len(ENTRY) <= 200, "ENTRY must be at most 200 characters"

    # Competition-specific guards: exactly one sentence, one period.
    assert ENTRY.count(".") == 1, "ENTRY must contain exactly one sentence-ending period"

    # Encode once and check the byte length matches the character count
    # (this line is pure ASCII, so both are 95).
    data = ENTRY.encode("utf-8")
    assert len(data) == 95, f"ENTRY must encode to 95 bytes, got {len(data)}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte identical, with the right mode.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == data, "written file does not match ENTRY byte-for-byte"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"

    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
