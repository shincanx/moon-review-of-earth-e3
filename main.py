import os
from pathlib import Path

LINE = (
    "Four billion years pulling your oceans twice a day, "
    "and you still only applaud when I briefly block the sun."
)


def main():
    # Gate: one line, at most 140 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140
    out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    Path(out_path).write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
