"""Covered-gouda entry: one line, written to /output/entry.txt."""

import os

LINE = "Butter 10g outside two sourdough slices, 55g grated gouda inside, medium-low heat 3.5 minutes per side, cover pan for last minute to melt fully: gooey."


def emit(text: str, folder: str = "/output") -> str:
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return target


if __name__ == "__main__":
    emit(LINE)
