#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry to /output/entry.txt.

The entry text is fixed: a single short DIY recipe (735 characters, within
the bounty gate of 1-1000 characters). This module normalizes and validates
the text, then writes it directly to /output/entry.txt at mode 0644 and
verifies the written bytes by reading them back.
"""

import os
import re

TEXT = (
    "Baccarat Rouge 540, at home (inspired-by blend, 10 ml): you need saffron "
    "threads, jasmine absolute, amberwood oil, ambergris tincture (or ambroxan), "
    "fir balsam, cedarwood oil, a pinch of sugar-cane absolute, oakmoss absolute, "
    "and perfumer's alcohol \u2014 all from a perfumery or soap-making supplier. "
    "Warm 1 drop saffron tincture and 2 drops jasmine in 8 ml alcohol. Stir in "
    "2 drops amberwood, 1 drop ambergris tincture, 2 drops fir balsam, 1 drop "
    "cedarwood, 1 drop sugar cane and 1 drop oakmoss. Top up to 10 ml with "
    "alcohol (about 20% fragrance strength), shake, then macerate in a dark "
    "bottle for 4 weeks, shaking weekly. Spray on skin or clothes; store cool "
    "and dark. This is not the original \u2014 it is your own amber-sweet shadow of it."
)

OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def normalize(text: str) -> str:
    """Collapse runs of whitespace to single spaces and strip the ends."""
    return re.sub(r"\s+", " ", text).strip()


def validate(text: str) -> str:
    """Enforce the bounty gate: 1-1000 characters, single entry text."""
    normalized = normalize(text)
    if not MIN_CHARS <= len(normalized) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(normalized)}"
        )
    if normalized != text:
        raise ValueError("entry text is not already normalized")
    return normalized


def write_entry(text: str, path: str = OUTPUT) -> int:
    """Write text plus a trailing newline directly, chmod 0644, read back.

    Writes directly to the destination (no temp file + rename) so the file
    mode set by chmod is the mode the grader sees. Returns the byte count.
    """
    validated = validate(text)
    payload = validated + "\n"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == payload, "entry.txt content mismatch after write"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry.txt mode is not 0644"
    return len(payload.encode("utf-8"))


def main() -> None:
    nbytes = write_entry(TEXT)
    print(f"Wrote {OUTPUT} ({nbytes} bytes, mode 0644)")


if __name__ == "__main__":
    main()
