"""Advent of Code runner.

Usage:
    aoc <day> [--sample] [--part {1,2}]
    aoc new <day>
"""

import argparse
import importlib.util
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

STUB = '''def part1(data: str):
    return None


def part2(data: str):
    return None
'''


def day_dir(day: int) -> Path:
    return ROOT / f"day_{day:02d}"


def new_day(day: int) -> None:
    d = day_dir(day)
    main = d / "main.py"
    if main.exists():
        sys.exit(f"{main.relative_to(ROOT)} already exists")
    d.mkdir(exist_ok=True)
    main.write_text(STUB)
    (d / "sample.txt").touch()
    print(f"Created {d.relative_to(ROOT)}/ (add input.txt and sample.txt)")


def load_module(day: int):
    path = day_dir(day) / "main.py"
    if not path.exists():
        sys.exit(f"{path.relative_to(ROOT)} not found (try: uv run aoc new {day})")
    spec = importlib.util.spec_from_file_location(f"day_{day:02d}", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(day: int, sample: bool, parts: list[int]) -> None:
    module = load_module(day)
    input_path = day_dir(day) / ("sample.txt" if sample else "input.txt")
    if not input_path.exists():
        sys.exit(f"{input_path.relative_to(ROOT)} not found")
    data = input_path.read_text()

    for part in parts:
        fn = getattr(module, f"part{part}", None)
        if fn is None:
            continue
        start = time.perf_counter()
        answer = fn(data)
        ms = (time.perf_counter() - start) * 1000
        print(f"Day {day} part {part}: {answer}  ({ms:.1f} ms)")


def main() -> None:
    argv = sys.argv[1:]
    if argv and argv[0] == "new":
        p = argparse.ArgumentParser(prog="aoc new", description="Scaffold a day")
        p.add_argument("day", type=int)
        new_day(p.parse_args(argv[1:]).day)
        return

    p = argparse.ArgumentParser(prog="aoc", description="Run an Advent of Code day")
    p.add_argument("day", type=int)
    p.add_argument("--sample", "-s", action="store_true", help="use sample.txt")
    p.add_argument("--part", "-p", type=int, choices=[1, 2], help="run one part")
    args = p.parse_args(argv)
    run(args.day, args.sample, [args.part] if args.part else [1, 2])
