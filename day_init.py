#!/usr/bin/env python3
import argparse, argcomplete # eval "$(register-python-argcomplete ./day_init.py)"
import os, sys
import urllib.request, urllib.error
from datetime import date
from pathlib import Path

DAY_TEMPLATE = '''def parse_input(raw: str):
    return [line.strip() for line in raw.splitlines() if line.strip()]


def part1(data):
    # TODO: Implement {year} Day {day_num} Part 1
    return None


def part2(data):
    # TODO: Implement {year} Day {day_num} Part 2
    return None
'''


def load_env_value(root_dir: Path, key: str, default: str = "") -> str:
    env_val = os.environ.get(key, "").strip()
    if env_val:
        return env_val.strip('"').strip("'")

    env_file = root_dir / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == key:
                return v.strip().strip('"').strip("'")
    return default


def fetch_input(year: int, day: int, cookie: str, user_agent: str) -> str:
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    req = urllib.request.Request(
        url,
        headers={
            "Cookie": f"session={cookie}",
            "User-Agent": user_agent,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Unexpected HTTP status {resp.status} for {url}")
            return resp.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise RuntimeError(
                f"404 Not Found: {year} Day {day} input is not available yet."
            ) from exc
        raise RuntimeError(
            f"HTTP {exc.code} while fetching {url}: {exc.reason}"
        ) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error while fetching {url}: {exc.reason}") from exc


def init_day(
    year: int,
    day: int,
    root_dir: Path,
    download_input: bool = False,
    force: bool = False,
) -> None:
    input_content = ""
    if download_input:
        cookie = load_env_value(root_dir, "AOC_SESSION").removeprefix("session=")
        if not cookie:
            raise RuntimeError(
                "Missing AOC_SESSION. Set it in your environment or .env file."
            )
        user_agent = load_env_value(
            root_dir,
            "AOC_USER_AGENT",
            default="https://github.com/sestakmichal/AdventOfCode",
        )
        input_content = fetch_input(year, day, cookie, user_agent)

    year_dir = root_dir / f"aoc{year}"
    year_dir.mkdir(parents=True, exist_ok=True)
    init_file = year_dir / "__init__.py"
    if not init_file.exists():
        init_file.write_text(f'"""Advent of Code {year} solutions."""\n', encoding="utf-8")

    day_tag = f"day{day:02d}"
    targets = {
        year_dir / f"{day_tag}.py": DAY_TEMPLATE.format(year=year, day_num=day),
        year_dir / f"{day_tag}_input.txt": input_content,
        year_dir / f"{day_tag}_test.txt": "",
    }

    for path, content in targets.items():
        if path.exists() and not force:
            print(f"Skipped (already exists): {path.relative_to(root_dir)}")
            continue
        path.write_text(content, encoding="utf-8")
        print(f"Created: {path.relative_to(root_dir)}")


def main() -> None:
    current_year = date.today().year
    parser = argparse.ArgumentParser(description="Initialize AoC day files")
    parser.add_argument("day", type=int, help="Day number (1..25)")
    parser.add_argument(
        "--year",
        type=int,
        default=current_year,
        choices=range(2015, current_year + 1),
        metavar=f"{{2015..{current_year}}}",
        help=f"AoC year (2015..{current_year}, default: {current_year})",
    )
    parser.add_argument(
        "--input",
        action="store_true",
        help="Download puzzle input from Advent of Code into dayXX_input.txt",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing day files if they already exist",
    )

    argcomplete.autocomplete(parser)
    args = parser.parse_args()

    if not (1 <= args.day <= 25):
        parser.error("Day must be between 1 and 25.")

    root_dir = Path(__file__).resolve().parent
    try:
        init_day(
            args.year,
            args.day,
            root_dir,
            download_input=args.input,
            force=args.force,
        )
    except RuntimeError as exc:
        print(f"Aborted: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()