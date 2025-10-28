"""Simple scientific calculator module.

This module exposes a ``Calculator`` class that offers a small set of
scientific operations such as trigonometric functions, logarithms, and basic
arithmetic.  When executed as a script it provides an interactive prompt where
users can choose the operation to perform.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, Tuple


Number = float


@dataclass
class Operation:
    """Container describing a calculator operation."""

    name: str
    arg_count: int
    function: Callable[..., Number]

    def execute(self, *args: Number) -> Number:
        if len(args) != self.arg_count:
            raise ValueError(
                f"{self.name} expects {self.arg_count} argument(s), received {len(args)}"
            )
        return self.function(*args)


class Calculator:
    """Collection of operations used by the command-line calculator."""

    def __init__(self) -> None:
        self.operations: Dict[str, Operation] = {
            "1": Operation("Addition", 2, lambda a, b: a + b),
            "2": Operation("Subtraction", 2, lambda a, b: a - b),
            "3": Operation("Multiplication", 2, lambda a, b: a * b),
            "4": Operation("Division", 2, self._safe_division),
            "5": Operation("Power", 2, lambda a, b: a**b),
            "6": Operation("Square Root", 1, self._safe_sqrt),
            "7": Operation("Sine", 1, math.sin),
            "8": Operation("Cosine", 1, math.cos),
            "9": Operation("Tangent", 1, math.tan),
            "10": Operation("Natural Logarithm", 1, self._safe_ln),
            "11": Operation("Base-10 Logarithm", 1, self._safe_log10),
            "12": Operation("Factorial", 1, self._safe_factorial),
        }

    @staticmethod
    def _safe_division(a: Number, b: Number) -> Number:
        if b == 0:
            raise ValueError("Division by zero is undefined.")
        return a / b

    @staticmethod
    def _safe_sqrt(value: Number) -> Number:
        if value < 0:
            raise ValueError("Square root of a negative number is not real.")
        return math.sqrt(value)

    @staticmethod
    def _safe_ln(value: Number) -> Number:
        if value <= 0:
            raise ValueError("Natural logarithm is defined for positive numbers only.")
        return math.log(value)

    @staticmethod
    def _safe_log10(value: Number) -> Number:
        if value <= 0:
            raise ValueError("Base-10 logarithm is defined for positive numbers only.")
        return math.log10(value)

    @staticmethod
    def _safe_factorial(value: Number) -> Number:
        if value < 0 or not float(value).is_integer():
            raise ValueError("Factorial is defined for non-negative integers only.")
        return math.factorial(int(value))

    def perform(self, key: str, *args: Number) -> Number:
        operation = self.operations.get(key)
        if operation is None:
            raise KeyError(f"Unknown operation key: {key}")
        return operation.execute(*args)

    def available_operations(self) -> Tuple[Tuple[str, Operation], ...]:
        return tuple(sorted(self.operations.items(), key=lambda item: int(item[0])))


def _prompt_for_numbers(arg_count: int) -> Tuple[Number, ...]:
    values = []
    for index in range(1, arg_count + 1):
        while True:
            try:
                raw = input(f"Enter value #{index}: ")
                values.append(float(raw))
                break
            except ValueError:
                print("Invalid number. Please try again.")
    return tuple(values)


def main() -> None:
    calculator = Calculator()
    print("Simple Scientific Calculator")
    print("Enter 'q' to exit.\n")

    while True:
        for key, operation in calculator.available_operations():
            print(f"{key}. {operation.name}")

        choice = input("Select operation: ").strip()
        if choice.lower() == "q":
            print("Goodbye!")
            return

        operation = calculator.operations.get(choice)
        if operation is None:
            print("Unknown option. Please select a valid operation.\n")
            continue

        try:
            values = _prompt_for_numbers(operation.arg_count)
            result = operation.execute(*values)
        except (ValueError, OverflowError) as error:
            print(f"Error: {error}\n")
            continue

        print(f"Result: {result}\n")


if __name__ == "__main__":
    main()
