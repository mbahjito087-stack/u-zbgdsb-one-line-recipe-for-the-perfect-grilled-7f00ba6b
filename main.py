#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich.

Draft notes (weighed while writing):
- Bread must be named: sourdough gives structure and tang.
- Cheese must be named and grated, not sliced, so it melts evenly
  edge to edge before the crust over-browns.
- Fat split: a whisper of mayo outside for even browning, butter
  in the pan for flavour -- one fat alone loses one of those.
- Heat must be low with concrete minutes per side; a lid minute
  finishes the melt without extra colour.
- Memorable trick: rest on a rack, not a plate, so steam cannot
  sog the crust you just built.
"""

LINE = (
    "Spread mayo thinly outside 2 sourdough slices, Dijon inside; "
    "fill 40g grated sharp cheddar + 20g Gruyere, fry in 1 tsp butter "
    "on low 3 min/side, lid on 1 min, rest 60s on a rack: crisp, never soggy."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(len(LINE))
    print(LINE)


if __name__ == "__main__":
    main()
