"""Superposition in Qiskit — compare with examples/01_superposition.py.

Run from the repository root (after pip install -r requirements-qiskit.txt):
    python qiskit_examples/01_superposition_qiskit.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.qiskit_circuits import probabilities, superposition_circuit


def main() -> None:
    circuit = superposition_circuit()
    print(circuit.draw())
    probs = probabilities(circuit)
    print("\nExact probabilities:", {k: round(v, 3) for k, v in probs.items()})
    print("Same answer as the NumPy simulator: P(0) = P(1) = 0.5.")


if __name__ == "__main__":
    main()
