# SPDX-License-Identifier: MIT
"""Write a one-line Yelp review by a game character rating its player."""

import os

LINE = (
    "★★☆☆☆ Spent two hours sculpting my cheekbones, then bolted a "
    "bucket over them for +2 armor. I do have a face. Allegedly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be one line"
    LINE.encode("utf-8")  # gate requires UTF-8 text
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
