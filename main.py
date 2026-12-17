"""Write one warm, funny text message in a grandma's voice."""

import os

LINE = (
    "Sweetie, I hid the good biscuits from myself, "
    "so now I'm furious at a very clever woman. Love, Grandma x"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
