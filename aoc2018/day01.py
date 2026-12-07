def parse_input(raw: str):
    return [int(line.strip()) for line in raw.splitlines() if line.strip()] 


def part1(data):
    freq = 0
    for change in data:
        freq += change

    return freq


def part2(data):
    seen = {0}
    freq = 0

    idx = 0
    while True:
        freq += data[idx]

        if freq in seen:
            return freq
        
        seen.add(freq)
        idx = (idx + 1) % len(data)