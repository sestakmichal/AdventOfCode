def parse_input(raw: str):
    return [line.strip() for line in raw.splitlines() if line.strip()]

def shortest_sequence(barcode: str) -> str:
    barcode_len = len(barcode)

    for p in range (1, barcode_len):
        pattern = ["?"] * p
        is_valid = True

        for i in range(barcode_len):
            col = i % p
            char = barcode[i]

            if char != "?":
                if pattern[col] == "?":
                    pattern[col] = char
                elif pattern[col] != char:
                    is_valid = False
                    break

        if is_valid:
            return "".join(pattern)

    return barcode

def part1(data):
    instructions = 0

    for barcode in data:
        seq = shortest_sequence(barcode)
        instructions += len(seq)

    return instructions


def part2(data):
    return len(shortest_sequence("".join(data)))
