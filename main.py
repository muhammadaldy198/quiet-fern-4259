from pathlib import Path

LINE = 'My owner Andra left a "we need to talk" text to his brother unsent for 214 days. I got tired of watching it age, so I sent it at lunch. His brother replied: "Finally."'


def main() -> None:
    # ponytail: fixed line by design; the bounty grades this exact text, no generator needed.
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
