"""Entanglement: the Bell state (|00> + |11>) / sqrt(2).

Circuit: Hadamard on qubit 0, then CNOT with control 0 and target 1.
Neither qubit has a definite value alone, yet the two measurement
outcomes always agree — that correlation is entanglement.

Run from the repository root:  python examples/02_bell_state.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations import bell_state, probabilities, sample


def main() -> None:
    state = bell_state()
    labels = ["00", "01", "10", "11"]
    print("Bell state amplitudes:")
    for label, amplitude, prob in zip(labels, state, probabilities(state)):
        print(f"  |{label}>  amplitude {amplitude:.3f}   P = {prob:.3f}")
    print("\n1024 measurements:", sample(state, shots=1024, seed=42))
    print("\nOnly 00 and 11 ever appear. The outcomes are perfectly")
    print("correlated, although each qubit alone looks completely random.")


if __name__ == "__main__":
    main()
