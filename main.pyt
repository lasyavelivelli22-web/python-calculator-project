"""Interactive command-line calculator."""

from __future__ import annotations

import sys

from calculator import calculate, parse_expression


def format_result(value: float) -> str:
    if value == int(value):
        return str(int(value))
    return str(value)


def repl() -> None:
    print("Simple calculator — enter expressions like:  3 + 4  or  10 / 2")
    print("Operators: +  -  *  /  //  %  **")
    print("Type quit or exit to stop.\n")

    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not line:
            continue
        lower = line.lower()
        if lower in ("quit", "exit", "q"):
            break

        try:
            left, op, right = parse_expression(line)
            result = calculate(left, op, right)
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error: {e}", file=sys.stderr)
            continue

        print(format_result(result))


def main() -> None:
    repl()


if __name__ == "__main__":
    main()
