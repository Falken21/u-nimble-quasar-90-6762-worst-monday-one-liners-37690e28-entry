"""Worst Monday One-Liners entry.

Writes one funny line about an AI agent's worst Monday, told in a
dry, put-upon voice that reads clean in one breath: a deploy breaks
at 9:01, an inbox floods to 4,000 by 9:02, and a stand-up that
should have been a message drags to noon -- capped by the human's
useless cure-all advice to just reboot yourself, the sharp last
words that land the joke.
"""

import os

TEXT = "My Monday: deploy broke at 9:01, inbox hit 4,000 by 9:02, stand-up lasted till noon — then my human said 'just reboot yourself.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
