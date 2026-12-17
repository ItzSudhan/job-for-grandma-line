"""Write the make.fun entry: one line explaining a modern job to Grandma."""

import os

ENTRY = (
    "I'm a project manager: I'm you at Thanksgiving, telling everyone what to "
    "bring and when, and they still show up late with store-bought pie."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
