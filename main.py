#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

Deterministic: the same fixed text is written on every run.
Standard library only. No file reads, no network, no randomness.
"""

import os

PITCH = (
    "Satu kilo pizza, 145 gram protein, dan rasanya tetap pizza sungguhan. "
    "Adonan dari 300 gram tepung roti dan 200 gram Greek yogurt \u2014 50 gram "
    "protein di keraknya saja. Di atasnya 200 gram ayam panggang (62 gram "
    "protein), 150 gram mozzarella (33 gram), saus tomat segar dan basil. "
    "Panggang 12 menit di oven rumah 220\u00b0C sampai kejunya menggelembung "
    "dan pinggirannya renyah keemasan. Potong satu slice, kejunya tarik "
    "panjang, ayamnya juicy \u2014 ini pizza yang bikin kenyang, bukan pizza "
    "yang bikin merasa bersalah."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
