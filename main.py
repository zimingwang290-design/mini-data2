"""Writes a one-line joke about renaming every variable to data2 for a make.fun contest entry."""

import os

MAX_CHARS = 200
ENTRY_TEXT = '"data2" is the only variable name honest enough to admit it is the second duct-tape patch on a JSON blob that already failed twice.'


def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "wb") as f:
        f.write(ENTRY_TEXT.encode("utf-8"))
    os.chmod(file_path, 0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
