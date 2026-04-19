import re


def parse_expression(line: str) -> tuple[float, str, float]:
    line = line.strip()
    m = re.match(
        r"^\s*(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*$",
        line,
    )
    if not m:
        raise ValueError("Invalid expression (use: number operator number, e.g. 3 + 4)")
    left = float(m.group(1))
    op = m.group(2)
    right = float(m.group(3))
    return left, op, right


def calculate(left: float, op: str, right: float) -> float:
    if op == "+":
        return left + right
    if op == "-":
        return left - right
    if op == "*":
        return left * right
    if op == "/":
        if right == 0:
            raise ZeroDivisionError("division by zero")
        return left / right
    raise ValueError(f"Unknown operator: {op}")
