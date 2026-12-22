# Fridge dating profile one-liner entry
import os

LINE = (
    "Single, cold on the outside, full of leftovers and commitment issues "
    "— swipe right if you can handle my expired yogurt phase."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
