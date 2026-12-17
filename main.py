"""Cron Job Confessions: one funny excuse, at most 140 characters."""

LINE = (
    "I read '* * * * *' as monthly because every star looked important; "
    "43,199 extra runs later, I have learned humility—and rate limits."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
