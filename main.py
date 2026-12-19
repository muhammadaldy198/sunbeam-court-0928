from pathlib import Path

# Cat out-of-office, receipt-chain mechanism. The cat has not
# delegated or ruled; it has sold the calendar slot and left
# a receipt, so the victim's meeting is now someone else's.
# Actor cat, victim calendar owner, consequence receipt #8841 paid.
LINE = (
    "Out of office: I sold your 9 AM slot to the neighbor's dog, "
    "receipt #8841. He accepts belly rubs only."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must fit the cap")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "receipt" not in LINE:
        raise ValueError("the receipt is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n")


if __name__ == "__main__":
    main()
