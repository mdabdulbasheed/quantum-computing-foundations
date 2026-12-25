"""Grover search in Qiskit — compare with examples/03_grover_two_qubit.py.

The marked item is |11>. One iteration is exact for 4 items.

Run from the repository root (after pip install -r requirements-qiskit.txt):
    python qiskit_examples/03_grover_two_qubit_qiskit.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.qiskit_circuits import grover_circuit, probabilities


def main() -> None:
    circuit = grover_circuit()
    print(circuit.draw())
    probs = probabilities(circuit)
    print("\nExact probabilities:", {k: round(v, 3) for k, v in probs.items()})
    print("P(11) = 1.0 — the marked item is found with certainty,")
    print("exactly as in the NumPy version.")


if __name__ == "__main__":
    main()
