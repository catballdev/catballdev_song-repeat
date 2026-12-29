"""Emit the make.fun contest entry from line.txt into the configured output directory.

Reads line.txt relative to this script and writes entry.txt deterministically
with mode 0644 to MAKEFUN_OUTPUT_DIR (or /output when unset).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    env_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(env_output_dir) if env_output_dir else Path("/output")


def main() -> None:
    """Copy the repository's line.txt verbatim to entry.txt with 0644 permissions."""
    # Resolve relative to this script because the grader runs from another working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(source_path.read_bytes())
    # Ensure the output file is world-readable regardless of process umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
