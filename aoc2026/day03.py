from lib.grid import *

def parse_input(raw: str):
    g = Grid.from_lines([line.strip() for line in raw.split("\n")])
    return g.find_all("#")


def part1(data: list[Point]) -> int: # 923.03 ms
    squares = 0
    num_trees = len(data)

    for i in range(num_trees - 1):
        tree = data[i]
        for j in range(i + 1, num_trees):
            next_tree = data[j]
            if next_tree.row != tree.row:
                break
            
            delta = next_tree.col - tree.col
            if tree.step(delta, 0) in data and tree.step(delta, delta) in data:
                squares += 1

    return squares


def part2(data: list[Point]) -> int: # XD took 86840.48 ms
    squares = 0
    num_trees = len(data)

    for i in range(num_trees - 1):
        tree = data[i]
        for j in range(i + 1, num_trees):
            next_tree = data[j]
            if next_tree < tree:
                continue

            delta = next_tree - tree
            # tree is on a normal so swap col and row and negate one
            if tree.step(delta.col, -delta.row) in data and next_tree.step(delta.col, -delta.row) in data:
                squares += 1

    # each square is found twice => whole divide by 2
    return squares // 2
