#!/usr/bin/env python3
import argparse
from pathlib import Path
from typing import List

def insert_every_n(lines: List[str], sep: str, n: int, include_trailing: bool) -> List[str]:
    """
    Return a new list where `sep` is inserted after every n-th original line.
    Example (n=2): [a, b, c, d] -> [a, b, SEP, c, d, SEP]
    If include_trailing=False and the last group ends exactly on the last line,
    no trailing SEP is added at the very end.
    """
    if n <= 0:
        raise ValueError("n must be a positive integer")

    out: List[str] = []
    for i, line in enumerate(lines, start=1):
        out.append(line.rstrip("\n"))
        if i % n == 0:
            # Add sep if we're not at the very end, unless include_trailing=True
            if include_trailing or i < len(lines):
                out.append(sep)
    return out

def main():
    p = argparse.ArgumentParser(
        description="Insert a string after every n-th line of a text file."
    )
    p.add_argument("infile", help="Path to input .txt file")
    p.add_argument("--sep", default="---", help="String to insert (default: ---)")
    p.add_argument("--nth", type=int, default=1,
                   help="Insert after every n-th line (default: 1 = after every line)")
    p.add_argument("--outfile", help="Optional path to write the result (one item per line)")
    p.add_argument("--print-list", action="store_true",
                   help="Print the Python list representation instead of plain lines")
    p.add_argument("--include-trailing", action="store_true",
                   help="Also insert the separator after the last group if it ends exactly at EOF")
    args = p.parse_args()

    lines = Path(args.infile).read_text(encoding="utf-8").splitlines()
    new_list = insert_every_n(lines, args.sep, args.nth, args.include_trailing)

    if args.outfile:
        text = "\n".join(new_list) + "\n"
        Path(args.outfile).write_text(text, encoding="utf-8")

    # Default behavior: show something even if outfile given (silent is fine too—adjust if you prefer)
    if args.print_list:
        print(new_list)
    else:
        print("\n".join(new_list))

if __name__ == "__main__":
    main()
