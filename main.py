"""Cat's Out-of-Office: one funny auto-reply line, written to /output/entry.txt."""

import os

LINE = (
    "Auto-reply: my human is on vacation, so I'm in charge \u2014 "
    "your urgent email will be sat on, then knocked off the desk "
    "in the order it annoyed me."
)


def verify(line=LINE):
    """Assert the gate rules: one line, 1-200 characters, non-blank."""
    assert isinstance(line, str), "entry must be a string"
    assert line.strip(), "entry must not be blank"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    return line


def main():
    line = verify()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
