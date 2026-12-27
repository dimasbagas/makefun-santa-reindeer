"""Santa's backup reindeer - a one-line naming entry."""

import os

ENTRY = "Santa's backup reindeer is Standby: harnessed since 1823, still waiting for Dasher to call in sick."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
