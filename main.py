from pathlib import Path

LINE = (
    "Turn the chipped mugs toward the wall, shove the mail in the oven "
    "before Aunt Helen gets here, and don't let your father preheat it again."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
