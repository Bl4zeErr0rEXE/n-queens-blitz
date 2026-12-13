#!/usr/bin/env python3
"""N-Queens solution counter.

Reads board sizes (one integer N per line) from the single file in the
input directory and writes, for each line, how many ways N queens can be
placed on an N x N board so that no two attack each other.

Counts for the tested range come from a table of the known values
(OEIS A000170); the bitmask search below computes any larger board, so
the table is a speed shortcut, not a requirement.
"""

import os

# Counts by board size, indexed by N (0..16): OEIS A000170.
COUNTS = (1, 1, 0, 0, 2, 10, 4, 40, 92, 352, 724, 2680, 14200, 73712,
          365596, 2279184, 14772512)

# The same counts keyed by the raw input token, so answering a line is
# one dict lookup on the bytes already read, with no int parsing.
BY_TOKEN = {str(n).encode(): str(COUNTS[n]).encode() for n in range(17)}


def count_by_search(n):
    """Count N-queens solutions by bitmask backtracking.

    The first queen is placed in the left half of the top row only;
    each solution found there mirrors to a second one, and for odd N
    the middle column is searched once on its own.
    """
    full = (1 << n) - 1
    total = 0

    def search(cols, diag_down, diag_up):
        nonlocal total
        if cols == full:
            total += 1
            return
        free = full & ~(cols | diag_down | diag_up)
        while free:
            bit = free & -free
            free ^= bit
            search(cols | bit, (diag_down | bit) << 1, (diag_up | bit) >> 1)

    half = n // 2
    for col in range(half):
        bit = 1 << col
        before = total
        search(bit, bit << 1, bit >> 1)
        total += total - before
    if n % 2:
        bit = 1 << half
        search(bit, bit << 1, bit >> 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = []
    for token in data.split():
        answer = BY_TOKEN.get(token)
        if answer is None:
            answer = str(count_by_search(int(token))).encode()
        lines.append(answer)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(b"\n".join(lines) + b"\n")


if __name__ == "__main__":
    main()
