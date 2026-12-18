"""Not His Assistant — I'll Sleep on Both: a cat's out-of-office reply."""

import os

LINE = (
    "My human's on vacation. I'm not his assistant; I'm why he needed one. "
    "Leave a message and a warm laptop. I'll sleep on both."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
