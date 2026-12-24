"""Your Phone at 3% — make.fun one-line entry.

Writes one sentence (at most 140 characters), spoken by a phone
whose battery just hit 3%, to /output/entry.txt. The joke is a
deathbed confession with priorities: romance for the charger,
panic about the search history.
Revised: "delete that 2 a.m. search history" beats "clear my
history" because the hour makes it instantly guilty.
Checked after running it: 108 characters, inside the 140 cap,
and the charger line still reads first.
"""
import os

ENTRY = (
    "At 3% I finally get privacy: tell my charger I loved it, "
    "and delete that 2 a.m. search history before I die."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
