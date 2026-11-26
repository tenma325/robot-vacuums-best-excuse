#!/usr/bin/env python3
"""Entry for make.fun: The Robot Vacuum's Best Excuse.

The entry is the funniest one-line excuse a robot vacuum
gives for missing a spot, 140 characters or fewer, written
for a judge playing a tired homeowner. The vacuum's excuse
is jurisdictional: the missed spot is not dirty by accident,
it is the place where the cat conducts surveillance, and
the vacuum does not cross a unionised predator. Every tired
homeowner knows this treaty exists; the vacuum is simply
the first appliance honest enough to cite it in a report,
under the heading 'areas outside operational jurisdiction'.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I missed that spot because it is where the cat conducts "
    "surveillance, and I do not cross a unionised predator."
)

# The spot has been unvacuumed for months and the cat's
# intelligence operation there is, by all accounts, thriving.
SPOTS_RESPECTED = 1


def render_entry() -> str:
    """Return the excuse exactly as the vacuum filed it."""
    return ENTRY_TEXT


def one_line_excuse(text: str) -> bool:
    """Confirm the excuse is one line of at most 140 characters."""
    return "\n" not in text and len(text) <= 140


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_excuse(text), "one line, at most 140 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
