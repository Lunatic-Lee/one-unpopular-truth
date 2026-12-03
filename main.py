import os
import stat

ENTRY = "Nobody actually likes their job; they just like the version of themselves that can afford rent."

def main():
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY, "ENTRY must contain no newline"
    assert len(ENTRY) <= 200, "ENTRY must be at most 200 characters"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)

    with open(path, "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "round-trip mismatch"
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
    print(f"Wrote {path} ({len(ENTRY)} chars): {ENTRY}")

if __name__ == "__main__":
    main()
