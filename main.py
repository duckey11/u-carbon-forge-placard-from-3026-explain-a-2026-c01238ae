#!/usr/bin/env python3
"""Placard from 3026: a deadpan museum wall card explaining a 2026
microwave oven to future archaeologists.

Writes exactly one sentence to /output/entry.txt (or to the path in
ENTRY_OUTPUT when set). Deterministic: the same sentence every run.
No network, no file reads outside this repo, no secrets.
"""

import os
import pathlib

ENTRY = (
    "Exhibit 3026-114, a 2026 microwave oven: a glass plate revolved "
    "food through invisible waves behind its dark window while its owner "
    "watched like television and kept pressing add thirty seconds, until "
    "the beep proclaimed dinner to an empty room."
)


def main() -> None:
    output = pathlib.Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
