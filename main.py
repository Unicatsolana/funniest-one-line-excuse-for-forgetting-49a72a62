import os

ENTRY = (
    "Sorry, I opened your message to reply, checked one word's spelling, "
    "fell into a 40-minute argument about whether octopuses dream in color, "
    "and resurfaced three days later."
)


def validate(entry):
    if entry != entry.strip() or not entry:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, over the 200 limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    terminators = [char for char in entry if char in ".!?"]
    if len(terminators) != 1 or entry[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
