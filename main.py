"""Write the make.fun entry: one line explaining a modern job to Grandma."""

import os

ENTRY = (
    "I'm a podcaster: I talk into a microphone for an hour like you on the "
    "phone with Aunt Linda, except strangers choose to listen."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
