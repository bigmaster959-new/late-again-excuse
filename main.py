"""Print one gloriously unconvincing excuse for showing up late."""

from pathlib import Path


EXCUSE = (
    "Sorry I'm late - my alarm clock went on strike, my cat crossed the "
    "picket line only to sit on my shoes, and I respected both decisions."
)

OUTPUT_FILE = Path("/output/entry.txt")


def main():
    line = " ".join(EXCUSE.split())
    if len(line) > 160:
        raise ValueError(f"Excuse is {len(line)} characters; limit is 160.")
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
