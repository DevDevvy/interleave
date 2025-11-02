#!/usr/bin/env python3
import argparse
from pathlib import Path
from typing import List

def insert_every_n(lines: List[str], sep: str, n: int, include_trailing: bool) -> List[str]:
    if n <= 0:
        raise ValueError("n must be a positive integer")
    out: List[str] = []
    for i, line in enumerate(lines, start=1):
        out.append(line.rstrip("\n"))
        if i % n == 0 and (include_trailing or i < len(lines)):
            out.append(sep)
    return out

def next_available_path(base: Path) -> Path:
    """
    If `base` exists, append .1, .2, ... before the suffix until a free name is found.
    """
    if not base.exists():
        return base
    stem, suffix = base.stem, base.suffix
    parent = base.parent
    i = 1
    while True:
        candidate = parent / f"{stem}.{i}{suffix}"
        if not candidate.exists():
            return candidate
        i += 1

def default_outfile_for(infile: Path) -> Path:
    # e.g., input.txt -> input.interleaved.txt
    return infile.with_name(f"{infile.stem}.interleaved{infile.suffix or '.txt'}")

def main():
    p = argparse.ArgumentParser(
        description="Insert a string after every n-th line of a text file, writing to a NEW output file."
    )
    p.add_argument("infile", help="Path to input .txt file")
    p.add_argument("--sep", default="---", help="String to insert (default: ---)")
    p.add_argument("--nth", type=int, default=1, help="Insert after every n-th line (default: 1)")
    p.add_argument("--include-trailing", action="store_true",
                   help="Also insert the separator after the last group if it ends exactly at EOF")
    p.add_argument("--outfile", help="Optional explicit output path (a new file will be created)")
    p.add_argument("--stdout", action="store_true",
                   help="Also print the result to stdout (in addition to writing the file)")
    args = p.parse_args()

    inpath = Path(args.infile)
    if not inpath.exists():
        raise SystemExit(f"Input file not found: {inpath}")

    lines = inpath.read_text(encoding="utf-8").splitlines()
    new_list = insert_every_n(lines, args.sep, args.nth, args.include_trailing)

    # Determine output path
    outpath = Path(args.outfile) if args.outfile else default_outfile_for(inpath)
    outpath = next_available_path(outpath)  # ensure we don't overwrite

    outpath.write_text("\n".join(new_list) + "\n", encoding="utf-8")

    print(f"Wrote {len(new_list)} lines to: {outpath}")
    if args.stdout:
        print("\n".join(new_list))

if __name__ == "__main__":
    main()
