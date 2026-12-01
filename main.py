"""Write the funniest deadline excuse to entry.txt.

Pure standard library, fully deterministic, no network, no clock,
no randomness. The excuse is a single fixed line in a deadpan
status-line voice: a train breakdown, an apologetic driver, and a
deadline missed together.
"""

import os

ENTRY = (
    "Status: train broke down between stations. "
    "Driver apologized so often we missed the deadline together."
)

# Kit gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 120


def main() -> None:
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, "
            f"outside the {MIN_CHARS} to {MAX_CHARS} gate"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
