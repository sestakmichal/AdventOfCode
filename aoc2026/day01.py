import math

def parse_input(raw: str):
    numbers = [int(line.strip()) for line in raw.splitlines() if line.strip()]
    return numbers


def part1(data):
    occurances = {}

    for num in data:
        if num not in occurances:
            occurances[num] = 1
        else:
            occurances[num] += 1

    top_3 = sorted(occurances.items(), key=lambda item: item[1], reverse=True)[:3]
    result = math.prod(num for num, _ in top_3)
    return result


def part2(data):
    occurances = {}
    
    for num in data:
        if num not in occurances:
            occurances[num] = 1
        else:
            occurances[num] += 1

    least_3 = sorted(occurances.items(), key=lambda item: item[1], reverse=False)[:3]
    result = math.prod(num for num, _ in least_3)
    return result
