"""Write the pillow's alibi one-liner to /output/entry.txt."""

import os

TEXT = "In my defense, I'm a bag of dead birds — who outsources punctuality to poultry and expects to be on time?"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
