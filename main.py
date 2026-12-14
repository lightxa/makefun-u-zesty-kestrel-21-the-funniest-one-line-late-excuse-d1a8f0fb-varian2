"""Deterministic one line late excuse entry writer."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The excuse is assembled from ordered fragments so the final
# sentence stays exact while the construction remains explicit.
FRAGMENTS = (
    "Sorry I'm late,",
    "I locked myself out",
    "taking the bins out",
    "in my slippers",
    "and had to fish my keys back",
    "through the cat flap",
    "with a coat hanger.",
)


def build_entry() -> str:
    """Join the fragments into a single line."""
    return " ".join(FRAGMENTS)


def write_entry(destination: Path = OUTPUT_PATH) -> None:
    """Write the entry as one line, creating the folder if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_entry() + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
