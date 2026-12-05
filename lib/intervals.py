from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Interval:
    start: int
    end: int  # inclusive

    def __post_init__(self) -> None:
        if self.start > self.end:
            raise ValueError(f"Invalid interval: start ({self.start}) > end ({self.end})")

    @property
    def length(self) -> int:
        return self.end - self.start + 1

    def contains(self, value: int) -> bool:
        return self.start <= value <= self.end

    def overlaps(self, other: Interval) -> bool:
        return self.start <= other.end and other.start <= self.end

    def touches_or_overlaps(self, other: Interval) -> bool:
        return self.start <= other.end + 1 and other.start <= self.end + 1

    def merge(self, other: Interval) -> Interval:
        return Interval(min(self.start, other.start), max(self.end, other.end))


def merge_intervals(intervals: Iterable[Interval], *, merge_adjacent: bool = True) -> list[Interval]:
    sorted_items = sorted(intervals, key=lambda iv: (iv.start, iv.end))
    if not sorted_items:
        return []

    merged: list[Interval] = [sorted_items[0]]
    for current in sorted_items[1:]:
        last = merged[-1]
        can_join = last.touches_or_overlaps(current) if merge_adjacent else last.overlaps(current)
        if can_join:
            merged[-1] = last.merge(current)
        else:
            merged.append(current)
    return merged


def total_coverage(intervals: Iterable[Interval], *, merge_adjacent: bool = True) -> int:
    return sum(iv.length for iv in merge_intervals(intervals, merge_adjacent=merge_adjacent))