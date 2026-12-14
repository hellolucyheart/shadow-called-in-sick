"""Write one deadpan excuse for being late to /output/entry.txt.

The joke treats a shadow like an employee: it called in sick, and
the replacement process is where the delay happened. Bureaucratic
detail delivered flat is funnier than explaining the absurdity.
"""

import os

LINE = (
    "Sorry I'm late—my shadow called in sick, and HR sent a temp "
    "with no references."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert "shadow called in sick" in LINE
    assert "HR sent a temp" in LINE
    # Punchline last: the unvetted replacement shadow.
    assert LINE.endswith("with no references.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
