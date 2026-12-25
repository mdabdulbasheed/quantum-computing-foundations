"""Bernstein-Vazirani: find the hidden string in ONE query.

Classically, an n-bit secret needs n queries. Quantumly: one.

Run from the repository root:  python examples/05_bernstein_vazirani.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.bernstein_vazirani import (
    bernstein_vazirani,
    classical_recovery,
)


def main() -> None:
    for secret in ("1011", "01101", "10000001"):
        quantum = bernstein_vazirani(secret)
        classical, queries = classical_recovery(secret)
        probability = quantum["probabilities"][quantum["recovered"]]
        print(f"secret {secret}:  quantum recovered {quantum['recovered']} "
              f"(P = {probability:.3f}, 1 query)   "
              f"classical recovered {classical} ({queries} queries)")

    print("\nSame circuit as Deutsch-Jozsa — but here the measurement")
    print("result is not just a yes/no answer, it is the secret itself.")


if __name__ == "__main__":
    main()
