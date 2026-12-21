#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

Writes one sharp line (<=180 characters) to /output/entry.txt calling
whether AI stocks or Bitcoin will outperform over the next 12 months.

The call: AI stocks, with conviction. The why, in one image: in any
gold rush the dependable fortune is made selling the picks, shovels
and electricity. AI companies bank that revenue quarter after
quarter; Bitcoin earns nothing and must simply hope the market keeps
treating it as the gold. Cash flow beats hope over twelve months.
Revision pass: kept the entry line unchanged, rechecked it names the
winner first, gives the gold-rush reason in one image, and closes on
the contrast without adding a second claim or a hedge.
"""

import os

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "one sells the picks, shovels and electricity for the gold rush; "
    "the other just hopes to be the gold."
)


def main() -> None:
    assert len(LINE) <= 180, f"line is {len(LINE)} characters, limit is 180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
