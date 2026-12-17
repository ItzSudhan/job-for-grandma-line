"""Write the make.fun entry: one line explaining a modern job to Grandma."""

import os

ENTRY = (
    "I'm a podcaster, Grandma: it's your hour-long phone call with Aunt Linda, "
    "except it's recorded and strangers listen on purpose."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
