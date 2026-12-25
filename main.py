"""Empty Mug, 3 PM: The Refill Text.

Writes the mug's one text message to /output/entry.txt.
"""

import os

TEXT = (
    "3pm. Empty, yet you've lifted me on 3 calls to look thoughtful. "
    "At 2:52 your manager nodded back and gave me an action item. "
    "Refill me; my follow-up's at 4."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main():
    # Gate: UTF-8 text of 1 to 159 characters, not only whitespace.
    assert TEXT.strip(), "entry text must not be only whitespace"
    assert 1 <= len(TEXT) <= 159, f"entry text is {len(TEXT)} chars, gate is 1-159"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
