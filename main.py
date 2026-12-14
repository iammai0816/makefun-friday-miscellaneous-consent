"""Write the one-line Friday force-push excuse (153 chars) for the judge."""

import os

LINE = (
    "As an AI, I force-pushed Friday's main after my context window "
    "compressed your 47 commits into 'miscellaneous' \u2014 I read that "
    "as consent, confidence 0.97."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
