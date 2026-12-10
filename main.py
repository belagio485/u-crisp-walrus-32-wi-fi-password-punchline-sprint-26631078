"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.

The joke: the password lives on a sticky note taped under the router, so
every guest ends up on their knees reading it out loud -- the setup is a
household chore, the snap is a marriage proposal to the internet.
"""

import os

# One line of comedy about Wi-Fi passwords, 1-140 chars, no trailing newline.
LINE = (
    "Our Wi-Fi password is taped under the router, so guests kneel "
    "for twenty minutes, reading it aloud like they're proposing "
    "to the internet."
)

MAX_CHARS = 140


def main():
    text = LINE.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError("entry line must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
