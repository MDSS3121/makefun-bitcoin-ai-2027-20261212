from pathlib import Path

LINE = (
    "By Dec 31, 2027, an AI agent will earn, hold and spend Bitcoin "
    "without a human approving each payment - 60% confidence, and "
    "its first invoice will be in sats."
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
