"""Programmer Joke entry: writes one original one-line programmer joke
to /output/entry.txt. Offline and deterministic: the text is fixed."""

import os

JOKE = "I deployed on Friday at 5pm. The fix was one line. The postmortem was forty pages."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
