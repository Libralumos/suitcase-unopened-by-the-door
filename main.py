from pathlib import Path

ENTRY = "Day six by the front door, still zipped, I can smell your beach towel deciding whether this is home or just another layover."


def main() -> None:
    output_path = Path("/output", "entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
