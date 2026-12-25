"""Bell state in Qiskit — compare with examples/02_bell_state.py.

Run from the repository root (after pip install -r requirements-qiskit.txt):
    python qiskit_examples/02_bell_state_qiskit.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.qiskit_circuits import bell_circuit, probabilities


def main() -> None:
    circuit = bell_circuit()
    print(circuit.draw())
    probs = probabilities(circuit)
    print("\nExact probabilities:", {k: round(v, 3) for k, v in probs.items()})
    print("Only 00 and 11 appear — the same entanglement signature")
    print("as the hand-built NumPy version.")


if __name__ == "__main__":
    main()
