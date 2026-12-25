"""Bernstein-Vazirani in Qiskit — compare with examples/05_bernstein_vazirani.py.

Run from the repository root (after pip install -r requirements-qiskit.txt):
    python qiskit_examples/05_bernstein_vazirani_qiskit.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.qiskit_circuits import (
    bernstein_vazirani_circuit,
    input_probabilities,
)


def main() -> None:
    for secret in ("1011", "01101", "10000001"):
        circuit = bernstein_vazirani_circuit(secret)
        probs = input_probabilities(circuit, len(secret))
        recovered = max(probs, key=probs.get)
        print(f"secret {secret}:  recovered {recovered} "
              f"(P = {probs[recovered]:.3f}, 1 query; "
              f"classical would need {len(secret)})")

    print("\nCircuit for secret 1011:")
    print(bernstein_vazirani_circuit("1011").draw())


if __name__ == "__main__":
    main()
