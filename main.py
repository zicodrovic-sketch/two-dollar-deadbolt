"""A one-sentence excuse entry: at the yard sale, my keys haggled over a lamp, bought it, then locked themselves in — visible through the window with a $2 sticker on the deadbolt."""

import os

ENTRY = "At 4:03 during the block's yard sale, my keys haggled over a lamp, bought it, then locked themselves in; through the window I can see a $2 sticker on the deadbolt."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()