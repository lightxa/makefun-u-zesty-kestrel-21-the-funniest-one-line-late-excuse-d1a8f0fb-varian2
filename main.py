"""Write one single-sentence excuse for being late to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late, I locked myself out taking the bins out in my "
    "slippers and had to fish my keys back through the cat flap "
    "with a coat hanger."
)


def candidate_paths():
    """Preferred harness path first, then local fallbacks for testing."""
    here = Path(__file__).resolve().parent
    return [
        Path("/output/entry.txt"),
        here / "output" / "entry.txt",
        Path.cwd() / "output" / "entry.txt",
    ]


def main():
    last_error = None
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            return
        except OSError as error:  # /output may be unavailable locally
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
