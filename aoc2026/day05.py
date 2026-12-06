import re, itertools
from collections import deque

def parse_input(raw: str):
    pattern = r"(?<=\[)[^\]]+(?=\])"
    return re.findall(pattern, raw)


def apply_operation(num: str, op: str) -> str:
    if op.isnumeric():
        return num + op
    
    elif op.startswith("*"):
        return str(int(num) * int(op[1:]))
    
    elif op.startswith("/"):
        return str(int(num) // int(op[1:]))
    
    if "->" in op:
        return  num.replace(*op.split("->", 1))
    
    if op == "oct":
        return format(int(num), "o")
    
    if op == "bksp":
        return num[:-1] or "0"

def part1(data: list[str]) -> int:
    seen: set[int] = {0}
    
    for depth in range(1, 3 + 1):
        for sequence in itertools.product(data, repeat=depth):
            number: str = "0"
            for op in sequence:
                number = apply_operation(number, op)

            seen.add(int(number))

    return sum(seen)

def part2(data: list[str]) -> int:
    seen: set[int] = {0}
    queue: deque[int] = deque(["0"])

    while queue:
        current = queue.popleft()
        for op in data:
            result = apply_operation(current, op)
            if len(result) > 4:
                result = current

            if int(result) not in seen:
                seen.add(int(result))
                queue.append(result)

    return sum(seen)
