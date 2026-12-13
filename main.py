"""Write the one-line Bitcoin price call for the make.fun entry."""

from pathlib import Path

ENTRY = (
    "BTC $49,850 on Friday, Dec 18: ETF inflows ended a six-week "
    "outflow streak into a net-short futures book, so short covering "
    "extends the rebound."
)


def output_path() -> Path:
    graded = Path("/output/entry.txt")
    if graded.parent.is_dir():
        return graded
    return Path("entry.txt")


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip()
    output_path().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
