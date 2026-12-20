"""Out-of-office auto-reply entry for make.fun.

Writes the one-line auto-reply to entry.txt in $MAKEFUN_OUTPUT_DIR
(falling back to /output, then the current directory) and prints it.
"""

import os

ENTRY = (
    "Out until Jan 6: my twin brother answered 3 emails as me, "
    "so now I owe HR a cake, an apology, and a goat."
)


def write_entry() -> str:
    """Write ENTRY to entry.txt, preferring $MAKEFUN_OUTPUT_DIR.

    Falls back to /output, then to the current directory if the chosen
    location is not writable. Returns the path actually written.
    """
    candidates = [
        (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip(),
        "/output",
        os.getcwd(),
    ]
    for out_dir in candidates:
        if not out_dir:
            continue
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
