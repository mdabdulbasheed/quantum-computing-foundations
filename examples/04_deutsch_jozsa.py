"""Deutsch-Jozsa: constant or balanced, decided with ONE query.

For n = 3 inputs, a classical computer needs up to 5 evaluations of f
in the worst case (2^(3-1) + 1). The quantum algorithm needs 1.

Run from the repository root:  python examples/04_deutsch_jozsa.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.deutsch_jozsa import (
    constant_oracle,
    deutsch_jozsa,
    first_bit_oracle,
    parity_oracle,
)


def show(name: str, oracle: list[int]) -> None:
    result = deutsch_jozsa(oracle)
    probs = {k: round(v, 3) for k, v in result["probabilities"].items() if v > 0.001}
    print(f"{name:28s} f = {oracle}")
    print(f"{'':28s} measured {probs}  ->  {result['verdict'].upper()}")


def main() -> None:
    print("n = 3 inputs, 8 possible values of x.\n")
    show("Constant f(x) = 0", constant_oracle(3, 0))
    show("Constant f(x) = 1", constant_oracle(3, 1))
    show("Balanced f(x) = parity(x)", parity_oracle(3))
    show("Balanced f(x) = first bit", first_bit_oracle(3))
    print("\nRule: measuring 000 means CONSTANT; anything else means BALANCED.")
    print("Each answer above used exactly one oracle query.")


if __name__ == "__main__":
    main()
