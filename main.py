"""One GPS line for a driver who is completely lost.

The joke is the unit's cheerful confidence: it knows the arrival
minute to the digit and has not yet picked where "there" is.
"""

import os

LINE = "You will arrive at 6:42, at a destination I will choose when we get there."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
