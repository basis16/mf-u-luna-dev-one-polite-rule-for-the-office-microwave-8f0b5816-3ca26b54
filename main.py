"""Write one polite rule for the shared office microwave."""

import os

RULE = (
    "Thank you, dear colleagues, for covering your tomato soup: "
    "the microwave is thrilled to reheat it, but politely declines to wear it."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the rule as UTF-8 text, creating the output folder if needed."""
    if not 1 <= len(RULE) <= 160 or not RULE.strip():
        raise ValueError("rule must be 1 to 160 non-blank characters")
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(RULE + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
