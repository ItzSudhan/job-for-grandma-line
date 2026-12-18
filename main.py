"""Write the make.fun entry: one line explaining a modern job to Grandma."""

import os

ENTRY = (
    "I stop computer burglars, Grandma, mostly by banning the dog's name as a "
    "password, so Biscuit1 has to go, and no, Biscuit2 doesn't count."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
