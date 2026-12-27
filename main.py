"""Wi-Fi Drops at 99 Percent: the router's one-line excuse."""

import os

LINE = "Per policy, the final 1% is reserved for users who have shown a little patience."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
