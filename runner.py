#!/usr/bin/env python3
import argparse, argcomplete # eval "$(register-python-argcomplete ./runner.py)"
import sys, time, importlib
from pathlib import Path
from datetime import date


def load_input(year_dir: Path, day: int, filename: str) -> str:
    day_folder = year_dir / f"day{day:02d}"
    nested_path = day_folder / filename
    if nested_path.exists():
        return nested_path.read_text(encoding="utf-8")

    flat_path = year_dir / f"day{day:02d}_{filename}"
    if not flat_path.exists():
        raise FileNotFoundError(f"Missing input file: {flat_path}")
    return flat_path.read_text(encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="AoC Multi-Year Runner (2015-2026)")
    parser.add_argument("day", type=int, help="Day number (1..25)")
    
    current_year = date.today().year
    parser.add_argument(
        "--year",
        type=int,
        default=current_year,
        choices=range(2015, current_year + 1),
        metavar=f"{{2015..{current_year}}}",
        help=f"AoC year (2015..{current_year}, default: {current_year})",
    )
    parser.add_argument(
        "--test", action="store_true", help="Use test input instead of real input"
    )
    parser.add_argument("--part1", action="store_true", help="Run only part 1")
    parser.add_argument("--part2", action="store_true", help="Run only part 2")

    argcomplete.autocomplete(parser)
    args = parser.parse_args()

    if not (1 <= args.day <= 25):
        parser.error("Day must be between 1 and 25.")

    root_dir = Path(__file__).resolve().parent
    if str(root_dir) not in sys.path:
        sys.path.insert(0, str(root_dir))

    year_dir = root_dir / f"aoc{args.year}"
    module_name = f"aoc{args.year}.day{args.day:02d}"
    try:
        puzzle = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        print(f"Could not import {module_name}: {exc}", file=sys.stderr)
        sys.exit(1)

    filename = "test.txt" if args.test else "input.txt"
    raw_text = load_input(year_dir, args.day, filename)

    t0 = time.perf_counter()
    data = puzzle.parse_input(raw_text)
    parse_ms = (time.perf_counter() - t0) * 1000
    print(f"[{args.year}] Parse: {parse_ms:.2f} ms")

    run_both = not args.part1 and not args.part2

    if args.part1 or run_both:
        t0 = time.perf_counter()
        ans1 = puzzle.part1(data)
        p1_ms = (time.perf_counter() - t0) * 1000
        print(f"[{args.year}] Day {args.day:02d} - Part 1: {ans1} ({p1_ms:.2f} ms)")

    if args.part2 or run_both:
        t0 = time.perf_counter()
        ans2 = puzzle.part2(data)
        p2_ms = (time.perf_counter() - t0) * 1000
        print(f"[{args.year}] Day {args.day:02d} - Part 2: {ans2} ({p2_ms:.2f} ms)")


if __name__ == "__main__":
    main()