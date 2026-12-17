import os

LINE = (
    "Darling, I told the church ladies you're single and handy. "
    "Expect casseroles and one widow with a leaking tap. Nana xx"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
