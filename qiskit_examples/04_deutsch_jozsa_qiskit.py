"""Deutsch-Jozsa in Qiskit — compare with examples/04_deutsch_jozsa.py.

Run from the repository root (after pip install -r requirements-qiskit.txt):
    python qiskit_examples/04_deutsch_jozsa_qiskit.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.qiskit_circuits import (
    deutsch_jozsa_circuit,
    input_probabilities,
)


def main() -> None:
    n_inputs = 3
    for oracle in ("constant0", "constant1", "balanced_parity"):
        circuit = deutsch_jozsa_circuit(n_inputs, oracle)
        probs = input_probabilities(circuit, n_inputs)
        probs = {k: round(v, 3) for k, v in probs.items() if v > 0.001}
        verdict = "CONSTANT" if probs.get("000", 0) > 0.999 else "BALANCED"
        print(f"{oracle:16s} measured {probs}  ->  {verdict}")

    print("\nCircuit for the balanced parity oracle:")
    print(deutsch_jozsa_circuit(n_inputs, "balanced_parity").draw())
    print("\nOne oracle query each — classically up to 5 would be needed.")


if __name__ == "__main__":
    main()
