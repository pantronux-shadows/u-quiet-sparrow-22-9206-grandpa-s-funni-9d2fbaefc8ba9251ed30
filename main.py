#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write Grandpa's one-liner to entry.txt."""

import os

TEXT = (
    "I turned off the Wi-Fi so your grandmother and I could have a conversation. "
    "She asked how I feel. Please turn it back on before I have to answer."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
