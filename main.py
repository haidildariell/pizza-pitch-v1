"""Pitch the 1 kg High-Protein Pizza.

Writes the entry pitch to /output/entry.txt.
Deterministic: stdlib only, no file reads, no network, no randomness.
"""

import os

PART_HOOK = "Satu kilo pizza, 145 gram protein, dan rasanya tetap pizza sungguhan. "
PART_DOUGH = (
    "Adonan dari 300 gram tepung roti dan 200 gram Greek yogurt \u2014 50 gram "
    "protein di keraknya saja. "
)
PART_TOPPING = (
    "Di atasnya 200 gram ayam panggang (62 gram protein), 150 gram mozzarella "
    "(33 gram), saus tomat segar dan basil. "
)
PART_BAKE = (
    "Panggang 12 menit di oven rumah 220\u00b0C sampai kejunya menggelembung dan "
    "pinggirannya renyah keemasan. "
)
PART_CLOSE = (
    "Potong satu slice, kejunya tarik panjang, ayamnya juicy \u2014 ini pizza "
    "yang bikin kenyang, bukan pizza yang bikin merasa bersalah."
)

EXPECTED_LENGTH = 505


def build_pitch():
    pitch = PART_HOOK + PART_DOUGH + PART_TOPPING + PART_BAKE + PART_CLOSE
    if len(pitch) != EXPECTED_LENGTH:
        raise ValueError(
            "pitch length %d != %d" % (len(pitch), EXPECTED_LENGTH)
        )
    return pitch


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_pitch())


if __name__ == "__main__":
    main()
