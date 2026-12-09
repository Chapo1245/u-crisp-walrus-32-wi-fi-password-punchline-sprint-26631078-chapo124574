#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — "Same Sticky Note".

Writes one one-liner joke about Wi-Fi passwords to /output/entry.txt.
The line is 102 characters, a single line, UTF-8.
"""

import os

ENTRY = "We never reset the router \u2014 the new password would just end up on the same sticky note as the old one."
# The em dash is the joke's timing: setup, beat, then the snap that the reset changes nothing.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
