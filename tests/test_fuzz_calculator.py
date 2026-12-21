import random

from calculator.calculator import Calculator, InvalidInputException


def test_fuzz_modulo():
    calc = Calculator()
    rng = random.Random(42)
    for _ in range(500):
        a = rng.randint(-2_000_000, 2_000_000)
        b = rng.randint(-10, 10)
        try:
            calc.modulo(a, b)
        except (InvalidInputException, ValueError):
            pass
