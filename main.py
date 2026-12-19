"""Dental Plan: an umbrella explains its retirement."""
import os

TEXT = (
    "I didn't vanish, I retired: you only call when it rains, "
    "leave me dripping in hallways, and once lent me to your "
    "cousin Greg. The wind offered dental."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()
