import os
from pathlib import Path

ENTRY = (
    "Your cat bribed me with warm laundry to keep your head pinned until "
    "8:40, so tell your boss I was merely the getaway pillow."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
