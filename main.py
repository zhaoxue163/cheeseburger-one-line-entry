import os

LINE = (
    "Toast a soft bun, sear a salted beef patty till sizzling, drape it in "
    "melty American cheese, then stack tangy pickles, minced onion, mustard "
    "and ketchup."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
