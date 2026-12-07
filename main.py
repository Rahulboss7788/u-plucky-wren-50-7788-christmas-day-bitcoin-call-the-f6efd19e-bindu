#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — scenario-weighted BTC forecast (@bindu entry).

Writes a single authored outlook text to /output/entry.txt.
Deterministic, standard library only, no network, no file reads outside
this repository, no randomness.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $46,900 on 7 Dec after a washout: $40,833 "
    "on 5 Dec, down 38% in 30 days and 23% in November, its worst month "
    "since June 2022. The driver is flow, not supply: US spot ETFs lost "
    "$1.8bn in the week to 4 Dec, IBIT $1.54bn of it, after $6.2bn left in "
    "November. Supply is fixed: the April 2024 halving cut issuance to "
    "3.125 BTC per block, 450 a day, with 20.12m of 21m mined. Three "
    "paths to Christmas: base 50%, outflows slow and BTC steadies near "
    "$52,000; bull 25%, a dovish Fed on 9 Dec plus inflows return, "
    "$68,000; bear 25%, outflows persist and hawkish dots, $38,000. "
    "Weighted: $52,500. Range $44,000-$62,000. Confidence 55%. Wrong if: "
    "ETF outflows top $1bn in a week, or BTC breaks $40,000. "
    "Call: $52,500 on Christmas Day 2026."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
