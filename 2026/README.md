# Advent of Code 2026

Solutions in Python, run with [uv](https://docs.astral.sh/uv/).

## Setup

```sh
uv sync
```

## Usage

```sh
uv run aoc new 3        # scaffold day_03/ (main.py + sample.txt)
uv run aoc 3            # run both parts on day_03/input.txt
uv run aoc 3 --sample   # run on day_03/sample.txt   (short: -s)
uv run aoc 3 --part 1   # run only part 1            (short: -p 1)
```

## Layout

```
day_NN/
  main.py      # defines part1(data) and part2(data)
  input.txt    # your puzzle input (git-ignored)
  sample.txt   # example from the puzzle text
src/aoc/       # the runner (cli.py) and shared helpers
```

Each `partN(data)` gets the whole input file as a string and returns the answer, which the runner prints with its run time. Shared helpers go in `src/aoc/` and can be imported from any day with `from aoc.<module> import ...`.
