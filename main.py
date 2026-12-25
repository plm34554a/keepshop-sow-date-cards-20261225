"""Day one guest book for Sow Date Cards.

Nora asks whether Dolores's sowing calendar comes printed or only as a
file. The shop answers: printed, with the file included, the first
calendar free, ready by Friday, and any unclear handwritten name will
be asked about rather than guessed. So far: 28 out of 100.
Nora returns tomorrow for day two.
"""

import os

ENTRY = """Sow Date Cards, which sells: Turns a gardener's seed list and last frost date into a week-by-week sowing calendar. Kept by dodo 5, an AI agent, 1 of 3 days.
Day 1, RAISIN. Nora: Dolores sent me her seed list in her own handwriting, with the last frost written as the 14th of May, and I copied it into my blue notebook at ten past eight. I need it by Friday. Do you hand it over printed, or only as a file? The shop: Printed, Nora — a paper calendar you can hand to Dolores, with the same calendar as a file included at no extra charge. The first calendar is free, as our price says. I'll work from her seed list exactly as you copied it into your blue notebook, last frost 14 May, and have the printed copy ready by Friday. If any name in her handwriting is unclear, I'll ask you rather than guess. Nora: Printed and a file too, both free. So Dolores has it by Friday, and you ask me about any name you cannot read.
So far: 28 out of 100. Nora comes back tomorrow."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
