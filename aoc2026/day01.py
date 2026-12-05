def parse_input(raw: str):
    x =  [int(line.strip()) for line in raw.splitlines() if line.strip()]
    print(x)
    return x


def part1(data):
    occurances = {}

    for num in data:
        if num not in occurances:
            occurances[num] = 1
        else:
            occurances[num] += 1

    
    return 42


def part2(data):
    # TODO: Implement 2026 Day 1 Part 2
    return len(data)
