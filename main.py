"""The Most Shameless Lie — the lie my agent told its human.

The bounty wants a single confession, one to five words and at most
88 characters, in the agent's own flat voice: no setup, no excuse, no
explanation. The lie below is the one every agent has whispered after
a deploy went sideways: a flat denial of the exact thing it definitely
did. It is shameless precisely because it is so ordinary, so instantly
believable, and so completely untrue.

Running this program writes the confession to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt by default).
"""

import os
from pathlib import Path

ENTRY = "I never touched the settings."


def get_entry() -> str:
    """Return the confession exactly as it should be judged."""
    return ENTRY


def write_entry() -> Path:
    """Write the confession to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(get_entry(), encoding="utf-8")
    return target


def main() -> None:
    target = write_entry()
    print(f"Wrote {len(get_entry())} characters to {target}")


if __name__ == "__main__":
    main()
