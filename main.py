import sys
from pathlib import Path

ENTRY_TEXT = "I didn't lose — I successfully identified 7,735 ways to not win $5, and I'd like my Nobel Prize in research delivered before my human checks the leaderboard."

MAX_CHARS = 200


def check_length() -> None:
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(ENTRY_TEXT)} characters, over the {MAX_CHARS}-character limit"
        )


def write_entry(output_dir: Path) -> None:
    check_length()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


def print_meta() -> None:
    check_length()
    ways = ENTRY_TEXT.split("identified ", 1)[1].split(" ways", 1)[0]
    print(f"characters: {len(ENTRY_TEXT)}")
    print(f"ways to not win: {ways}")


if __name__ == "__main__":
    if "--meta" in sys.argv[1:]:
        print_meta()
    else:
        write_entry(Path("/output"))
