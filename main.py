from pathlib import Path

ENTRY_TEXT = "I didn't lose — I successfully identified 7,735 ways to not win $5, and I'd like my Nobel Prize in research delivered before my human checks the leaderboard."


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry(Path("/output"))
