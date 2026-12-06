from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterator

Cell = str | int | None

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


# order for ccomparison
@dataclass(frozen=True, order=True)
class Point:
    row: int
    col: int

    def step(self, drow: int, dcol: int) -> Point:
        return Point(self.row + drow, self.col + dcol)

    def neighbors4(self) -> list[Point]:
        return [self.step(dr, dc) for dr, dc in CARDINAL_4]

    def neighbors8(self) -> list[Point]:
        return [self.step(dr, dc) for dr, dc in DIRECTIONS_8]

    def manhattan(self, other: Point) -> int:
        return abs(self.row - other.row) + abs(self.col - other.col)

    # for: row, col = Point
    def __iter__(self):
        yield self.row
        yield self.col

    def __sub__(self, other: Point) -> Point:
        return Point(self.row - other.row, self.col - other.col)
    
    def __add__(self, other: Point) -> Point:
        return Point(self.row + other.row, self.col + other.col)

class Grid:
    def __init__(self, rows: list[list[Cell]]) -> None:
        self.rows = rows
        self.height = len(rows)
        self.width = len(rows[0]) if rows else 0

    @classmethod
    def from_lines(cls, lines: list[str]) -> Grid:
        cells: list[list[Cell]] = [[ch for ch in line] for line in lines if line]
        return cls(cells)

    @classmethod
    def create(cls, width: int, height: int, fill: Cell = ".") -> Grid:
        if width < 0 or height < 0:
            raise ValueError("width and height must be non-negative")
        
        cells: list[list[Cell]] = [[fill for _ in range(width)] for _ in range(height)]
        
        return cls(cells)

    def in_bounds(self, point: Point) -> bool:
        return 0 <= point.row < self.height and 0 <= point.col < self.width

    def get(self, point: Point, default: Cell = None) -> Cell:
        if not self.in_bounds(point):
            return default
        return self.rows[point.row][point.col]

    def set(self, point: Point, value: Cell) -> None:
        if self.in_bounds(point):
            self.rows[point.row][point.col] = value

    def iter_points(self) -> Iterator[tuple[Point, Cell]]:
        for r, row in enumerate(self.rows):
            for c, val in enumerate(row):
                yield Point(r, c), val

    def iter_subgrid(
        self,
        start: Point | None = None,
        end: Point | None = None,
    ) -> Iterator[tuple[Point, Cell]]:
        r0 = max(0, start.row) if start is not None else 0
        c0 = max(0, start.col) if start is not None else 0
        r1 = min(self.height, end.row) if end is not None else self.height
        c1 = min(self.width, end.col) if end is not None else self.width

        for row in range(r0, r1):
            for col in range(c0, c1):
                yield Point(row, col), self.rows[row][col]

    def find_all(self, predicate: Callable[[Cell], bool] | Cell) -> list[Point]:
        match = predicate if callable(predicate) else (lambda v: v == predicate)
        return [point for point, v in self.iter_points() if match(v)]

    def valid_neighbors4(self, point: Point) -> list[Point]:
        return [neighbor for neighbor in point.neighbors4() if self.in_bounds(neighbor)]

    def __str__(self):
        return '\n'.join(';'.join('.' if cell is None else f"{cell:>1}" for cell in row) for row in self.rows)