"""Monthly became minutely: a confession in 132 characters."""

import os

CONFESSION = (
    "I read '* * * * *' as monthly because every star looked important; "
    "43,199 extra runs later, I have learned humility—and rate limits."
)


def emit(destination="/output/entry.txt"):
    assert 1 <= len(CONFESSION) <= 140, "gate: 1 to 140 characters"
    folder = os.path.dirname(destination)
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION)
    return destination


if __name__ == "__main__":
    emit()
