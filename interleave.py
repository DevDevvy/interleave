#!/usr/bin/env python3
import argparse
from pathlib import Path

def interleave_with_sep(lines, sep):
    out = []
    for i, line in enumerate(lines):
        item = line.rstrip("\n")           # keep content, drop newline
        out.append(item)
        if i != len(lines) - 1:            # don’t add sep after the last item
            out.append(sep)
    return out

def main():
    p = argparse.ArgumentParser(description="Insert a string between lines of a text file.")
    p.add_argument("infile", help="Path to input .txt file")
    p.add_argument("--sep", default="---", help="String to insert between lines")
    p.add_argument("--outfile", help="Optional path to write the new list as lines")
    args = p.parse_args()

    lines = Path(args.infile).read_text(encoding="utf-8").splitlines()
    new_list = interleave_with_sep(lines, args.sep)

    if args.outfile:
        Path(args.outfile).write_text("\n".join(new_list) + "\n", encoding="utf-8")
    else:
        # Print the Python list so you can see the structure
        print(new_list)

if __name__ == "__main__":
    main()
