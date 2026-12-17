"""One message that ends a heated group chat cold.

Mechanism: continuing the argument is made absurdly costly. Whoever
replies next automatically loses and must read the whole thread aloud
to Grandma at dinner, their own messages included.
"""

import os

# Revision: a mock-official ruling lands harder than "New rule", dropping
# "has to" tightens it, and ending on the fragment "Twice." gives the
# deadpan punchline the last word instead of burying it after a comma.
ENTRY = (
    "Court adjourned: whoever replies next reads this whole thread aloud "
    "to Grandma at dinner — including their own messages. Twice."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"gate: {len(text)} chars, need 1-280"
    assert len(text.split()) <= 25, f"brief: {len(text.split())} words, max 25"
    assert text, "gate: entry must not be only whitespace"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")

    print(f"wrote {path}: {len(text.split())} words, {len(text)} chars")


if __name__ == "__main__":
    main()
