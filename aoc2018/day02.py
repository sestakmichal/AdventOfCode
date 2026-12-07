from lib.counter import Counter

def parse_input(raw: str):
    return [line.strip() for line in raw.splitlines() if line.strip()]


def part1(data):
    multiples = Counter()
    letters = Counter()

    for id in data:
        seen = set()
        letters.count(id)

        for key, val in letters.items.items():
            if val > 1 and val not in seen:
                seen.add(val)
                multiples.add_char(str(val))

    result = 1
    for _, val in multiples.items.items():
        result *= val

    return result


def part2(data):
    # TODO: Implement 2018 Day 2 Part 2
    return None
