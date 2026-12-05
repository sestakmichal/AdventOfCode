from lib.grid import *

def parse_input(raw: str):
    return Grid.from_lines([line.strip() for line in raw.split("\n")])


def part1(data: Grid):
    squares = 0
    for p, val in data.iter_points():
        if val != "#":
            continue

        scan = p.step(1, 1)
        while data.in_bounds(scan):
            if data.get(scan) == "#":
                size = (scan - p).row
                top_right = Point(p.row, p.col + size)
                bottom_left = Point(p.row + size, p.col)
                if data.get(top_right) == "#" and data.get(bottom_left) == "#":
                    squares += 1

            scan = scan.step(1, 1)

    return squares


def part2(data: Grid):
    # TODO: Implement 2026 Day 3 Part 2
    return None
