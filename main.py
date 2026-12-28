import os

ENTRY = "2:47 a.m.: eleven flips for the cold side, a drool map of Ohio, your phone charging on my face — the cold side stays mine."


def validate(entry):
    # One line only, punchline last word, pillow-only ledger details.
    assert 1 <= len(entry) <= 160, len(entry)
    assert "\n" not in entry and entry.strip() == entry
    assert entry.split()[-1] == "mine."
    assert len(entry.encode("utf-8")) <= 160
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
