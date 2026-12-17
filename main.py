from pathlib import Path

# The cat's auto-reply: human on vacation, cat is not, and
# your email has been knocked off the desk.
LINE = (
    "Auto-reply: my human is on vacation. I am not. I have "
    "knocked your email off the desk and will not pick it up."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "desk" not in LINE:
        raise ValueError("the email stays off the desk")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
