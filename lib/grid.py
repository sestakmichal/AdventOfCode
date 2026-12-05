from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterator, TypeVar

T = TypeVar("T")

CARDINAL_4: tuple[tuple[int, int], ...] = (
    (-1, 0),  # up / north
    (0, 1),   # right / east
    (1, 0),   # down / south
    (0, -1),  # left / west
)

DIRECTIONS_8: tuple[tuple[int, int], ...] = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
)


@dataclass(frozen=True)
class Point:
    r: int
    c: int

    def step(self, dr: int, dc: int) -> Point:
        return Point(self.r + dr, self.c + dc)

    def neighbors4(self) -> list[Point]:
        return [self.step(dr, dc) for dr, dc in CARDINAL_4]

    def neighbors8(self) -> list[Point]:
        return [self.step(dr, dc) for dr, dc in DIRECTIONS_8]

    def manhattan(self, other: Point) -> int:
        return abs(self.r - other.r) + abs(self.c - other.c)


class Grid:
    def __init__(self, rows: list[list[str]]) -> None:
        self.rows = rows
        self.height = len(rows)
        self.width = len(rows[0]) if rows else 0

    @classmethod
    def from_lines(cls, lines: list[str]) -> Grid:
        return cls([list(line) for line in lines if line])

    def in_bounds(self, point: Point) -> bool:
        return 0 <= point.r < self.height and 0 <= point.c < self.width

    def get(self, point: Point, default: str | None = None) -> str | None:
        if not self.in_bounds(point):
            return default
        return self.rows[point.r][point.c]

    def set(self, point: Point, value: str) -> None:
        if self.in_bounds(point):
            self.rows[point.r][point.c] = value

    def iter_points(self) -> Iterator[tuple[Point, str]]:
        for r, row in enumerate(self.rows):
            for c, val in enumerate(row):
                yield Point(r, c), val

    def find_all(self, predicate: Callable[[str], bool] | str) -> list[Point]:
        match = predicate if callable(predicate) else (lambda v: v == predicate)
        return [point for point, v in self.iter_points() if match(v)]

    def valid_neighbors4(self, point: Point) -> list[Point]:
        return [neighbor for neighbor in point.neighbors4() if self.in_bounds(neighbor)]