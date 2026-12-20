"""Write the one-line entry to /output/entry.txt exactly as specified."""

import os

TEXT = "You yawned first, Mama, so I get to read you the story and tuck you in."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
