import os

LINE = (
    "Darling, I told the widows at church you're single and handy. "
    "Three taps broke this morning. Funny, that. Nana xx"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
