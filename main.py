"""Write the one-line late excuse this entry is judged on.

The gate wants UTF-8 text of 1 to 200 characters at /output/entry.txt.
The line was picked from a 14-candidate pool (see CANDIDATES.md) for
an unexpected turn, a vivid little scene, and a quotable second beat:
a blocked street escalates into 400 photos and emotional membership
in somebody else's marriage, all inside one sentence.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — a wedding party blocked the street, "
    "so I'm in 400 of their photos and emotionally part of the marriage."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
