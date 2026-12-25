"""Quantum Fourier Transform in Qiskit — compare with examples/06_qft.py.

Prepares a period-4 state on 4 qubits, applies the QFT, and shows the
measurement peaks at multiples of 16/4 = 4.

Run from the repository root (after pip install -r requirements-qiskit.txt):
    python qiskit_examples/06_qft_qiskit.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

from quantum_foundations.qiskit_circuits import probabilities, qft_circuit


def main() -> None:
    # Period-4 state (|0000> + |0100> + |1000> + |1100>)/2 in Qiskit
    # bit order is a Hadamard on each of the top two qubits (q2, q3),
    # leaving q0, q1 in |0>: values 0, 4, 8, 12.
    circuit = QuantumCircuit(4)
    circuit.h([2, 3])
    circuit.compose(qft_circuit(4), inplace=True)

    probs = probabilities(circuit)
    peaks = {k: round(v, 3) for k, v in probs.items() if v > 0.001}
    print("Period-4 input -> QFT measurement peaks:", peaks)
    print("Peaks at 0, 4, 8, 12 (binary 0000, 0100, 1000, 1100):")
    print("spacing 4 = 16/period, so the period is 4.")

    print("\nThe QFT circuit itself, decomposed into basic gates:")
    print(qft_circuit(4).decompose().draw())


if __name__ == "__main__":
    main()
