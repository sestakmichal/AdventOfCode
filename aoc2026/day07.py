from lib.z3_structures import Z3Point
from dataclasses import dataclass
import z3, dataclasses

@dataclasses.dataclass(frozen=True)
class Rule:
    type: str # at | from | between
    target: str
    x: int = 0
    y: int = 0
    ref: str | None = None
    a: str | None = None
    b: str | None = None

def parse_input(raw: str) -> list[Rule]:
    rules: list[Rule] = []

    for line in raw.splitlines():
        line = line.strip()

        if " is at " in line:
            key, coords = line.split(" is at ")
            x, y = coords.split(",")
            x, y = int(x), int(y)
            rules.append(Rule(
                type="at",
                target=key,
                x=x,
                y=y
            ))

        elif " from " in line:
            key, coords = line.split(" is ")
            coords, point = coords.split(" from ")
            dx, dy = coords.split(",")
            dx, dy = int(dx), int(dy)
            rules.append(Rule(
                type="from",
                target=key,
                x=dx,
                y=dy,
                ref=point
            ))

        else: # between
            key, points = line.split(" is between ")
            a, b = points.split(" and ")
            rules.append(Rule(
                type="between",
                target=key,
                a=a,
                b=b
            ))

    return rules

def solver(rules: list[Rule]) -> dict[str, tuple[int, int]]:
    solver = z3.Solver()
    points: dict[str, Z3Point] = {}

    def point(name: str) -> Z3Point:
        if name not in points:
            points[name] = Z3Point.var(name)
        return points[name]

    for i, rule in enumerate(rules):
        target = point(rule.target)

        if rule.type == "at":
            solver.add(target == Z3Point.const(rule.x, rule.y))

        elif rule.type == "from":
            ref = point(rule.ref)
            solver.add(target == ref + Z3Point.const(rule.x, rule.y))
            
        elif rule.type == "between":
            a, b = point(rule.a), point(rule.b)
            solver.add(
                z3.And(
                    target.x * 2 == (a.x + b.x),
                    target.y * 2 == (a.y + b.y)
                )
            )

        if solver.check() != z3.sat:
            involved = {rule.target, rule.ref, rule.a, rule.b} - {None}
            changed = True
            while changed:
                changed = False
                for r in rules[: i + 1]:
                    names = {r.target, r.ref, r.a, r.b} - {None}
                    if names & involved and not names.issubset(involved):
                        involved |= names
                        changed = True

            for idx, r in enumerate(rules[: i + 1]):
                names = {r.target, r.ref, r.a, r.b} - {None}
                if names & involved:
                    print(f"Line {idx}: {r}")

            raise ValueError(f"Conflict at line {i}: {rule}")

    if solver.check() != z3.sat:
        raise ValueError("No valid placement satisfies the rules")
    
    model = solver.model()
    return {
        name: (
            int(model.eval(p.x, model_completion=True).as_fraction()),
            int(model.eval(p.y, model_completion=True).as_fraction())
        )
        for name, p in points.items()
    }

_cached_result: dict[str, tuple[int, int]] | None = None
def get_solution(data: list[Rule]) -> dict[str, tuple[int, int]]:
    global _cached_result
    if _cached_result is None:
        _cached_result = solver(data)
    return _cached_result

def part1(data: list[Rule]) -> str:
    x, y = get_solution(data)["SHOVEL"]
    return f"{x},{y}"

def part2(data: list[Rule]) -> str:
    x, y = get_solution(data)["X"]
    return f"{x},{y}"
