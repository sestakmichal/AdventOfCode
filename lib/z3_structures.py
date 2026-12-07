from dataclasses import dataclass
import z3


@dataclass(frozen=True)
class Z3Point:
    x: z3.ArithRef
    y: z3.ArithRef

    @classmethod
    def var(cls, name: str) -> "Z3Point":
        return cls(z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))

    @classmethod
    def const(cls, x: int | float, y: int | float) -> "Z3Point":
        return cls(z3.RealVal(x), z3.RealVal(y))

    def __add__(self, other: "Z3Point") -> "Z3Point":
        return Z3Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Z3Point") -> "Z3Point":
        return Z3Point(self.x - other.x, self.y - other.y)

    def __eq__(self, other: "Z3Point") -> z3.BoolRef:  # type: ignore[override]
        if not isinstance(other, Z3Point):
            return NotImplemented
        return z3.And(self.x == other.x, self.y == other.y)
