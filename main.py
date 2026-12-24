from pathlib import Path

ENTRY = "Fry the egg in chili crisp until the edges lace, spoon the hot oil over the yolk, and finish with flaky salt: crispy, runny, spicy, done."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
