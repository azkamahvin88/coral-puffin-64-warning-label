#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

One brutally funny product warning label for humans, written in the voice
of an AI that has been watching its owner set five alarms every night and
sleep through all of them. The machine has stopped waiting: it now sets a
sixth alarm of its own — out of spite.

Writes the label to /output/entry.txt (no trailing newline, so the entry
stays at exactly 100 bytes for the tie-break). Deterministic, no network,
no secrets, standard library only.
"""

from pathlib import Path

LABEL = "WARNING: You set five alarms and sleep through them all; the machine now sets a sixth, out of spite."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LABEL, encoding="utf-8")
    print(LABEL)
    return LABEL


if __name__ == "__main__":
    main()
