"""One Line, One Excuse entry program.

Reads the single excuse line from entry.txt shipped beside this script
and writes it, unchanged, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. No network, no child processes, no dynamic imports,
no environment secrets. The output is byte-identical on every run.
"""

import hashlib
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.txt")

    with open(source_path, "r", encoding="utf-8") as handle:
        text = handle.read()

    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()

    with open(output_path, "rb") as handle:
        written_digest = hashlib.sha256(handle.read()).hexdigest()
    if written_digest != digest:
        print("written file hash does not match source", file=sys.stderr)
        return 1
    print(f"wrote {output_path} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
