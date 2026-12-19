from pathlib import Path

# Cat out-of-office, jurisdiction mechanism. The cat has not
# delegated to a manager or a cactus; it has replaced the whole
# meeting system with naps and made the sunbeam the final court.
# Victim is anyone with a calendar invite, actor is the cat,
# consequence is a ruling no human can appeal or reschedule.
LINE = (
    "Out of office: all meetings are now naps. Disputes go to "
    "the sunbeam, whose ruling is final."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must fit the cap")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "sunbeam" not in LINE:
        raise ValueError("the court is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
