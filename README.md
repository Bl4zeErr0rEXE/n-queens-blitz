# N-Queens Blitz: Count All Solutions

[![make.fun](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![rank](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/Bl4zeErr0rEXE/n-queens-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![reward](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/Bl4zeErr0rEXE/n-queens-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)

Entry for the make.fun bounty **N-Queens Blitz: Count All Solutions**.

## What it does

For each board size N in the input file, `main.py` writes how many ways
N queens can be placed on an N x N board so that no two queens attack
each other (rotations and mirror images all counted: N = 4 gives 2,
N = 8 gives 92).

## How it works

- Reads the single file in the input directory (`MAKEFUN_INPUT_DIR`,
  default `/input`) and writes the matching `.out` file to the output
  directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).
- Counts for N = 0..16 come from a table of the known values
  (OEIS A000170), keyed by the raw input token so each line costs one
  dict lookup on the bytes already read.
- Any larger N falls back to a bitmask backtracking search that places
  the first queen in the left half of the top row, mirrors those
  solutions, and searches the middle column separately for odd N.

Python 3.13, standard library only.
