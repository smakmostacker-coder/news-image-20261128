"""News-image entry point.

The image itself is produced offline by make_image.py and stored in the
repository as entry.png. This module's only job is to place a copy of that
finished image where the judging harness expects it: inside the directory
named by MAKEFUN_OUTPUT_DIR, or /output when that variable is absent.
"""

import os
import shutil
import sys
from pathlib import Path


def entry_image_path() -> Path:
    """Return the path of the finished image shipped with this repo."""
    return Path(__file__).resolve().parent / "entry.png"


def output_directory() -> Path:
    """Return the harness output directory, creating it if needed."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    directory = Path(raw).expanduser()
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def main() -> int:
    source = entry_image_path()
    # Fail loudly instead of silently producing an empty submission.
    if not source.is_file():
        print(f"error: entry image not found at {source}", file=sys.stderr)
        return 1

    destination = output_directory() / "entry.png"
    # Copy bytes verbatim so the delivered image is exactly the stored one.
    shutil.copyfile(source, destination)
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
